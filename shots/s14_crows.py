"""Shot 14 (frames 1941..2075): Light (brown hair, white shirt, red hood behind his head) among black crow silhouettes on a mottled grey-green wall. crows) from 2000, flock B from 2066."""
from dn import *
import skia

from .s14_crows_light2 import draw_light, draw_light_b, FACE
from .s14_crows_bga import wall as wall_a, CROWS_A, draw_crow
from .s14_crows_bgb import wall as wall_b, CROWS_B


CAM_A = Cam([(1941, 1.012, 0.0, 16.0, 18.0), (1962, 1.008, 0.0, 14.0, 16.0), (1968, 1.003, 0.0, 6.0, 6.0),
             (1976, 1.001, 0.0, 0.5, 1.5), (1984, 1.0, 0.0, 0.0, 0.0), (2024, 1.0, 0.0, -0.6, 0.0),
             (2032, 1.002, 0.0, -4.0, 0.0), (2052, 1.006, 0.0, -10.0, 0.0), (2075, 1.006, 0.0, -10.0, 0.0)])
CAM_B = Cam([(1941, 0.99, 0.0, 20.0, 5.0), (2023, 0.99, 0.0, 20.0, 5.0), (2040, 0.993, 0.0, 13.5, 3.5),
             (2048, 0.999, 0.0, 3.2, 1.0), (2054, 1.0, 0.0, 0.6, -1.0), (2066, 1.0, 0.0, 0.0, 0.0),
             (2075, 1.0, 0.0, 0.0, 0.0)])
CAM_L = Cam([(1941, 1.010, 0.0, -9.0, -7.0), (1962, 1.008, 0.0, -8.1, -5.9), (1968, 1.0049, 0.0, -5.3, -2.9),
             (1976, 1.0005, 0.0, -1.4, -0.3), (1984, 1.0, 0.0, 0.0, 0.0), (2075, 1.0, 0.0, 0.0, 0.0)])
MIX_B = Track([(2021, 0.0), (2022, 0.02), (2026, 0.10), (2030, 0.23), (2034, 0.335), (2038, 0.485), (2042, 0.62),
               (2046, 0.76), (2050, 0.875), (2054, 0.975), (2058, 1.0)])
BRIGHT = Track([(1941, 0.885), (1962, 0.885), (1966, 0.906), (1970, 0.934), (1974, 0.976), (1980, 1.0)])

# ---- per-crow motion
# how far a flock-A crow still is from its key pose (1 = the earlier arrangement under the dissolve, 0 = arrived)
ARRIVE_A = Track([(1941, 1.0), (1956, 0.62), (1962, 0.34), (1966, 0.16), (1972, 0.05), (1980, 0.0)])
# name: (offset x, y in px; scale; rotation in degrees) at ARRIVE_A = 1
ENTRY_A = {"c1": (10, 18, 0.95, -3), "c2": (26, 22, 0.90, 4), "c3": (40, 30, 0.88, 6), "c4": (46, 16, 0.88, -3),
           "c5": (-14, 30, 1.16, -2), "c6": (30, 6, 0.90, 3), "c8": (-18, -22, 1.08, -5), "c8w": (-10, -30, 1.10, -8),
           "c9": (24, 10, 0.94, 2), "c10": (36, -6, 0.92, -2)}
HOLD_A = {"c1": (1.0, 3.0), "c2": (2.4, 2.2), "c3": (2.2, 1.5), "c4": (2.5, 1.8), "c5": (4.5, 6.3), "c6": (1.4, -0.8),
          "c8": (2.1, 0.3), "c8w": (2.1, 0.3), "c9": (-1.7, 1.2), "c10": (-1.3, -0.9)}
# while flock A fades (2024..2060) each crow keeps flying on: (offset x, y; scale; rotation) reached at 2060
EXIT_A = {"c1": (-22, -8, 1.06, -2), "c2": (-26, 16, 1.08, 3), "c3": (-20, 10, 1.06, 3), "c4": (-18, 14, 1.05, -2),
          "c5": (-20, 16, 1.07, -2), "c6": (-14, -10, 1.06, 2), "c8": (-24, -8, 1.06, -3), "c8w": (-24, -10, 1.06, -4),
          "c9": (10, 10, 1.05, 1), "c10": (12, -10, 1.05, -1)}
