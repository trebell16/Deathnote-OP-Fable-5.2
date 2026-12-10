import math

from dn import *
import numpy as np
import skia

__all__ = ["cached", "aff", "hmat", "h_of", "seg_cam", "seg_sim"]


def cached(c, ctx, key, bounds, draw_fn, res=1.0, a=1.0):
    """Draw static art (draw_fn(canvas), in its own art pixels inside `bounds` = x0, y0, x1, y1) through an image
    cache.  Call it inside the camera transform."""
    x0, y0, x1, y1 = bounds

    def fn(cv):
        cv.translate(-x0, -y0)
        draw_fn(cv)

    img, _ = ctx.cache(key, x1 - x0, y1 - y0, fn, res)
    draw_image(c, img, x0, y0, x1 - x0, y1 - y0, a=a)


def aff(a, b, tx, c_, d, ty):
    return skia.Matrix.MakeAll(float(a), float(b), float(tx), float(c_), float(d), float(ty), 0, 0, 1)


def hmat(H):
    return skia.Matrix.MakeAll(*[float(v) for v in np.asarray(H, float).ravel()])


def h_of(v8):
    """(a, b, c, d, e, f, g, h) -> 3x3 numpy matrix."""
    return np.array(list(v8) + [1.0], float).reshape(3, 3)


def seg_cam(p0, p1, q0, q1):
    """Similarity (as a 3x3 numpy matrix) carrying the art segment p0-p1 onto the screen segment q0-q1."""
    p0, p1, q0, q1 = [np.asarray(v, float) for v in (p0, p1, q0, q1)]
    dp, dq = p1 - p0, q1 - q0
    s = math.hypot(*dq) / math.hypot(*dp)
    r = math.atan2(dq[1], dq[0]) - math.atan2(dp[1], dp[0])
    cs, sn = math.cos(r) * s, math.sin(r) * s
    tx = q0[0] - (cs * p0[0] - sn * p0[1])
    ty = q0[1] - (sn * p0[0] + cs * p0[1])
    return np.array([[cs, -sn, tx], [sn, cs, ty], [0, 0, 1.0]])


def seg_sim(p0, p1, q0, q1):
    H = seg_cam(p0, p1, q0, q1)
    return (math.hypot(H[0, 0], H[1, 0]), math.degrees(math.atan2(H[1, 0], H[0, 0])), float(H[0, 2]), float(H[1, 2]))
