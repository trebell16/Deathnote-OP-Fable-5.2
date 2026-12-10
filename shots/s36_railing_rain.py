"""Rain shared by s36_railing and s38_bowed: thin slanted streaks on three depth layers, seeded, wrapped. (+6..+14 luma over the sky), each one visible for about one frame (they travel more than their length per frame)."""
import math

from dn import *
import numpy as np
import skia

# (count, length px, width px, speed px/frame, alpha, blur, seed)
LAYERS = [
    (70, 26, 1.2, 55.0, 0.10, 0.6, "far"),
    (45, 40, 1.8, 80.0, 0.12, 1.0, "mid"),
    (14, 70, 2.6, 120.0, 0.10, 2.0, "near"),
]

SOFT_S36 = [
    (100, 60, 8.0, 0.060, 3.0, "far36"),
    (64, 90, 12.0, 0.070, 4.5, "mid36"),
    (14, 130, 16.0, 0.060, 6.0, "near36"),
]


def _soft_picture(seed, n, k):
    rg = rng_for("rainsoft", seed, k)
    return rg.uniform(-200, 2000, n), rg.uniform(-120, 1000, n), rg.uniform(0.7, 1.3, n), rg.uniform(0.55, 1.0, n)


def draw_rain_soft(c, f, f0=3893, slope=0.38, color="#dff4f4", gain=1.0, layers=SOFT_S36, pitch=0.4):
    """Rain as whole pictures that replace one another (see the note above SOFT_S36)."""
    t = (f - f0) * pitch
    k = int(math.floor(t))
    u = t - k
    ux, uy = slope / math.hypot(slope, 1), 1 / math.hypot(slope, 1)
    for (n, L, w, a, bl, seed) in layers:
        for kk, wgt in ((k, 1.0 - u), (k + 1, u)):
            if wgt < 0.02:
                continue
            xs, ys, ls, al = _soft_picture(seed, n, kk)
            for i in range(n):
                ll = L * ls[i]
                pt = paint(color, min(1.0, a * gain * al[i] * wgt), None, None, bl, style="stroke", w=w, cap="round")
                c.drawLine(xs[i], ys[i], xs[i] + ux * ll, ys[i] + uy * ll, pt)


def _drops(seed, n):
    rg = rng_for("rain", seed)
    return rg.uniform(-300, 2100, n), rg.uniform(0, 1400, n), rg.uniform(0.7, 1.3, n), rg.uniform(0.5, 1.0, n)


_CACHE = {}


def draw_rain(c, f, slope=0.35, color="#dff4f4", gain=1.0, layers=LAYERS):
    span = 1400.0
    ux, uy = slope / math.hypot(slope, 1), 1 / math.hypot(slope, 1)
    for (n, L, w, v, a, bl, seed) in layers:
        key = (seed, n)
        if key not in _CACHE:
            _CACHE[key] = _drops(seed, n)
        xs, ys, ls, al = _CACHE[key]
        pt = paint(color, min(1.0, a * gain), None, None, bl, style="stroke", w=w, cap="round")
        for i in range(n):
            # every drop has its own phase; wrapped vertically so the pattern never visibly repeats in a shot
            yy = (ys[i] + v * (1.0 + 0.15 * (ls[i] - 1.0)) * f) % span - 160
            wrap = math.floor((ys[i] + v * (1.0 + 0.15 * (ls[i] - 1.0)) * f) / span)
            xx = xs[i] + (rnd("rainx", seed, i, wrap) - 0.5) * 900 + yy * slope
            ll = L * ls[i]
            if xx < -120 or xx > 2040 or yy > 1100:
                continue
            # every streak is its own small soft-edged stroke (same picture as one blurred full-frame layer per
            # depth, which costs about 1 s per layer at 1080p in this Skia build)
            c.drawLine(xx, yy, xx + ux * ll, yy + uy * ll, pt)
