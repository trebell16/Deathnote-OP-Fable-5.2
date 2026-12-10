"""Shot 22 (frames 2710..2841): dark red room; a long-haired figure sits in a carved red armchair, a man in a
long olive coat lies back across it in the foreground; candle sconces, clock, glass lamp; the camera tilts up
at constant speed. Art typed in frame-2775 coordinates (top of the wall from 2841, bottom from 2710)."""
from dn import *
import skia

from .s22_armchair_cam import WALL, FIG, FG
from .s22_armchair_room import draw_wall, draw_flames, X0, Y0, X1, Y1
from .s22_armchair_chair import draw_chair
from .s22_armchair_woman2 import draw_woman, draw_hand
from .s22_armchair_fg import draw_fg


import math as _math
import numpy as _np

_N32 = {}


def _n32(w, h):
    return skia.Surface.MakeRaster(skia.ImageInfo.Make(int(w), int(h), skia.kN32_ColorType, skia.kPremul_AlphaType))


def _cached(ctx, key, draw_fn, x0, y0, x1, y1, res=1.0):
    """static layer drawn once per output scale into a native-format (N32) image: transformed N32 -> N32 blits are
    ~20x faster in this Skia build than any RGBA blit"""
    k = (key, ctx.scale, res)
    if k not in _N32:
        ppa = ctx.scale * res
        sf = _n32(_math.ceil((x1 - x0) * ppa), _math.ceil((y1 - y0) * ppa))
        cv = sf.getCanvas()
        cv.clear(0)
        cv.scale(ppa, ppa)
        cv.translate(-x0, -y0)
        draw_fn(cv)
        _N32[k] = sf.makeImageSnapshot()
    return _N32[k]


_LIN = skia.SamplingOptions(skia.FilterMode.kLinear)
_PLAIN = skia.Paint()


def _blit(c, img, x0, y0, x1, y1):
    c.drawImageRect(img, skia.Rect.MakeWH(img.width(), img.height()), skia.Rect.MakeLTRB(x0, y0, x1, y1), _LIN, _PLAIN)


_WORK = {}


def draw(c, f, ctx):
    """everything is composited on a private N32 surface at output size, then copied into the frame with
    writePixels (device pixels; the frame canvas is fully covered)"""
    f = judder(f, 1) if f <= 2754.0 else judder(f, 3)
    w, h = ctx.w, ctx.h
    if (w, h) not in _WORK:
        _WORK[(w, h)] = (_n32(w, h), _np.empty((h, w, 4), _np.uint8))
    sf, buf = _WORK[(w, h)]
    cv = sf.getCanvas()
    cv.save()
    cv.resetMatrix()
    cv.scale(w / 1920.0, h / 1080.0)
    cv.drawPaint(paint("#120806"))
    with xf(cv, m=WALL.matrix(f)):
        _blit(cv, _cached(ctx, "s22wall", draw_wall, X0, Y0, X1, Y1, res=0.5), X0, Y0, X1, Y1)
        draw_flames(cv, f)
    draw_fig(cv, f, ctx)
    draw_man(cv, f, ctx)
    with xf(cv, m=FIG.matrix(f)):
        _blit(cv, _cached(ctx, "s22hand", draw_hand, 1340, 640, 1720, 960, res=1.5), 1340, 640, 1720, 960)
    cv.restore()
    info = skia.ImageInfo.Make(w, h, skia.kN32_ColorType, skia.kPremul_AlphaType)
    sf.readPixels(info, buf, w * 4)
    c.writePixels(info, buf, w * 4, 0, 0)


def _fig_layer(cv):
    draw_chair(cv)
    draw_woman(cv)


FX0, FY0, FX1, FY1 = 100, -200, 1800, 1400


def draw_fig(c, f, ctx):
    with xf(c, m=FIG.matrix(f)):
        _blit(c, _cached(ctx, "s22fig", _fig_layer, FX0, FY0, FX1, FY1), FX0, FY0, FX1, FY1)


GX0, GY0, GX1, GY1 = 100, 80, 1900, 1420


def draw_man(c, f, ctx):
    with xf(c, m=FG.matrix(f)):
        _blit(c, _cached(ctx, "s22fg", draw_fg, GX0, GY0, GX1, GY1), GX0, GY0, GX1, GY1)
