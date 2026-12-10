"""conversion from typed frame pixels to art coordinates, and fast ink / wash / hatch primitives. Two ways of typing shapes are in use: * older parts (fans, apple, Ryuk's arm and hand, Light's reaching hand) were typed in the pixel frames with the zoom and lens distortion taken out) and use ln() / lnv() / pa() / tone() / Hatch."""
import math

from dn import *
import numpy as np
import skia

# ----------------------------------------------------------------------------- camera / lens
CX, CY = 958.45, 539.65          # zoom centre = lens centre (screen)
KD = -1.15e-8                    # barrel distortion strength
PRE = 0.98                       # draw() shrinks the picture by this; post() undoes it inside the warp
MARG = 24                        # art drawn this far beyond the 1920x1080 key frame
AW, AH = 1920 + 2 * MARG, 1080 + 2 * MARG
RES = 2.0                        # cache resolution (largest zoom is 1.95)

# true zoom of every 5th frame (5-frame mean of the per-frame measurement; first frames ease in)
ZOOM = Track([(f, math.log(s)) for f, s in [
    (327, 1.9545), (329, 1.9440), (332, 1.9120), (337, 1.8466), (342, 1.7857), (347, 1.7284), (352, 1.6744),
    (357, 1.6182), (362, 1.5646), (367, 1.5140), (372, 1.4669), (377, 1.4235), (382, 1.3818), (387, 1.3426),
    (392, 1.3053), (397, 1.2701), (402, 1.2367), (407, 1.2049), (412, 1.1763), (417, 1.1514), (422, 1.1274),
    (427, 1.1045), (432, 1.0826), (437, 1.0615), (442, 1.0410), (447, 1.0215), (451, 1.0060), (454, 1.0000)]],
    smooth=True)

KEYS = {330: 1.93745, 340: 1.80818, 350: 1.69438, 360: 1.58419, 370: 1.48436, 380: 1.39601, 390: 1.31806,
        400: 1.24801, 410: 1.18518, 420: 1.13578, 430: 1.09008, 440: 1.04804, 454: 1.0}


def _undist(x, y):
    dx, dy = x - CX, y - CY
    r2 = dx * dx + dy * dy
    g = 1.0
    for _ in range(6):
        g = 1.0 / (1.0 + KD * r2 * g * g)
    return CX + dx * g, CY + dy * g


def K(spec, F=330):
    """Point string typed in frame-F pixel coordinates -> art coordinates (widths scale too)."""
    P_, C, E = pts(spec)
    s = KEYS[F]
    Q = np.empty_like(P_)
    for i, (x, y) in enumerate(P_):
        ux, uy = _undist(x, y)
        Q[i] = (CX + (ux - CX) / s, CY + (uy - CY) / s)
    return Q, C, (None if E is None else E / s)


def k330(spec):
    return K(spec, 330)


def k390(spec):
    return K(spec, 390)


def k454(spec):
    return K(spec, 454)


def A(x, y, F=330):
    """One point typed in frame-F coordinates -> art coordinates."""
    ux, uy = _undist(x, y)
    s = KEYS[F]
    return CX + (ux - CX) / s, CY + (uy - CY) / s


def D(length, F=330):
    """A length typed in frame-F pixels -> art pixels."""
    return length / KEYS[F]


PAPER = "#e9e3e6"
INK = "#4a3c3e"
SOFT = 0.0                       # per-stroke blur is off: the whole picture is softened once in the art cache
LW = 1.38                        # line widths are typed as the dark core seen in the frame
HALO = 0.26                      # every ink line also gets a faint wide soft copy (pencil on wet paper)


def ink_path(c, p, color, a=None, blur=0.0, blend=None):
    """Draw a stroke outline as soft pencil: a faint blurred halo, then the core."""
    aa = 1.0 if a is None else a
    c.drawPath(p, paint(color, aa * HALO, blend, None, 1.5))
    c.drawPath(p, paint(color, aa, blend, None, max(blur, 0.3)))


