"""Shot 15 (frames 2076..2115): Misa lying back, seen close from above at a diagonal: blue hair fanned over a floor with a pool of yellow-green light, fur collar, chain with a cross pendant."""
import dn  # noqa: F401  (before numpy / scipy)
from dn import *
import numpy as np
import skia
from scipy import ndimage as ndi

from . import s15_misa_bg as BG
from . import s15_misa_body as B
from . import s15_misa_face as F
from . import s15_misa_hair as H


CAM_KEYS = [(2076, 1.2, 1.7), (2077, 1.2, 1.7), (2078, -0.9, 1.9), (2079, -1.1, 1.9), (2080, -1.8, 2.0), (2081, -2.0, 2.0),
            (2082, -2.2, 1.9), (2083, -2.2, 1.9), (2084, -2.2, 1.9), (2085, -2.1, 1.8), (2086, -1.9, 1.7), (2087, -1.7, 1.5),
            (2088, -1.0, 1.4), (2089, -0.8, 1.2), (2090, 1.4, 0.9), (2091, 1.8, 1.2), (2092, 1.8, 1.2), (2093, 1.9, 1.9),
            (2094, 2.2, 2.3), (2095, 2.3, 2.8), (2096, 2.1, 2.9), (2097, 1.7, 2.8), (2098, 0.9, 2.8), (2099, 0.4, 2.6),
            (2100, -1.2, 2.3), (2101, -2.2, 1.9), (2102, -2.7, 1.6), (2103, -2.4, 1.4), (2104, -2.1, 1.2),
            (2105, -1.85, 0.9), (2106, -1.4, 0.7), (2107, -1.15, 0.65), (2108, -0.7, 0.45),
            (2109, -0.45, 0.4), (2110, 0.0, 0.0), (2111, 0.35, -0.55), (2112, 0.6, -0.85), (2113, 1.3, -2.05),
            (2114, 1.65, -2.7), (2115, 2.05, -3.3)]
DRIFT = Track([(f, (x, y)) for f, x, y in CAM_KEYS])

FOCUS = Track([(2076, 7.0), (2080, 8.7), (2085, 8.7), (2090, 7.1), (2092, 7.0), (2096, 4.6), (2100, 2.4),
               (2104, 1.0), (2106, 0.0)])


def picture(c):
    """The whole drawing in key-frame (2110) coordinates."""
    BG.floor(c)
    B.cross(c)
    BG.hair_back(c)
    H.hair_behind(c)
    B.body(c)
    F.face(c)
    B.collar(c)
    F.ear(c)
    B.chain(c)
    H.hair_front(c)


PAD = 40


def _padded(c):
    c.translate(PAD, PAD)
    picture(c)


def draw(c, f, ctx):
    img, ppa = ctx.cache("s15_art", 1920 + 2 * PAD, 1080 + 2 * PAD, _padded)
    dx, dy = DRIFT(f)
    m = skia.Matrix.Translate(float(dx) - PAD, float(dy) - PAD)
    m = skia.Matrix.Concat(m, skia.Matrix.Scale(1.0 / ppa, 1.0 / ppa))
    sh = img.makeShader(skia.TileMode.kClamp, skia.TileMode.kClamp, skia.SamplingOptions(skia.CubicResampler.Mitchell()), m)
    c.drawPaint(paint(shader=sh))


_LIN = ((np.arange(256) / 255.0) ** 2.2).astype(np.float32)


def post(rgb, f, ctx):
    s = float(FOCUS(f)) * ctx.scale
    if s < 0.05:
        return rgb
    g = ndi.gaussian_filter(_LIN[rgb], (s, s, 0), mode="nearest")
    return (np.clip(g, 0.0, 1.0) ** (1.0 / 2.2) * 255.0 + 0.5).astype(np.uint8)