# flock B: distance from its key pose (it also rides CAM_B), entry offsets, creep per 20 frames after it lands
ARRIVE_B = Track([(2023, 1.0), (2040, 0.66), (2048, 0.17), (2054, 0.03), (2060, 0.0)])
ENTRY_B = {"b1": (10, 16, 0.97, 2), "b2": (14, 10, 0.96, -2), "b3": (30, -6, 0.95, 3), "b4": (26, 14, 0.94, -2),
           "b5": (16, 2, 0.97, 2), "b5g": (16, 2, 0.97, 2)}
HOLD_B = {"b1": (-0.6, -0.8), "b2": (-0.8, 0.5), "b3": (-1.0, 0.6), "b4": (-1.5, 1.0), "b5": (0.6, -0.4),
          "b5g": (0.6, -0.4)}


def _crow_a(c, cr, f):
    n = cr["name"]
    e = float(ARRIVE_A(f))
    ex, ey, es, er = ENTRY_A[n]
    hx, hy = HOLD_A[n]
    k = (clamp(f, 1980, 2026) - 2000.0) / 40.0          # the creep is zero on the key frame 2000
    x = ramp(f, 2024, 2060, 0.0, 1.0, "io")
    xx, xy, xs, xr = EXIT_A[n]
    draw_crow(c, cr, tx=ex * e + hx * k + xx * x, ty=ey * e + hy * k + xy * x,
              s=(1.0 + (es - 1.0) * e) * (1.0 + (xs - 1.0) * x), rot=er * e + xr * x, soft=5.0 * e + 3.0 * x)


def _crow_b(c, cr, f):
    n = cr["name"]
    e = float(ARRIVE_B(f))
    ex, ey, es, er = ENTRY_B[n]
    hx, hy = HOLD_B[n]
    k = (clamp(f, 2054, 2076) - 2066.0) / 20.0          # zero on the key frame 2066
    draw_crow(c, cr, tx=ex * e + hx * k, ty=ey * e + hy * k, s=1.0 + (es - 1.0) * e, rot=er * e, soft=4.0 * e)


def _cached(c, ctx, key, fn, m, a=1.0):
    img, ppa = ctx.cache(key, 1920, 1080, fn, res=1.0)
    with xf(c, m=m):
        draw_image(c, img, 0, 0, 1920, 1080, a=a)


def _sweep(c, a_left, a_right):
    """fade what the open layer holds: opacity a_left on the left of the picture, a_right on the right (the change
    lies between x 800 and 1400)"""
    if a_left < 1.0 or a_right < 1.0:
        c.drawPaint(paint(shader=lin((800, 0), (1400, 0), ["#000000%02x" % int(round(255 * clamp(a_left, 0, 1))),
                                                           "#000000%02x" % int(round(255 * clamp(a_right, 0, 1)))]),
                          blend="dstin"))


def draw(c, f, ctx):
    f = judder(f, 1, 2030.0, 2060.0)
    c.drawPaint(paint("#1a1e16"))
    mb = float(MIX_B(f))
    mB = CAM_B.matrix(f)
    if mb < 1.0:
        _cached(c, ctx, "s14_wall_a", wall_a, CAM_A.matrix(f))
        for cr in CROWS_A:
            _crow_a(c, cr, f)
    if mb > 0.0:
        with layer(c, a=mb):
            _cached(c, ctx, "s14_wall_b", wall_b, mB)
            with xf(c, m=mB):
                for cr in CROWS_B:
                    _crow_b(c, cr, f)
    mL = CAM_L.matrix(f)
    _cached(c, ctx, "s14_light2", draw_light, mL)
    relit = ramp(f, 2012, 2058, 0.0, 1.0, "io")
    if relit > 0.0:
        _cached(c, ctx, "s14_light2_b", draw_light_b, mL, a=relit)
    shade = ramp(f, 2030, 2064, 0.0, 1.0, "io")
    if shade > 0.0:
        with xf(c, m=mL):
            fill(c, FACE, "#c5c7ca", a=shade, blend="mul", blur=1.0)
    k = float(BRIGHT(f))
    if k < 1.0:
        c.drawPaint(paint("#000", a=1.0 - k))