# ----------------------------------------------------------------------------- fast curves / ink
def spline_xy(spec, step=2.5, closed=False):
    """Points along the smooth curve dn.path() draws through `spec` (same tangent rule), vectorised.
    Returns (xy (m, 2), u (m,)) with u = point-index parameter."""
    P_, C, _ = pts(spec)
    n = len(P_)
    if n < 2:
        return P_.copy(), np.zeros(n)
    if closed:
        P_ = np.concatenate([P_, P_[:1]])
        C = np.concatenate([C, C[:1]])
    d = np.diff(P_, axis=0)
    ln_ = np.hypot(d[:, 0], d[:, 1]) + 1e-9
    T = np.empty_like(P_)
    T[1:-1] = d[:-1] / ln_[:-1, None] * ln_[1:, None] + d[1:] / ln_[1:, None] * ln_[:-1, None]
    if closed:
        t0 = d[-1] / ln_[-1] * ln_[0] + d[0] / ln_[0] * ln_[-1]
        T[0] = t0
        T[-1] = t0
    else:
        T[0] = d[0]
        T[-1] = d[-1]
    T /= (np.hypot(T[:, 0], T[:, 1])[:, None] + 1e-12)
    k = 1.0 / 3.0
    c1 = P_[:-1] + np.where(C[:-1, None], d * k, T[:-1] * ln_[:, None] * k)
    c2 = P_[1:] - np.where(C[1:, None], d * k, T[1:] * ln_[:, None] * k)
    m = int(max(2, min(40, math.ceil(float(ln_.max()) / step))))
    t = np.linspace(0.0, 1.0, m, endpoint=False)[None, :, None]
    q = ((1 - t) ** 3) * P_[:-1, None] + 3 * ((1 - t) ** 2) * t * c1[:, None] + 3 * (1 - t) * t * t * c2[:, None] \
        + (t ** 3) * P_[1:, None]
    xy = np.concatenate([q.reshape(-1, 2), P_[-1:]])
    u = np.concatenate([(np.arange(len(P_) - 1)[:, None] + t[0, :, 0][None, :]).ravel(), [len(P_) - 1.0]])
    return xy, u


def wprofile(xy, w, w0, w1, peak):
    seg = np.hypot(*np.diff(xy, axis=0).T)
    s = np.concatenate([[0.0], np.cumsum(seg)])
    s = s / (s[-1] + 1e-9)
    pk = min(max(peak, 1e-3), 1 - 1e-3)
    up = np.sin(np.clip(s / pk, 0, 1) * (math.pi / 2))
    dn_ = np.sin(np.clip((1 - s) / (1 - pk), 0, 1) * (math.pi / 2))
    return np.where(s <= pk, w0 + (1 - w0) * up, w1 + (1 - w1) * dn_) * float(w)


def ribbon(p, xy, wid):
    """Add the outline of a stroke (centre line xy, full widths wid) to the skia.Path p."""
    d = np.gradient(xy, axis=0)
    ll = np.hypot(d[:, 0], d[:, 1]) + 1e-9
    nx, ny = -d[:, 1] / ll, d[:, 0] / ll
    hw = wid * 0.5
    left = np.stack([xy[:, 0] + nx * hw, xy[:, 1] + ny * hw], 1)
    right = np.stack([xy[:, 0] - nx * hw, xy[:, 1] - ny * hw], 1)[::-1]
    out = left.tolist()
    if wid[-1] > 1.2:                                  # round end cap
        a0 = math.atan2(ny[-1], nx[-1])
        ex, ey, r = xy[-1, 0], xy[-1, 1], wid[-1] * 0.5
        out += [(ex + math.cos(a0 - math.pi * j / 5) * r, ey + math.sin(a0 - math.pi * j / 5) * r) for j in (1, 2, 3, 4)]
    out += right.tolist()
    if wid[0] > 1.2:                                   # round start cap
        a0 = math.atan2(-ny[0], -nx[0])
        ex, ey, r = xy[0, 0], xy[0, 1], wid[0] * 0.5
        out += [(ex + math.cos(a0 - math.pi * j / 5) * r, ey + math.sin(a0 - math.pi * j / 5) * r) for j in (1, 2, 3, 4)]
    p.moveTo(out[0][0], out[0][1])
    for q in out[1:]:
        p.lineTo(q[0], q[1])
    p.close()


