"""pencil()   a typed line drawn as graphite: hand tremor, pressure (width and darkness change along the stroke), small lifts, an optional lighter restated second line pencils()  several of them bloom()    watercolour blooms: seeded soft blobs of the given tones inside a typed region pool()     pigment pooled along the inside of a region's edge (the dark rim of a dried wash) scumble()  short pencil hatching inside a region, following a typed direction (number, function or Flow) wander()   the finished art (my own render) displaced by slow seeded noise: every edge wanders 1-2 px"""
import math

from dn import *
import numpy as np
import skia

from .s08_adam_base import *


def pencil(c, spec, w=None, color=INK, a=0.9, F=None, seed=None, wob=0.45, w0=0.3, w1=0.3, peak=0.5, gap=0.10,
           restate=0.0, wk=1.0, blur=0.3, blend=None):
    """A pencil line through `spec` (art coordinates, or frame-F pixels when F is given).
    w = width at the peak (art px, or frame-F px with F); per-point widths in the string when w is None."""
    P_, C, E = K(spec, F) if F is not None else pts(spec)
    if len(P_) < 2:
        return
    rg = rng_for("s08pencil", seed if seed is not None else (round(float(P_[0, 0]), 1), round(float(P_[-1, 1]), 1), len(P_)))
    xy, u = spline_xy((P_, C, E), step=1.3)
    if E is not None and w is None:
        wid = np.interp(u, np.arange(len(E), dtype=float), E) * (LW if F is not None else 1.0) * wk
    else:
        wid = wprofile(xy, (LW * w / KEYS[F]) if F is not None else w, w0, w1, peak) * wk
    pencil_draw(c, xy, wid, rg, color, a, wob, gap, blur, blend)
    if restate > 0 and len(xy) > 12:
        i0 = int(rg.uniform(0.05, 0.4) * len(xy))
        i1 = int(rg.uniform(0.6, 0.95) * len(xy))
        d = np.gradient(xy, axis=0)
        ll = np.hypot(d[:, 0], d[:, 1]) + 1e-9
        sh = rg.uniform(0.7, 1.4) * (1 if rg.rand() < 0.5 else -1) * max(0.6, float(wid.max()) * 0.6)
        xy2 = (xy + np.stack([-d[:, 1] / ll, d[:, 0] / ll], 1) * sh)[i0:i1]
        for k, p in pencil_path(xy2, wid[i0:i1] * 0.6, rg, wob, gap * 2):
            c.drawPath(p, paint(color, a * k * restate, blend, None, blur))


def pencils(c, specs, w, color=INK, a=0.9, F=None, **kw):
    for i, s_ in enumerate(specs):
        if isinstance(s_, tuple):
            pencil(c, s_[0], s_[1], color, a if len(s_) < 3 else s_[2], F, **kw)
        else:
            pencil(c, s_, w, color, a, F, **kw)


def _blob(rg, x, y, r, ang=0.0, stretch=1.0):
    n = 9
    t = np.arange(n) * (2 * math.pi / n) + rg.uniform(0, 1)
    rr = r * rg.uniform(0.62, 1.25, n)
    px, py = np.cos(t) * rr * stretch, np.sin(t) * rr
    ca, sa = math.cos(ang), math.sin(ang)
    return path(np.stack([x + px * ca - py * sa, y + px * sa + py * ca], 1))


def bloom(c, region, seed, cols, n, size=(8.0, 26.0), a=(0.10, 0.28), blur=4.0, ang=0.0, stretch=1.0, blend=None,
          clip_to=True, F=None):
    """Seeded soft blobs of `cols` inside `region` (a path): the uneven drying of a watercolour wash.
    ang (degrees) and stretch make them longer along one direction; sizes in art px (frame-F px with F)."""
    rg = rng_for("s08bloom", seed)
    k = 1.0 / KEYS[F] if F is not None else 1.0
    xs, ys = region_points(region, n, rg)
    if clip_to:
        c.save()
        c.clipPath(region, skia.ClipOp.kIntersect, True)
    for x, y in zip(xs.tolist(), ys.tolist()):
        r = rg.uniform(*size) * k
        aa = math.radians((ang(x, y) if callable(ang) else ang) + rg.uniform(-25, 25))
        c.drawPath(_blob(rg, x, y, r, aa, stretch), paint(cols[rg.randint(len(cols))], rg.uniform(*a), blend, None, blur * k))
    if clip_to:
        c.restore()


