"""carry point strings typed in one frame's screen coordinates into another frame's. the red head and the silver eye jewel of the gold skull): the picture slides left and DOWN, per-frame steps of one or two units (unit ~ -7.8 x, +8.55 y px); 2956 repeats 2955. Total 2842->2955: -1403, +1539 px. anchor (950,525 at 2842)."""
import math

from dn import *
import skia

STEPS = """-8,8.6 -8,8.6 -15.8,17.2 -8,8.4 -16,17 -16,17 -8,8.6 -16,17 -8,8.6 -15.8,17.4 -15.8,17.2 -8,8.4 -15.8,17
-8,8.6 -15.8,17 -15.8,17 -8,8.4 -15.8,17 -8,8.6 -15.8,17.4 -15.8,17 -8,8.4 -15.8,16.8 -8,8.6 -15.8,17.2
-15.8,17.2 -7.8,8.6 -15.8,17.2 -7.8,8.4 -15.6,17 -15.6,17 -8,8.6 -15.8,17.2 -7.8,8.4 -15.6,17 -15.6,17.2
-8,8.6 -15.8,17.2 -7.8,8.6 -15.4,17.2 -7.8,8.6 -15.8,17.2 -15.8,17.2 -7.8,8.6 -15.8,17.2 -7.8,8.6 -15.6,16.8
-15.6,17 -7.8,8.6 -15.6,17.4 -7.8,8.6 -15.6,17.2 -15.6,17.2 -7.8,8.4 -15.4,17 -7.8,8.6 -15.6,17.2 -15.6,17.2
-8,8.6 -15.8,17.2 -7.8,8.6 -15.6,17.2 -15.6,17.2 -8,8.4 -15.8,17 -8,8.4 -15.6,17 -15.6,17 -7.8,8.6 -15.6,17.2
-7.8,8.6 -15.6,17.2 -15.6,17.2 -7.8,8.6 -15.4,17.2 -7.8,8.6 -15.4,17 -15.4,17 -7.8,8.6 -15.8,17.2 -7.8,8.6
-15.4,17 -15.4,17 -7.8,8.4 -15.4,17 -7.8,8.4 -15.2,17.2 -15,17.2 -7.8,8.4 -15.4,17 -7.8,8.4 -15.2,17.2
-15.2,17.2 -7.8,8.4 -15.4,17 -7.8,8.4 -15.2,17.4 -15.2,17.4 -7.6,8.4 -15.2,17 -7.6,8.4 -15,17 -15,17 -7.8,8.4
-15.4,17 -7.8,8.4 -15,17.4 -15,17.4 -7.6,8.4 -15.4,16.8 -7.6,8.4 -15,17.2 -15,17.2 0,0"""

F0, F1 = 2842, 2956
_D = {F0: (0.0, 0.0)}
_x = _y = 0.0
for _i, _s in enumerate(STEPS.split()):
    _a, _b = _s.split(",")
    _x += float(_a)
    _y += float(_b)
    _D[F0 + 1 + _i] = (_x, _y)
ANCHOR = (950.0, 525.0)
ZOOM = Track([(2842, 1.0), (2880, 1.0134), (2920, 1.0320), (2956, 1.045)])


def cam_D(f):
    """cumulative pan of the anchor at (possibly fractional) frame f"""
    f = min(max(f, F0), F1)
    i = int(math.floor(f))
    t = f - i
    a = _D[i]
    b = _D[min(i + 1, F1)]
    return a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t


def cam_coef(f, key, par=1.0):
    dk = cam_D(key)
    df = cam_D(f)
    k = float(ZOOM(f)) / float(ZOOM(key))
    ax, ay = ANCHOR
    tx = ax + df[0] * par - k * (ax + dk[0] * par)
    ty = ay + df[1] * par - k * (ay + dk[1] * par)
    return k, tx, ty


def cam_matrix(f, key, par=1.0):
    k, tx, ty = cam_coef(f, key, par)
    return skia.Matrix.MakeAll(k, 0, tx, 0, k, ty, 0, 0, 1)


def conv(spec, f_from, f_to, par=1.0):
    """a point string typed in the screen coords of frame f_from -> the screen coords of frame f_to
    (third values = stroke widths are scaled by the zoom ratio)"""
    k, tx, ty = cam_coef(f_to, f_from, par)
    out = []
    for tok in spec.split():
        sharp = tok.endswith("!")
        v = tok.rstrip("!").split(",")
        s = "%.1f,%.1f" % (float(v[0]) * k + tx, float(v[1]) * k + ty)
        if len(v) > 2:
            s += ",%.2f" % (float(v[2]) * k)
        out.append(s + ("!" if sharp else ""))
    return " ".join(out)


def conv_xy(x, y, f_from, f_to, par=1.0):
    k, tx, ty = cam_coef(f_to, f_from, par)
    return x * k + tx, y * k + ty