def stroke_path(spec, w=None, w0=0.25, w1=0.25, peak=0.5, into=None, wk=1.0, step=2.5):
    """Outline of a tapered stroke through `spec` (art coordinates).  Widths: per-point third values
    ("x,y,w", times wk) or the profile w0*w -> w at `peak` -> w1*w."""
    P_, C, E = pts(spec)
    p = skia.Path() if into is None else into
    if len(P_) < 2:
        return p
    xy, u = spline_xy((P_, C, E), step=step)
    if E is not None and w is None:
        wid = np.interp(u, np.arange(len(E), dtype=float), E) * wk
    else:
        wid = wprofile(xy, w, w0, w1, peak)
    ribbon(p, xy, wid)
    return p


def _smooth_rand(rg, s, period, lo, hi):
    """Random values in lo..hi that change smoothly along the arc length s (knots every `period`)."""
    n = int(s[-1] / period) + 3
    k = rg.uniform(lo, hi, n)
    return np.interp(s / period, np.arange(n, dtype=float), k)


def pencil_path(xy, wid, rg, wob=0.45, gap=0.10, levels=4):
    """Ribbon pieces of one pencil stroke, bucketed by darkness -> list of (alpha factor, skia.Path)."""
    seg = np.hypot(*np.diff(xy, axis=0).T)
    s = np.concatenate([[0.0], np.cumsum(seg)])
    d = np.gradient(xy, axis=0)
    ll = np.hypot(d[:, 0], d[:, 1]) + 1e-9
    nx, ny = -d[:, 1] / ll, d[:, 0] / ll
    off = (np.sin(s / 6.5 + rg.uniform(0, 6.28)) * 0.55 + np.sin(s / 17.0 + rg.uniform(0, 6.28))) * wob * 0.6
    fade = np.minimum(1.0, np.minimum(s, s[-1] - s) / 4.0)                 # the ends stay where they were typed
    xy = xy + np.stack([nx * off * fade, ny * off * fade], 1)
    wid = wid * _smooth_rand(rg, s, 7.0, 0.72, 1.22)
    dark = _smooth_rand(rg, s, 5.0, 0.55, 1.0)
    lift = _smooth_rand(rg, s, 9.0, 0.0, 1.0) < gap
    dark = np.where(lift, dark * 0.35, dark)
    out = [skia.Path() for _ in range(levels)]
    m = len(xy)
    step = 5
    i = 0
    while i < m - 1:
        j = min(m, i + step + 1)
        lv = int(np.clip(dark[i:j].mean() * levels, 0, levels - 1))
        if j - i >= 2:
            ribbon(out[lv], xy[i:j], np.maximum(wid[i:j], 0.25))
        i += step
    return [((k + 0.75) / levels, p) for k, p in enumerate(out)]


def pencil_draw(c, xy, wid, rg, color, a=None, wob=0.45, gap=0.10, blur=0.3, blend=None):
    aa = 1.0 if a is None else a
    for k, p in pencil_path(xy, wid, rg, wob, gap):
        c.drawPath(p, paint(color, aa * k * HALO, blend, None, 1.4))
        c.drawPath(p, paint(color, min(1.0, aa * k * 1.12), blend, None, max(blur, 0.3)))


PENCIL_MAX = 4.6                 # strokes whose widest point is under this many art px are drawn as pencil


def _line(c, spec, w, color, a, w0, w1, peak, blur, blend, wk=1.0):
    """One typed line: thin ones as pencil (tremor, pressure, lifts: pencil_path), wide ones as a brush ribbon."""
    P_, C, E = pts(spec)
    if len(P_) < 2:
        return
    xy, u = spline_xy((P_, C, E), step=1.3)
    if E is not None and w is None:
        wid = np.interp(u, np.arange(len(E), dtype=float), E) * wk
    else:
        wid = wprofile(xy, w, w0, w1, peak)
    if float(wid.max()) < PENCIL_MAX and blur <= 0.6:
        rg = rng_for("s08pl", round(float(P_[0, 0]), 1), round(float(P_[-1, 1]), 1), len(P_))
        pencil_draw(c, xy, wid, rg, color, a, 0.4, 0.08, blur, blend)
    else:
        p = skia.Path()
        ribbon(p, xy, wid)
        ink_path(c, p, color, a, blur, blend)