def pool(c, region, color, w=3.0, a=0.3, blur=1.6, blend=None):
    """Pigment pooled inside the edge of a wash: a soft darker rim, drawn inside `region` only."""
    c.save()
    c.clipPath(region, skia.ClipOp.kIntersect, True)
    c.drawPath(region, paint(color, a, blend, None, blur, style="stroke", w=w))
    c.restore()


def scumble(c, region, seed, ang, n, cols, a=0.3, length=(6.0, 18.0), width=(0.35, 0.8), jitter=10.0, bend=(-0.08, 0.08),
            blur=0.0, blend=None, clip_to=None):
    """Pencil hatching inside `region`: n short lens strokes along `ang` (degrees, a function (x, y) -> degrees,
    or a Flow)."""
    h = Hatch(("sc", seed))
    fn = ang.deg if isinstance(ang, Flow) else ang
    h.add(region, n, fn, length=length, width=width, jitter=jitter, bend=bend)
    h.draw(c, cols, a=a, blur=blur, blend=blend, clip_to=region if clip_to is None else clip_to)


_WANDER = {}


def _knots(period, seed):
    key = (period, seed)
    if key not in _WANDER:
        rg = rng_for("s08wander", seed)
        nx, ny = int((AW + 200) / period) + 4, int((AH + 200) / period) + 4
        _WANDER[key] = rg.uniform(-1.0, 1.0, (2, ny, nx))
    return _WANDER[key]


def wander_field(ax, ay, amount=1.3):
    """Displacement (dx, dy in art px) at art coordinates ax, ay (arrays, MARG-relative like the art itself):
    smooth seeded noise, a slow part (knots every 46 art px) and a third as much of a quick part (every 15 px)."""
    from scipy import ndimage as ndi
    dx = np.zeros(ax.shape, np.float32)
    dy = np.zeros(ax.shape, np.float32)
    for period, amp, seed in ((46.0, 1.0, "slow"), (15.0, 0.34, "quick")):
        kn = _knots(period, seed)
        u = (ax + 100.0 + MARG) / period + 1.0
        v = (ay + 100.0 + MARG) / period + 1.0
        dx += amp * amount * ndi.map_coordinates(kn[0], [v, u], order=3, mode="nearest").astype(np.float32)
        dy += amp * amount * ndi.map_coordinates(kn[1], [v, u], order=3, mode="nearest").astype(np.float32)
    return dx, dy


def wander(a, x0, y0, ppa, amount=1.3):
    """Hand tremor for the whole painting: every pixel of my finished art (array a; its pixel (0, 0) sits at art
    coordinates x0, y0; ppa = pixels per art px) is fetched from a slightly shifted place, so ruled edges and
    clean curves wander by a pixel or two the way a drawn line does.  Works on my render only."""
    from scipy import ndimage as ndi
    h, w = a.shape[:2]
    gx = x0 + (np.arange(0, w + 8, 8, dtype=np.float32) + 0.5) / ppa          # field on a coarse grid, then stretched
    gy = y0 + (np.arange(0, h + 8, 8, dtype=np.float32) + 0.5) / ppa
    AX, AY = np.meshgrid(gx, gy)
    dx, dy = wander_field(AX, AY, amount)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    cy, cx = yy / 8.0, xx / 8.0
    dxf = ndi.map_coordinates(dx, [cy, cx], order=1, mode="nearest") * ppa
    dyf = ndi.map_coordinates(dy, [cy, cx], order=1, mode="nearest") * ppa
    out = np.empty_like(a)
    for i in range(a.shape[2]):
        out[..., i] = ndi.map_coordinates(a[..., i], [yy + dyf, xx + dxf], order=1, mode="nearest")
    return out
