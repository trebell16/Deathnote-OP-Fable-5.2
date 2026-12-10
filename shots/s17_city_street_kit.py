"""The street is painted dark-first inside one poster layer (blur 1.3, contrast 1.7 about mid grey): black ground, shadowed road surfaces as navy / blue-grey patches, then the white and pale fragments as typed irregular shapes, then black marks on them, then seeded speckle inside typed zones. All coordinates are SCREEN coordinates of pale ground (900,850), mid blue-grey (690,610) / (1500,960), black (650,1000)."""
import math

from dn import *
import skia

from .s17_city_kit import mask_noise, kb

SY = 833.0
POST_K = 1.7


def pre(h):
    """a final tone '#rrggbb' -> the tone to paint inside the poster layer (inverse of its contrast curve)."""
    v = [int(h[i:i + 2], 16) / 255.0 for i in (1, 3, 5)]
    return tuple(int(max(0, min(255, round(((x - 0.5) / POST_K + 0.5) * 255)))) for x in v)


WH = pre("#e9e7f0")      # white
LT = pre("#c6c7d8")      # light grey
PL = pre("#a2a6bc")      # pale ground
MD = pre("#666a80")      # mid blue-grey (a road surface in half shade)
DN = pre("#2c3048")      # dark navy (a surface in shade)
BK = pre("#04050a")      # black


def P(*specs):
    """typed point strings -> closed smooth paths (built once at import)."""
    return [path(s) for s in specs]


def fills(c, shapes, tone, blur=0.0, a=None):
    for sh in shapes:
        fill(c, sh, tone, a=a, blur=blur)


def lines(c, specs, tone, w, a=None):
    """open smooth strokes of one width through typed points."""
    for s in specs:
        stroke(c, path(s, closed=False), tone, w, a=a)


def dots(c, items, tone):
    """small round / oval marks: (x, y, r) or (x, y, rx, ry, rot)."""
    for it in items:
        if len(it) == 3:
            fill(c, circle(*it), tone)
        else:
            fill(c, ellipse(*it), tone)


def speck(c, zone, n, key, tone, smin=1.2, smax=3.4, elong=1.0, rot=None, keep=None, nf=0.02, a=None):
    """n seeded specks (small ovals; elong > 1 stretches some into dashes along `rot` degrees) inside a typed
    zone.  keep: fraction left after a coarse noise mask, so the specks stand in irregular clusters."""
    b = zone.getBounds()
    with clip(c, zone):
        with layer(c, a=1.0 if a is None else a):
            for i in range(n):
                rg = rng_for("s17spk", key, i)
                x = rg.uniform(b.left(), b.right())
                y = rg.uniform(b.top(), b.bottom())
                s = rg.uniform(smin, smax)
                ang = rg.uniform(0, 180) if rot is None else rot + rg.uniform(-14, 14)
                fill(c, ellipse(x, y, s * rg.uniform(1.0, max(1.0, elong)), s * rg.uniform(0.55, 1.0), ang), tone)
            if keep is not None:
                mask_noise(c, zone, nf, nf, 400.0 + key, bias=kb(keep))


def mottle(c, zone, tone, key, keep=0.3, f=0.03, fy=None, a=None):
    """hard-edged seeded blotches of one tone inside a typed zone (texture of a shaded roof or of rough ground)."""
    with clip(c, zone):
        fill(c, zone, shader=noise(f, f if fy is None else fy, 3, 300.0 + key, color=tone, gain=8.0, bias=kb(keep)),
             a=a)


import numpy as np


def _run(spec, step=3.0):
    """points along a smooth spine with unit tangents and the running length."""
    Pp = sample_spline(spec, False, step)[0]
    d = np.diff(Pp, axis=0)
    L = np.maximum(np.hypot(d[:, 0], d[:, 1]), 1e-6)
    T = np.vstack([d / L[:, None], (d[-1] / L[-1])[None, :]])
    return Pp, T, np.concatenate([[0.0], np.cumsum(L)])


def _at(run, dist, off=0.0):
    """(x, y, angle in degrees) at running length dist, moved `off` px to the right of the direction of travel."""
    Pp, T, s = run
    i = min(int(np.searchsorted(s, dist)), len(Pp) - 1)
    return Pp[i][0] - T[i][1] * off, Pp[i][1] + T[i][0] * off, math.degrees(math.atan2(T[i][1], T[i][0]))


def side(spec, off, step=14.0):
    """the curve `off` px to the right of a spine, as a point string."""
    run = _run(spec)
    n = max(2, int(run[2][-1] / step))
    return " ".join("%.1f,%.1f" % _at(run, run[2][-1] * k / n, off)[:2] for k in range(n + 1))


def lane_dashes(c, spec, off, tone, w=2.0, dash=11.0, gap=12.0, a=None):
    run = _run(spec)
    d = dash * 0.5
    while d + dash < run[2][-1]:
        x0, y0, _ = _at(run, d, off)
        x1, y1, _ = _at(run, d + dash, off)
        stroke(c, line(x0, y0, x1, y1), tone, w, a=a, cap="butt")
        d += dash + gap


def car_marks(c, spec, offs, key, tone, every=30.0, keep=0.55, size=(9.0, 4.5), d0=8.0):
    """car marks (small rounded rectangles lying along the road) strung on the lanes at lateral offsets `offs`."""
    run = _run(spec)
    for k, off in enumerate(offs):
        d = d0 + rnd("s17c0", key, k) * every
        j = 0
        while d < run[2][-1] - 6:
            if rnd("s17cp", key, k, j) < keep:
                x, y, ang = _at(run, d, off + (rnd("s17cj", key, k, j) - 0.5) * 2.0)
                with xf(c, x, y, rot=ang):
                    fill(c, rect(-size[0] / 2, -size[1] / 2, size[0], size[1], 1.4), tone)
            d += every * (0.7 + 0.6 * rnd("s17cd", key, k, j))
            j += 1


def kerbs(c, spec, w, tone, kw=2.4, a=None):
    """two continuous kerb lines along the sides of a road of width w."""
    for off in (-w / 2.0, w / 2.0):
        stroke(c, path(side(spec, off), closed=False), tone, kw, a=a, cap="butt")


def ribbon(c, spec, w, surf, kerb=None, kw=2.4, kerb_a=None, dash=None, cars=None, key=0):
    """one road: surface (None = leave what is there), kerb lines, lane dashes (tone, dash, gap, width), car marks
    (tone, lateral offsets, spacing, keep, size)."""
    if surf is not None:
        stroke(c, path(spec, closed=False), surf, w, cap="butt")
    if kerb is not None:
        kerbs(c, spec, w, kerb, kw, kerb_a)
    if dash is not None:
        lane_dashes(c, spec, 0.0, dash[0], dash[3], dash[1], dash[2])
    if cars is not None:
        car_marks(c, spec, cars[1], key, cars[0], cars[2], cars[3], cars[4])
