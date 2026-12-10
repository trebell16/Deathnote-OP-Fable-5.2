"""Shot 9, frames 560..631: small tools shared by the b1 modules (cadence, 2D transforms, the rooftop blocks). views of each held drawing), each face with two tones chosen there."""
import math

from dn import *
import numpy as np
import skia

from .s09_rooftop_b1_blocks import BLOCKS, CAMS

__all__ = ["pose_time", "split", "STEP", "h3", "h_apply", "h_lerp", "pin4", "mat", "poly_path", "sim_from", "sim_lerp",
           "draw_block", "block_pts", "CAMS", "BLOCKS", "aff_apply", "aff_fit"]

STEP = 5.0


def pose_time(f):
    f = float(f)
    k = math.floor((f - 482.5) / 5.0)
    ph = f - (482.5 + 5.0 * k)
    if ph <= 3.0:
        u = 0.0
    elif ph <= 3.5:
        u = (ph - 3.0) / 0.5 * 0.22
    elif ph <= 4.5:
        u = 0.22 + (ph - 3.5) * 0.58
    else:
        u = 0.80 + (ph - 4.5) / 0.5 * 0.20
    return 484.0 + 5.0 * (k + u)


def split(t):
    """Drawing-axis time -> (drawing before, share of the way to the next drawing)."""
    d0 = 559 + 5 * int(math.floor((t - 559.0) / 5.0 + 1e-9))
    return d0, clamp((t - d0) / STEP, 0.0, 1.0)


# ---------------------------------------------------------------------------------------- 2D transforms
def h3(v8):
    """(a, b, c, d, e, f, g, h) -> 3x3 matrix."""
    return np.array(list(v8) + [1.0], float).reshape(3, 3)


def h_apply(H, P):
    P = np.asarray(P, float).reshape(-1, 2)
    q = np.c_[P, np.ones(len(P))] @ np.asarray(H, float).T
    return q[:, :2] / q[:, 2:3]


def aff_apply(H, x, y):
    q = h_apply(H, [(x, y)])[0]
    return float(q[0]), float(q[1])


def pin4(src, dst):
    """The 2D projective transform that carries four points onto four points (a flat pattern pinned by corners)."""
    A, b = [], []
    for (x, y), (u, v) in zip(src, dst):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); b.append(u)
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); b.append(v)
    h = np.linalg.solve(np.array(A, float), np.array(b, float))
    return h3(h)


_REF_Q = [(200.0, 150.0), (1720.0, 150.0), (1720.0, 930.0), (200.0, 930.0)]


def h_lerp(H0, H1, u):
    """In-between of two flat-drawing placements: four screen points travel on straight lines."""
    if u <= 0.0:
        return np.asarray(H0, float)
    if u >= 1.0:
        return np.asarray(H1, float)
    a, b = h_apply(H0, _REF_Q), h_apply(H1, _REF_Q)
    return pin4(_REF_Q, a * (1.0 - u) + b * u)


def mat(H):
    return skia.Matrix.MakeAll(*[float(v) for v in np.asarray(H, float).ravel()])


def poly_path(P):
    p = skia.Path()
    p.moveTo(float(P[0][0]), float(P[0][1]))
    for q in P[1:]:
        p.lineTo(float(q[0]), float(q[1]))
    p.close()
    return p


def sim_from(p0, p1, q0, q1):
    """Similarity (3x3) carrying the art segment p0-p1 onto the screen segment q0-q1."""
    p0, p1, q0, q1 = [np.asarray(v, float) for v in (p0, p1, q0, q1)]
    dp, dq = p1 - p0, q1 - q0
    s = math.hypot(*dq) / math.hypot(*dp)
    r = math.atan2(dq[1], dq[0]) - math.atan2(dp[1], dp[0])
    cs, sn = math.cos(r) * s, math.sin(r) * s
    return np.array([[cs, -sn, q0[0] - (cs * p0[0] - sn * p0[1])], [sn, cs, q0[1] - (sn * p0[0] + cs * p0[1])], [0, 0, 1.0]])


def aff_fit(src, dst):
    src, dst = np.asarray(src, float), np.asarray(dst, float)
    if len(src) == 2:
        return sim_from(src[0], src[1], dst[0], dst[1])
    A = np.c_[src, np.ones(len(src))]
    X, _, _, _ = np.linalg.lstsq(A, dst, rcond=None)
    M = np.eye(3)
    M[0, :], M[1, :] = X[:, 0], X[:, 1]
    return M


def sim_lerp(A, B, u):
    """In-between of two affine placements (two points travel on straight lines, the rest follows)."""
    A, B = np.asarray(A, float), np.asarray(B, float)
    return A * (1.0 - u) + B * u


# ---------------------------------------------------------------------------------------- rooftop blocks
def _face(b, n):
    return b.get(n) if b else None


def block_pts(name, face, d0, u):
    """Corners of a block face on drawing d0 + u (None if neither drawing shows it)."""
    f0 = _face(BLOCKS.get(d0, {}).get(name), face)
    f1 = _face(BLOCKS.get(d0 + 5, {}).get(name), face)
    if f0 and f1:
        return np.asarray(f0[0], float) * (1.0 - u) + np.asarray(f1[0], float) * u
    if f0:
        return np.asarray(f0[0], float)
    if f1:
        return np.asarray(f1[0], float)
    return None


def draw_block(c, name, d0, u, style=None):
    b0 = BLOCKS.get(d0, {}).get(name)
    b1 = BLOCKS.get(d0 + 5, {}).get(name) if u > 0.0 else None
    for n in ("f1", "f2", "g2", "g1", "top"):
        f0, f1 = _face(b0, n), _face(b1, n)
        if not f0 and not f1:
            continue
        if f0 and f1:
            pts = np.asarray(f0[0], float) * (1.0 - u) + np.asarray(f1[0], float) * u
            g0, g1 = f0[1], f1[1]
            g = [g0[i] * (1.0 - u) + g1[i] * u for i in range(4)] + [mix(g0[4], g1[4], u), mix(g0[5], g1[5], u)]
            a = 1.0
        elif f0:
            pts, g, a = np.asarray(f0[0], float), list(f0[1]), 1.0 - u
        else:
            pts, g, a = np.asarray(f1[0], float), list(f1[1]), u
        if a <= 0.0:
            continue
        if name == "b2" and n == "top" and not _face(b0, "g2") and not _face(b1, "g2") and pts[3][1] > 1000.0:
            # the near-left edge of L's block is outside the picture on these drawings: the top face runs on to
            # the corner of the frame under L's feet
            pts = np.vstack([pts, [(min(pts[0][0], pts[3][0]), max(pts[3][1], 1300.0))]])
        p = poly_path(pts)
        fill(c, p, "#000", a=a, shader=lin((g[0], g[1]), (g[2], g[3]), [g[4], g[5]]))
        if style:
            style(c, name, n, p, pts, a)
