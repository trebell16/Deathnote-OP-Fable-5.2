"""Shot 12 (frames 1546..1715): Light seen from behind and above on a rooftop ledge over a sepia city in haze. Static camera; Light's figure sways gently and the ledge's surface slides towards the viewer. Cross-dissolve to s13 over 1680..1715 is done by the film build (this file draws the complete picture up to 1715)."""
from dn import *
import numpy as np
import skia
from scipy import ndimage as ndi

from .s12_overlook_bg import draw_glow, draw_ledge_dirt
from .s12_overlook_city import draw_bg
from .s12_overlook_light import draw_light


BODY = Cam([(1546, 1.0060, 1.306, 8.0, -15.4), (1556, 1.0063, 1.398, 10.2, -17.0), (1568, 1.0052, 1.142, 8.1, -14.1),
            (1580, 1.0040, 0.967, 7.3, -11.0), (1592, 1.0020, 0.395, 2.6, -5.0), (1600, 1.0, 0.0, 0.0, 0.0),
            (1608, 0.9976, -0.327, -1.4, 5.6), (1620, 0.9941, -0.950, -4.6, 15.5), (1632, 0.9949, -1.121, -6.8, 16.9),
            (1644, 0.9941, -1.136, -6.5, 18.5), (1656, 0.9940, -1.150, -7.4, 18.1), (1668, 0.9952, -0.975, -6.4, 14.6),
            (1676, 0.9981, -0.897, -7.6, 10.2), (1695, 1.0, -0.6, -5.5, 7.0), (1716, 1.0, -0.3, -3.0, 3.5)])
HEAD = Cam([(1546, 1.0107, 0.142, -8.1, -5.1), (1552, 1.0107, 0.142, -8.1, -5.1), (1560, 1.0153, -0.543, -17.0, 0.2),
            (1568, 1.0076, -0.300, -9.7, 0.4), (1576, 1.0042, -0.466, -9.0, 4.4), (1584, 1.0020, -0.257, -5.4, 2.2),
            (1592, 0.9988, 0.073, 0.2, 0.1), (1600, 1.0, 0.0, 0.0, 0.0), (1608, 1.0061, -0.374, -6.2, 1.0),
            (1616, 1.0078, -0.595, -8.7, 2.6), (1624, 1.0109, -1.035, -13.4, 6.3), (1632, 1.0110, -1.220, -15.1, 7.9),
            (1640, 1.0149, -1.041, -16.2, 5.2), (1648, 1.0130, -1.057, -14.7, 5.5), (1656, 1.0121, -0.902, -13.6, 4.5),
            (1664, 1.0091, -0.652, -9.9, 2.7), (1672, 1.0064, -0.374, -6.0, 0.8), (1695, 1.003, -0.2, -3.0, 0.4),
            (1716, 1.0, 0.0, 0.0, 0.0)])


def _bg(ctx):
    img, ppa = ctx.cache("s12_bg", 1920, 1080, draw_bg, res=1.0)
    return img


FOOT = ["#ffffff", "#ebebeb", "#d6d6d6", "#b0b0b0", "#727272"]      # multiply greys at y 880 / 940 / 980 / 1020 / 1080
WASH = ((730, 165, 300, 80, 0), "#e4dac9", 0.45, 45)               # (ellipse), colour, opacity, blur
# the haze of light on the upper left of the centre tower (boxes at 920,270 / 920,330 / 1000,330 read 25..37 levels
# too dark)
WASH2 = ((950, 305, 115, 70, 0), "#ad9d81", 0.6, 40)               # colour picked at 980,330
# the far district at the upper left read 19..40 levels too light (boxes 0..240 x 120..300): a multiplied shade
SHADE_UL = ((110, 210, 150, 95, 0), "#d2d2d2", 60)                 # (ellipse), multiply grey, blur
BLOOM = (208.0, 14.0, 0.3, (1.0, 0.97, 0.85))


def _bloom(rgb, ctx, thr, sigma, strength, tint):
    """soft golden bloom on the lit whites: what is brighter than thr, blurred (at a quarter size, it is a soft
    glow anyway), tinted warm and added back"""
    a = rgb.astype(np.float32)
    H, W = a.shape[:2]
    k = max(1, int(round(4 * ctx.scale)))
    h, w = H // k, W // k
    hi = np.clip(a.min(axis=2) - thr, 0.0, None) / (255.0 - thr)
    hi *= np.clip((np.arange(H, dtype=np.float32) / ctx.scale - 110.0) / 120.0, 0.0, 1.0)[:, None]
    sm = hi[:h * k, :w * k].reshape(h, k, w, k).mean(axis=(1, 3))
    g = ndi.gaussian_filter(sm, sigma * ctx.scale / k)
    up = ndi.zoom(g, (H / float(h), W / float(w)), order=1)
    if up.shape[0] < H or up.shape[1] < W:
        up = np.pad(up, ((0, max(0, H - up.shape[0])), (0, max(0, W - up.shape[1]))), mode="edge")
    up = up[:H, :W, None] * (255.0 * strength)
    return np.clip(a + up * np.array(tint, np.float32), 0, 255).astype(np.uint8)


def post(rgb, f, ctx):
    return _bloom(rgb, ctx, *BLOOM)


def draw(c, f, ctx):
    draw_image(c, _bg(ctx), 0, 0, 1920, 1080)
    g = ramp(f, 1600, 1680, 0.0, 0.42)
    if g > 0:
        c.drawRect(skia.Rect.MakeXYWH(1240, 0, 680, 300), paint(shader=rad((1770, 0), 470, [(255, 255, 255, 255 * g), (255, 255, 255, 0)])))
    if WASH[2] > 0:
        fill(c, ellipse(*WASH[0]), WASH[1], a=WASH[2], blur=WASH[3])
        fill(c, ellipse(*WASH2[0]), WASH2[1], a=WASH2[2], blur=WASH2[3])
        with layer(c, blend="mul"):
            c.drawColor(skia.Color(255, 255, 255))
            fill(c, ellipse(*SHADE_UL[0]), SHADE_UL[1], blur=SHADE_UL[2])
    draw_ledge_dirt(c, f)
    draw_light(c, f, BODY.matrix(f), HEAD.matrix(f))
    draw_glow(c)
    if FOOT:
        with layer(c, blend="mul"):
            c.drawColor(skia.Color(255, 255, 255))
            fill(c, rect(-10, 880, 1460, 210), shader=lin((0, 880), (0, 1080), FOOT, [0.0, 0.3, 0.5, 0.7, 1.0]))
            fill(c, rect(1340, 870, 600, 230), shader=lin((1340, 0), (1440, 0), [col("#fff", 0.0), col("#fff", 1.0)]))
