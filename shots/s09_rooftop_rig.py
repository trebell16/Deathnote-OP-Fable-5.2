"""Everything here is flat 2D: point strings are pushed through a smooth 2D warp before they become paths."""
import math

from dn import *
import numpy as np
import skia

__all__ = ["vgrad", "Warp", "Rig", "RIG", "_ell", "_ygrad", "fit_sim", "sim_apply", "PoseTrack"]

def vgrad(y0, y1, colors, pos=None):
    return lin((0, y0), (0, y1), colors, pos)


# =====================================================================================
# RIG: point strings -> paths, optionally pushed through a smooth 2D warp (for re-posing a drawing)
# =====================================================================================
class Warp:
    """Smooth 2D warp of art points defined by landmark pairs (thin-plate spline in the plane).

    src, dst: (n, 2) landmark positions before / after.  reg > 0 relaxes the fit (pixels^2) so that
    small reading errors in the landmarks do not wrinkle the drawing."""

    def __init__(self, src, dst, reg=40.0):
        src = np.asarray(src, float)
        dst = np.asarray(dst, float)
        n = len(src)
        self.src = src
        d = src[:, None, :] - src[None, :, :]
        r2 = (d ** 2).sum(-1)
        K = 0.5 * r2 * np.log(r2 + 1e-9)
        K[np.diag_indices(n)] += reg
        Pm = np.hstack([np.ones((n, 1)), src])
        A = np.zeros((n + 3, n + 3))
        A[:n, :n] = K
        A[:n, n:] = Pm
        A[n:, :n] = Pm.T
        rhs = np.zeros((n + 3, 2))
        rhs[:n] = dst
        sol = np.linalg.solve(A, rhs)
        self.w, self.a = sol[:n], sol[n:]

    def __call__(self, P):
        P = np.asarray(P, float)
        d = P[:, None, :] - self.src[None, :, :]
        r2 = (d ** 2).sum(-1)
        U = 0.5 * r2 * np.log(r2 + 1e-9)
        return U @ self.w + self.a[0] + P @ self.a[1:]


class Rig:
    """Builds and caches paths from point strings; `use(warp, key)` re-poses everything drawn after it."""

    def __init__(self):
        self.warp, self.key, self._cache = None, None, {}

    def use(self, warp=None, key=None):
        if key != self.key:
            self._cache = {k: v for k, v in self._cache.items() if k[0] is None}
        self.warp, self.key = warp, (key if warp is not None else None)

    def _pts(self, spec):
        P, C, E = pts(spec)
        if self.warp is not None:
            P = self.warp(P)
        return P, C, E

    def p(self, spec, closed=True):
        k = (self.key, spec if isinstance(spec, str) else id(spec), closed)
        if k not in self._cache:
            self._cache[k] = path(self._pts(spec), closed=closed)
        return self._cache[k]

    def t(self, spec, w=None, w0=0.0, w1=0.0, peak=0.5):
        k = (self.key, spec if isinstance(spec, str) else id(spec), "t", w, w0, w1, peak)
        if k not in self._cache:
            self._cache[k] = taper_path(self._pts(spec), w, w0, w1, peak)
        return self._cache[k]

    def fill(self, c, spec, color="#000", **kw):
        fill(c, self.p(spec), color, **kw)

    def taper(self, c, spec, w=None, color="#000", a=None, blur=0.0, shader=None, w0=0.0, w1=0.0, peak=0.5):
        c.drawPath(self.t(spec, w, w0, w1, peak), paint(color, a, None, shader, blur))


def _ell(cx, cy, rx, ry=None, n=14):
    """Ellipse as an (n, 2) point array (so that it can be warped like any other shape)."""
    ry = rx if ry is None else ry
    t = np.linspace(0, 2 * math.pi, n, endpoint=False)
    return np.stack([cx + rx * np.cos(t), cy + ry * np.sin(t)], 1)


def _ygrad(stops):
    """Vertical gradient shader from [(y, colour), ...] in art pixels."""
    y0, y1 = stops[0][0], stops[-1][0]
    return lin((0, y0), (0, y1), [s[1] for s in stops], [(s[0] - y0) / float(y1 - y0) for s in stops])


RIG = Rig()


def fit_sim(src, dst):
    """Least-squares similarity (s, rot_deg, tx, ty) carrying src points onto dst: p' = s*R(rot)*p + t."""
    src, dst = np.asarray(src, float), np.asarray(dst, float)
    ms, md = src.mean(0), dst.mean(0)
    a, b = src - ms, dst - md
    den = (a ** 2).sum()
    cs = (a[:, 0] * b[:, 0] + a[:, 1] * b[:, 1]).sum() / den
    sn = (a[:, 0] * b[:, 1] - a[:, 1] * b[:, 0]).sum() / den
    s, rot = math.hypot(cs, sn), math.degrees(math.atan2(sn, cs))
    tx = md[0] - (cs * ms[0] - sn * ms[1])
    ty = md[1] - (sn * ms[0] + cs * ms[1])
    return s, rot, tx, ty


def sim_apply(sim, P, inverse=False):
    s, rot, tx, ty = sim
    r = math.radians(rot)
    cs, sn = math.cos(r) * s, math.sin(r) * s
    P = np.asarray(P, float)
    if inverse:
        q = P - np.array([tx, ty])
        d = cs * cs + sn * sn
        return np.stack([(cs * q[:, 0] + sn * q[:, 1]) / d, (-sn * q[:, 0] + cs * q[:, 1]) / d], 1)
    return np.stack([cs * P[:, 0] - sn * P[:, 1] + tx, sn * P[:, 0] + cs * P[:, 1] + ty], 1)


class PoseTrack:

    def __init__(self, src, keys, rigid=None, anchors=(), reg=40.0, name="pose"):
        src = np.asarray(src, float)
        n = len(src)
        self.rigid = list(range(n)) if rigid is None else list(rigid)
        anc = np.asarray(anchors, float).reshape(-1, 2)
        self.src = np.vstack([src, anc])
        self.frames = sorted(keys)
        self.dst = []
        for f in self.frames:
            row = list(keys[f])
            known = [i for i in self.rigid if row[i] is not None]
            sim = fit_sim(src[known], np.array([row[i] for i in known], float))
            pred = sim_apply(sim, self.src)
            D = pred.copy()
            for i, v in enumerate(row):
                if v is not None:
                    D[i] = v
            self.dst.append(D)
        self.reg, self.name, self._memo = reg, name, {}

    def landmarks(self, t):
        F = self.frames
        if t <= F[0]:
            return self.dst[0]
        if t >= F[-1]:
            return self.dst[-1]
        i = int(np.searchsorted(F, t, side="right") - 1)
        u = (t - F[i]) / float(F[i + 1] - F[i])
        return self.dst[i] + (self.dst[i + 1] - self.dst[i]) * u

    def at(self, t):
        key = (self.name, round(float(t), 3))
        if key not in self._memo:
            if len(self._memo) > 64:
                self._memo.clear()
            D = self.landmarks(t)
            sim = fit_sim(self.src[self.rigid], D[self.rigid])
            back = sim_apply(sim, D, inverse=True)
            resid = float(np.abs(back - self.src).max())
            warp = Warp(self.src, back, self.reg) if resid > 0.3 else None
            self._memo[key] = (sim_matrix(*sim), warp, key, sim)
        return self._memo[key]
