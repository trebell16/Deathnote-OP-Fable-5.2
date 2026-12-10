"""coordinates: origin = apple centre (bbox centre), stem up. The silhouette, stem and stem hollow turn with the apple; the lighting (top-to-bottom reds, dark underside, rim, pale patch and glints) stays fixed on screen, Path, every frame 1383..1545 (bbox of the red pixels): see s11_title.py notes."""
from dn import *
import math
import numpy as np
import skia

# ---------------------------------------------------------------------------- shape (local coords, stem up)
APPLE = path("1,-95 -14,-99 -30,-101 -59,-100 -76,-96 -89,-82 -99,-55 -101,-22 -99,18 -89,61 -69,95 -43,116 "
             "-9,125 24,121 61,108 81,85 94,51 101,18 104,-15 101,-49 91,-82 74,-100 54,-109 34,-110 15,-106")
# darker hollow round the stem
HOLLOW = path("-30,-96 -18,-91 -4,-88 10,-88 24,-92 36,-99 24,-102 12,-99 1,-95 -12,-98")
STEM = "0,-91,5 -1,-100,4.5 -2,-110,4 -3,-120,3.2"

# ---------------------------------------------------------------------------- motion
# centre (bbox centre of the red area; after 1511 the bottom is hidden by the hand: top + 115)
POS = Track([(1383, (957, 118)), (1389, (956, 136.5)), (1399, (962, 160)), (1409, (965, 200)), (1419, (963, 241)),
             (1429, (969, 269)), (1439, (970, 298)), (1449, (955, 335)), (1459, (957, 375)), (1469, (959, 416)),
             (1479, (953, 465)), (1489, (956, 499)), (1493, (954, 536)), (1497, (953, 545)), (1501, (950, 562)),
             (1503, (946, 600)), (1505, (945, 650)), (1507, (945, 692)), (1510, (947, 741)), (1512, (950, 779)),
             (1515, (950, 799)), (1517, (950, 812)), (1520, (949, 804)), (1526, (948, 797))])
ANG = Track([(1384, -152.0), (1390, -146.0), (1400, -139.0), (1420, -105.0), (1430, -95.0), (1440, -79.0),
             (1450, -63.0), (1460, -45.0), (1470, -28.0), (1480, -13.0), (1490, -2.5), (1500, 24.0),
             (1512, 28.0), (1545, 27.0)])
ALPHA = Track([(1383, 0.0), (1384, 0.35), (1385, 1.0)])
SCALE = 1.0


def apple_xf(f):
    x, y = POS(f)
    return float(x), float(y), float(ANG(f))


# ---------------------------------------------------------------------------- lighting (screen-relative)
# body light comes from the upper left: samples at +-60 px round the centre (1440, 1460, 1490) run from
# #e0-ish upper left to #70-ish lower right, the bottom falls to #2a0003
BODY = (["#e8102e", "#cc0016", "#8a0007", "#5a0005", "#2a0003"], [0.0, 0.25, 0.7, 0.88, 1.0])
RIM = "#7a000b"
# glints / pale patch: (dx, dy, rx, ry, rot) from the centre, read at the key frames
GLINT1 = Track([(1384, (20, -100, 30, 4, 10)), (1390, (20, -100, 30, 4, 10)), (1410, (-5, -50, 18, 4, 0)),
                (1440, (-25, -46, 28, 5, 0)), (1460, (-15, -60, 15, 4, -10)), (1490, (-45, -64, 14, 5, -18)),
                (1545, (-45, -64, 14, 5, -18))])
GLINT2 = Track([(1384, (40, -55, 8, 4, 30)), (1390, (40, -55, 8, 4, 30)), (1440, (48, -20, 11, 4, 35)),
                (1490, (29, -64, 8, 4.5, 0)), (1545, (29, -64, 8, 4.5, 0))])
PATCH = Track([(1384, (-95, -60, 18, 12, -40, 0.0)), (1404, (-95, -60, 18, 12, -40, 0.0)),
               (1412, (-100, -52, 20, 13, -45, 0.9)), (1440, (-80, -68, 22, 13, -40, 0.9)),
               (1490, (-85, -80, 22, 15, -45, 0.9)), (1545, (-85, -80, 22, 15, -45, 0.9))])


def draw_apple(c, f, ctx, a=1.0):
    al = ALPHA(f) * a
    if al <= 0.003:
        return
    x, y, ang = apple_xf(f)
    sil = skia.Path(APPLE)
    m = skia.Matrix()
    m.setRotate(ang)
    m.postTranslate(x, y)
    sil.transform(m)
    with layer(c, a=al):
        fill(c, sil, "#5a0010", a=0.55, blur=16)                 # soft dark-red bloom round the apple
        fill(c, sil, shader=lin((x - 85, y - 85), (x + 75, y + 115), BODY[0], BODY[1]), blur=2.5)
        with clip(c, sil):
            stroke(c, sil, RIM, 16, a=0.35, blur=8)
            with xf(c, m=m):
                fill(c, HOLLOW, "#5a000c", a=0.9, blur=3)
            px, py, rx, ry, rot, pa = PATCH(f)
            if pa > 0.01:
                fill(c, ellipse(x + px, y + py, rx, ry, rot), "#e6aaa0", a=pa, blur=3)
            for G in (GLINT1, GLINT2):
                gx, gy, rx, ry, rot = G(f)
                fill(c, ellipse(x + gx, y + gy, rx, ry, rot), "#f2707a", a=0.85, blur=1.5)
        with xf(c, m=m):
            taper(c, STEM, color="#3c3a3c")


def apple_path(f):
    x, y, ang = apple_xf(f)
    sil = skia.Path(APPLE)
    m = skia.Matrix()
    m.setRotate(ang)
    m.postTranslate(x, y)
    sil.transform(m)
    return sil


# the part of the apple inside the cupped hand is in the hand's shadow (1540: #41 0009 at the left of the
# opening, #71 0003 in the middle, #a7 0017 at its right edge)
def draw_hand_shadow(c, f, k):
    if k <= 0.01:
        return
    with clip(c, apple_path(f)):
        fill(c, rect(700, 600, 500, 400), a=k,
             shader=rad((900, 845), 122, [col("#2c0004", 0.92), col("#2c0004", 0.8), col("#2c0004", 0.35), col("#2c0004", 0.0)],
                        [0.0, 0.5, 0.8, 1.0]))