def ln(c, spec, w, color=INK, a=None, w0=0.25, w1=0.25, peak=0.5, blur=0.0, blend=None):
    """Ink / brush line in art coordinates; w = full width at the peak (art px)."""
    _line(c, spec, w, color, a, w0, w1, peak, blur, blend)


def lnv(c, spec, color=INK, a=None, wk=1.0, blur=0.0, blend=None):
    """Line with per-point widths ("x,y,w" in art px, times wk)."""
    _line(c, spec, None, color, a, 0.25, 0.25, 0.5, blur, blend, wk)


def lines(c, specs, w, color=INK, a=None, w0=0.25, w1=0.25, peak=0.5, blur=0.0, blend=None):
    """Several lines of one colour."""
    for s_ in specs:
        if isinstance(s_, tuple) and len(s_) == 2 and not isinstance(s_[0], np.ndarray):
            _line(c, s_[0], s_[1], color, a, w0, w1, peak, blur, blend)
        else:
            _line(c, s_, w, color, a, w0, w1, peak, blur, blend)


def L(c, spec, w, color=INK, a=None, F=330, w0=0.25, w1=0.25, peak=0.5, blur=SOFT):
    """Ink / brush line typed in frame-F coordinates; w = full width in frame-F pixels at the peak."""
    _line(c, K(spec, F), LW * w / KEYS[F], color, a, w0, w1, peak, blur, None)


def LV(c, spec, color=INK, a=None, F=330, blur=SOFT):
    """Line with per-point widths ("x,y,w" in frame-F pixels)."""
    _line(c, K(spec, F), None, color, a, 0.25, 0.25, 0.5, blur, None, LW)


def P(spec, F=330):
    return path(K(spec, F))


def pa(spec, closed=True):
    """Path through points typed in art coordinates."""
    return path(spec, closed=closed)


def wash(c, spec, color, a=1.0, blur=3.0, F=330, blend=None):
    """Soft-edged colour wash; shape typed in frame-F coordinates, blur in frame-F pixels."""
    fill(c, P(spec, F) if not isinstance(spec, skia.Path) else spec, color, a=a, blur=blur / KEYS[F], blend=blend)


def tone(c, spec, color, a=1.0, blur=2.0, blend=None, shader=None):
    """Soft-edged colour area typed in art coordinates (blur in art px)."""
    fill(c, spec if isinstance(spec, skia.Path) else path(spec), color, a=a, blur=blur, blend=blend, shader=shader)


