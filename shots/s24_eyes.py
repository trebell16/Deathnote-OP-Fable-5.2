"""Shot 24 (frames 2957..2984): grey hatched close-up of an eye with a red ringed iris, in three jump-cuts each closer than the last (2957..2966, 2967..2976, 2977..2984)."""
import math

from dn import *
import skia

from . import s24_eyes_p1 as P1
from . import s24_eyes_p2 as P2
from . import s24_eyes_p3 as P3


SHAKE = {
    2957: (-2.0, -3.0), 2958: (-2.0, -3.0), 2959: (-0.9, -1.5), 2960: (0.0, 0.0), 2961: (1.2, -1.8),
    2962: (3.8, -6.0), 2963: (4.8, -8.0), 2964: (-0.3, -11.7), 2965: (-5.8, -15.2), 2966: (-8.0, -17.0),
    2967: (-20.0, 32.0), 2968: (-16.1, 24.0), 2969: (-5.6, 13.4), 2970: (5.0, 2.8), 2971: (0.0, 0.0),
    2972: (-10.4, -5.3), 2973: (-15.3, -8.1), 2974: (-22.8, -3.6), 2975: (-30.3, 1.1), 2976: (-36.0, 4.0),
    2977: (-20.0, 30.0), 2978: (-14.0, 23.0), 2979: (-6.3, 15.2), 2980: (2.0, 7.7), 2981: (0.0, 0.0),
    2982: (-4.1, -15.0), 2983: (-6.5, -22.3), 2984: (-6.5, -22.4),
}
KEYS = sorted(SHAKE)


def shake(f):
    i = int(math.floor(f))
    i = max(KEYS[0], min(KEYS[-1], i))
    t = f - i
    a = SHAKE[i]
    b = SHAKE.get(i + 1, a)
    return a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t


def piece(f):
    if f < 2967:
        return 1
    if f < 2977:
        return 2
    return 3


def _static(ctx, key, fn):
    """the art of a piece never changes under the shake: draw it once per output size (margin for the shake)"""
    img, ppa = ctx.cache(("s24", key), 2080, 1240, lambda cv: (cv.translate(80, 80), fn(cv)))
    return img


def _piece_at(c, f, ctx):
    p = piece(f)
    tx, ty = shake(f)
    fn = {1: P1.draw, 2: P2.draw, 3: P3.draw_static}[p]
    img = _static(ctx, p, fn)
    with xf(c, tx, ty):
        draw_image(c, img, -80, -80, 2080, 1240)
        if p == 3:
            P3.draw_highlight(c, f)


JUMP_GHOST = {2966: (2967, 0.30, 16.0), 2967: (2966, 0.26, 16.0), 2976: (2977, 0.30, 16.0), 2977: (2976, 0.26, 16.0)}


def draw(c, f, ctx):
    c.drawPaint(paint("#808080"))
    _piece_at(c, f, ctx)
    g = JUMP_GHOST.get(int(round(f))) if abs(f - round(f)) < 1e-6 else None
    if g is not None:
        with layer(c, a=g[1], blur=g[2]):
            c.drawPaint(paint("#808080"))
            _piece_at(c, float(g[0]), ctx)
    fx.grain(c, ctx, f, 0.025)      # film / paper grain over the whole picture (kept light)


def tsmear(f):
    return int(round(f)) not in JUMP_GHOST
