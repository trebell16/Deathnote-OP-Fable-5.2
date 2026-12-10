"""Shot 28 floor: teal / black checkerboard in 2D perspective (rows shrinking toward a horizon far above the frame, columns converging on a vanishing point straight above the centre, a slight bend of the rows). yl = yh + A / (D - v);  x = xc + u * kw * (yl - yh);  y = yl + kb * (x - xc)^2 + t * (x - xc) tile (i, j) is dark when i + j is even."""
import math

from dn import *
import numpy as np
import skia

_FITS = [
    (3057, 945.474, -1787.13, 0.131475, 30671.8, 17.4839, 3.1255e-05, 0.00393),
    (3059, 948.382, -1633.05, 0.137187, 27495.9, 16.9067, 3.01593e-05, 0.00551),
    (3060, 949.268, -1581.86, 0.138284, 26564.9, 16.7245, 2.81279e-05, 0.00384),
    (3061, 950.596, -1521.58, 0.140516, 25720.3, 16.6831, 3.23333e-05, 0.00270),
    (3063, 951.222, -1520.64, 0.140437, 25777.9, 16.7087, 3.16556e-05, 0.00260),
    (3064, 949.299, -1433.52, 0.142453, 24710.1, 16.6390, 2.81304e-05, 0.00294),
    (3065, 947.865, -1365.54, 0.145868, 23546.9, 16.4526, 3.03565e-05, 0.00189),
    (3066, 945.540, -1471.11, 0.134337, 27491.7, 17.6450, 2.44289e-05, 0.00251),
    (3068, 950.261, -891.002, 0.172265, 16523.2, 15.2755, 2.77126e-05, -0.00590),
    (3070, 951.889, -716.152, 0.187433, 13927.4, 14.6189, 2.59389e-05, 0.00035),
    (3071, 952.286, -764.023, 0.176504, 15611.4, 15.3923, 2.39059e-05, 0.00041),
    (3073, 951.705, -767.111, 0.175802, 15758.6, 15.4632, 2.42778e-05, -0.00012),
    (3074, 955.348, -769.634, 0.171860, 15642.8, 15.3382, 8.32267e-06, -0.00015),
    (3075, 956.049, -1085.26, 0.121865, 21617.7, 16.0556, -2.19911e-05, -0.00206),
    (3076, 960.910, -1069.45, 0.122726, 20693.3, 15.6477, -1.96973e-05, 0.00456),
]


def _params(f):
    """interpolate the fitted model; rows are interpolated in screen space (row lines), not raw params"""
    F = [k[0] for k in _FITS]
    if f <= F[0]:
        return _FITS[0][1:], _FITS[0][1:], 0.0
    if f >= F[-1]:
        return _FITS[-1][1:], _FITS[-1][1:], 0.0
    i = max(j for j in range(len(F)) if F[j] <= f)
    if i == len(F) - 1:
        return _FITS[i][1:], _FITS[i][1:], 0.0
    t = (f - F[i]) / (F[i + 1] - F[i])
    return _FITS[i][1:], _FITS[i + 1][1:], t


def _P(p, u, v):
    xc, yh, kw, A, D, kb, t = p
    yl = yh + A / (D - v)
    x = xc + u * kw * (yl - yh)
    dx = x - xc
    return x, yl + kb * dx * dx + t * dx


def point(f, u, v):
    p0, p1, t = _params(f)
    x0, y0 = _P(p0, u, v)
    if t == 0.0:
        return x0, y0
    x1, y1 = _P(p1, u, v)
    return x0 + (x1 - x0) * t, y0 + (y1 - y0) * t


_YS5 = [60, 200, 330, 556, 1060]
_LA = ["#1c836e", "#1b8979", "#1b5766", "#152b49", "#070f18"]
_LB = ["#418a6a", "#3ba283", "#23ae95", "#1a3455", "#050e16"]
_DA = ["#1b211b", "#121c15", "#171712", "#140909", "#050506"]
_DB = ["#1e2f24", "#1d2e22", "#223228", "#140d0c", "#040302"]


def look_k(f):
    """0 = colours of the far framing, 1 = the near framing (the top brightens while the floor recedes)"""
    return ramp(f, 3063, 3069, kind="io")


NSUB = 6


def _tile_path(f, i, j):
    pts_ = []
    for k in range(NSUB):
        pts_.append(point(f, i + k / NSUB, j))
    for k in range(NSUB):
        pts_.append(point(f, i + 1, j + k / NSUB))
    for k in range(NSUB):
        pts_.append(point(f, i + 1 - k / NSUB, j + 1))
    for k in range(NSUB):
        pts_.append(point(f, i, j + 1 - k / NSUB))
    p = skia.Path()
    p.moveTo(*pts_[0])
    for q in pts_[1:]:
        p.lineTo(*q)
    p.close()
    return p, pts_


def _rows(f):
    """row indices whose band touches the frame"""
    out = []
    for j in range(-30, 20):
        y0 = point(f, 0, j)[1]
        y1 = point(f, 0, j + 1)[1]
        if y1 < -40 or y0 > 1120 or y1 <= y0:
            continue
        out.append(j)
    return out


_TEX = {}


def _tex(seed):
    if seed not in _TEX:
        _TEX[seed] = noise(0.012, 0.02, 4, seed, kind="fractal")
    return _TEX[seed]


def draw_floor(c, f):
    k = look_k(f)
    # light base: vertical gradient over the whole frame
    cols = [mix(a, b, k) for a, b in zip(_LA, _LB)]
    pos = [(y + 60) / 1260.0 for y in _YS5]
    c.drawPaint(paint(shader=lin((0, -60), (0, 1200), cols, pos)))
    rows = _rows(f)
    dark = skia.Path()
    for j in rows:
        xl = 0
        for i in range(-40, 40):
            if (i + j) % 2:
                continue
            x0, _ = point(f, i, j + 1)
            x1, _ = point(f, i + 1, j + 1)
            xa, _ = point(f, i, j)
            xb, _ = point(f, i + 1, j)
            if max(x1, xb) < -20 or min(x0, xa) > 1940:
                continue
            p, _ = _tile_path(f, i, j)
            dark.addPath(p)
    dcols = [mix(a, b, k) for a, b in zip(_DA, _DB)]
    fill(c, dark, shader=lin((0, -60), (0, 1200), dcols, pos), blur=2.5)
    # mottled stone texture in the dark tiles (brown / grey / rust blotches)
    with clip(c, dark):
        c.drawPaint(paint(shader=noise(0.010, 0.016, 4, 3.0, kind="fractal", mono=False), a=0.10, blend="screen"))
        c.drawPaint(paint(shader=noise(0.022, 0.03, 3, 7.0, kind="turb", color="#5a1c10"), a=0.15, blend="screen"))
        # shadow band along the top (far) edge of every dark tile
        for j in rows:
            for i in range(-40, 40):
                if (i + j) % 2:
                    continue
                xa, ya = point(f, i, j)
                xb, yb = point(f, i + 1, j)
                if max(xa, xb) < -20 or min(xa, xb) > 1940:
                    continue
                h = point(f, i, j + 1)[1] - ya
                stroke(c, line(xa, ya + h * 0.04, xb, yb + h * 0.04), "#000000", w=max(2.0, h * 0.10), a=0.35, blur=3)