# ----------------------------------------------------------------------------- hatching (vectorised)
class Hatch:
    """Many short tapered strokes built with numpy and drawn as a few paths.

        h = Hatch(seed)
        h.add(region, n, ang, length=(a, b), width=(a, b), jitter=deg, bend=(a, b))
        h.draw(c, colors, a)

    region : skia.Path (art coords); strokes start at seeded random points inside it
    ang    : direction in degrees (0 = +x, 90 = down), a number or a function (x, y arrays) -> degrees
    The strokes are lens shaped (pointed at both ends), optionally bent."""

    def __init__(self, seed):
        self.rg = rng_for("s08hatchv", seed)
        self.parts = []                       # arrays (m, 7): x0, y0, x1, y1, cx, cy, w

    def points(self, region, n, box=None):
        x0, y0, x1, y1 = box if box is not None else bbox(region)
        w, h = max(1.0, x1 - x0), max(1.0, y1 - y0)
        k = min(1.0, 600.0 / max(w, h))
        mw, mh = int(w * k) + 2, int(h * k) + 2
        surf = skia.Surface.MakeRaster(skia.ImageInfo.MakeA8(mw, mh))
        cv = surf.getCanvas()
        cv.scale(k, k)
        cv.translate(-x0, -y0)
        cv.drawPath(region, skia.Paint(AntiAlias=True, Color=0xFFFFFFFF))
        mask = np.asarray(surf.makeImageSnapshot().toarray()).reshape(mh, mw, -1)[..., 0] > 127
        frac = max(float(mask.mean()), 1e-4)
        m = int(n / frac * 1.15) + 8
        xs = self.rg.uniform(x0, x1, m)
        ys = self.rg.uniform(y0, y1, m)
        ok = mask[np.clip(((ys - y0) * k).astype(int), 0, mh - 1), np.clip(((xs - x0) * k).astype(int), 0, mw - 1)]
        xs, ys = xs[ok][:n], ys[ok][:n]
        return xs, ys

    def add(self, region, n, ang, length=(20.0, 60.0), width=(1.0, 2.0), jitter=6.0, bend=(0.0, 0.0), box=None,
            back=(0.3, 0.7)):
        xs, ys = self.points(region, n, box)
        m = len(xs)
        if m == 0:
            return self
        rg = self.rg
        a = ang(xs, ys) if callable(ang) else np.full(m, float(ang))
        a = np.radians(a + rg.uniform(-jitter, jitter, m))
        ll = rg.uniform(length[0], length[1], m)
        bk = rg.uniform(back[0], back[1], m)
        dx, dy = np.cos(a), np.sin(a)
        ax, ay = xs - dx * ll * bk, ys - dy * ll * bk
        bx, by = xs + dx * ll * (1 - bk), ys + dy * ll * (1 - bk)
        bd = rg.uniform(bend[0], bend[1], m) * ll
        mx, my = (ax + bx) * 0.5 - dy * bd, (ay + by) * 0.5 + dx * bd
        ww = rg.uniform(width[0], width[1], m)
        self.parts.append(np.stack([ax, ay, bx, by, mx, my, ww, -dy, dx], 1))
        return self

    def segs(self, arr):
        """Add ready-made strokes: rows (x0, y0, x1, y1, width[, bend fraction])."""
        arr = np.asarray(arr, float)
        ax, ay, bx, by, ww = arr[:, 0], arr[:, 1], arr[:, 2], arr[:, 3], arr[:, 4]
        dx, dy = bx - ax, by - ay
        ll = np.hypot(dx, dy) + 1e-9
        nx, ny = -dy / ll, dx / ll
        bd = (arr[:, 5] if arr.shape[1] > 5 else 0.0) * ll
        mx, my = (ax + bx) * 0.5 + nx * bd, (ay + by) * 0.5 + ny * bd
        self.parts.append(np.stack([ax, ay, bx, by, mx, my, ww, nx, ny], 1))
        return self

    def draw(self, c, colors, a=1.0, blur=0.0, blend=None, clip_to=None):
        if not self.parts:
            return
        S = np.concatenate(self.parts)
        cols = colors if isinstance(colors, (list, tuple)) and not isinstance(colors[0], (int, float)) else [colors]
        pick = self.rg.randint(0, len(cols), len(S))
        if clip_to is not None:
            c.save()
            c.clipPath(clip_to, skia.ClipOp.kIntersect, True)
        for ci, cc in enumerate(cols):
            p = skia.Path()
            for ax, ay, bx, by, mx, my, w, nx, ny in S[pick == ci].tolist():
                p.moveTo(ax, ay)
                p.quadTo(mx + nx * w, my + ny * w, bx, by)
                p.quadTo(mx - nx * w, my - ny * w, ax, ay)
                p.close()
            c.drawPath(p, paint(cc, a, blend, None, blur))
        if clip_to is not None:
            c.restore()


# ----------------------------------------------------------------------------- flow fields from typed spines
class Flow:

    def __init__(self, spines, F=454, step=5.0):
        from scipy.spatial import cKDTree
        P_, T_ = [], []
        for sp in spines:
            xy, _ = spline_xy(K(sp, F), step=step)
            d = np.gradient(xy, axis=0)
            d /= (np.hypot(d[:, 0], d[:, 1])[:, None] + 1e-9)
            P_.append(xy)
            T_.append(d)
        self.P = np.concatenate(P_)
        self.T = np.concatenate(T_)
        self.tree = cKDTree(self.P)

    def dir(self, x, y):
        q = np.stack([np.asarray(x, float), np.asarray(y, float)], -1)
        k = min(4, len(self.P))
        d, i = self.tree.query(q, k=k)
        w = 1.0 / (d + 6.0) ** 2
        t = (self.T[i] * w[..., None]).sum(-2)
        t /= (np.hypot(t[..., 0], t[..., 1])[..., None] + 1e-9)
        return t[..., 0], t[..., 1]

    def deg(self, x, y):
        dx, dy = self.dir(x, y)
        return np.degrees(np.arctan2(dy, dx))

    def lines(self, px, py, nb, nf, step=6.0):
        px, py = np.asarray(px, float), np.asarray(py, float)
        out = np.empty((len(px), nb + nf + 1, 2))
        out[:, nb, 0], out[:, nb, 1] = px, py
        for sgn, cnt in ((1.0, nf), (-1.0, nb)):
            qx, qy = px.copy(), py.copy()
            for k in range(1, cnt + 1):
                dx, dy = self.dir(qx, qy)
                qx = qx + sgn * dx * step
                qy = qy + sgn * dy * step
                j = nb + int(sgn) * k
                out[:, j, 0], out[:, j, 1] = qx, qy
        return out


def region_points(region, n, rg):
    """n seeded random points inside a path (art coordinates)."""
    h = Hatch.__new__(Hatch)
    h.rg = rg
    h.parts = []
    return h.points(region, n)


def tongues(c, region, flow, n, seed, cols, length=(40, 120), width=(5, 16), edge="#3d3031", edge_w=(0.8, 1.7),
            edge_a=(0.45, 0.9), pale=0.0, pale_cols=("#f4e9e8", "#ecd9d6"), a=(0.75, 1.0), back=(0.2, 0.6), step=6.0,
            wob=0.10, clip_to=None, blur=0.5, peak=(0.25, 0.6), w0=0.25, w1=0.0, seeds=None, blend=None):
    """Flame / feather shaped forms that follow a Flow: n ribbons seeded inside `region`; each is filled with one
    of `cols` (or, with probability `pale`, a pale highlight colour) and gets a brush outline that swells and thins."""
    rg = rng_for("s08tongues", seed)
    if seeds is not None:
        xs, ys = np.asarray(seeds[0], float), np.asarray(seeds[1], float)
    else:
        xs, ys = region_points(region, n, rg)
    m = len(xs)
    if m == 0:
        return
    ll = rg.uniform(length[0], length[1], m)
    bk = rg.uniform(back[0], back[1], m)
    nb = np.maximum(1, (ll * bk / step).astype(int))
    nf = np.maximum(2, (ll * (1 - bk) / step).astype(int))
    L_ = flow.lines(xs, ys, int(nb.max()), int(nf.max()), step)
    mid = int(nb.max())
    if clip_to is not None:
        c.save()
        c.clipPath(clip_to, skia.ClipOp.kIntersect, True)
    for i in range(m):
        xy = L_[i, mid - nb[i]: mid + nf[i] + 1].copy()
        k = len(xy)
        # hand wobble: a slow sideways drift
        t = np.linspace(0, 1, k)
        d = np.gradient(xy, axis=0)
        nn = np.hypot(d[:, 0], d[:, 1]) + 1e-9
        off = np.sin(t * math.pi * rg.uniform(0.6, 1.8) + rg.uniform(0, 6.28)) * ll[i] * wob * rg.uniform(-1, 1)
        xy[:, 0] += -d[:, 1] / nn * off
        xy[:, 1] += d[:, 0] / nn * off
        w = rg.uniform(*width)
        wid = wprofile(xy, w, w0, w1, rg.uniform(*peak))
        p = skia.Path()
        ribbon(p, xy, wid)
        is_pale = rg.rand() < pale
        col_ = pale_cols[rg.randint(len(pale_cols))] if is_pale else cols[rg.randint(len(cols))]
        c.drawPath(p, paint(col_, rg.uniform(*a), blend, None, blur))
        ew = rg.uniform(*edge_w)
        if ew > 0:
            c.drawPath(p, paint(edge, rg.uniform(*edge_a) * (0.8 if is_pale else 1.0), style="stroke", w=ew, blur=0.35))
    if clip_to is not None:
        c.restore()
