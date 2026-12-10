"""Same picture and coordinates as s39_god_back.py (frame 4470's screen coordinates of the background plane) and the same typed outlines for the parts that were right (sickles, star bands and stars, arm outlines, the dark bands under the arms, claws); everything else was read again from 1.3x .. tone zones, then brush dabs generated inside typed zones along typed directions from typed palettes."""
import math

import numpy as np

from dn import *
import skia

from .s39_god_back import (MX, MY, BW, BH, leaf, spine, feather, draw_star_bands, SICKLE_L, SICKLE_R, RIM_L, RIM_R,
                           TEETH_L, TEETH_R, DARKBAND_L, DARKBAND_R, BLACK_L, BLACK_R, CLAWS, LOW_L, LOW_R,
                           EDGE_L, FLAME_L, FLAME_R, WING_L, STARBAND_L, STARBAND_R)
from . import s39_god_p3 as p3
from . import s39_god_p4 as p4
from . import s39_god_p5 as p5

GROUND = "#332b29"


# ====================================================================================== brush
def dab(x0, y0, x1, y1, w, bend=0.0):
    """a lens-shaped brush dab from (x0, y0) to (x1, y1), w wide in the middle; bend pushes its belly sideways"""
    mx, my = (x0 + x1) * 0.5, (y0 + y1) * 0.5
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy) or 1.0
    nx, ny = -dy / L, dx / L
    b = bend * L
    p = skia.Path()
    p.moveTo(x0, y0)
    p.quadTo(mx + nx * (w + b), my + ny * (w + b), x1, y1)
    p.quadTo(mx - nx * (w - b), my - ny * (w - b), x0, y0)
    p.close()
    return p


def brush(c, zone, pal, n, L, w, seed, ang=0.0, root=None, jit=14.0, a=0.5, blur=2.5, bend=0.12, blend=None):
    """n dabs scattered over a typed zone (a dab is kept when its middle lies inside, so the strokes overlap the
    zone's edge like paint). Direction: `ang` degrees (0 = right, 90 = up), or away from the point `root`;
    jit = random spread of the direction in degrees; colours are picked from the typed palette `pal`"""
    zone = path(zone)
    b = zone.getBounds()
    rs = rng_for("s39p", seed)
    k = tries = 0
    while k < n and tries < n * 14:
        tries += 1
        x = b.left() + rs.rand() * b.width()
        y = b.top() + rs.rand() * b.height()
        if not zone.contains(x, y):
            continue
        if root is not None:
            d = math.atan2(y - root[1], x - root[0])
        else:
            d = -math.radians(ang)
        d += math.radians((rs.rand() - 0.5) * 2.0 * jit)
        ll = L * (0.55 + 0.9 * rs.rand()) * 0.5
        ww = w * (0.55 + 0.9 * rs.rand())
        ux, uy = math.cos(d) * ll, math.sin(d) * ll
        fill(c, dab(x - ux, y - uy, x + ux, y + uy, ww, (rs.rand() - 0.5) * 2.0 * bend),
             pal[int(rs.rand() * len(pal)) % len(pal)], a=a * (0.55 + 0.45 * rs.rand()), blur=blur, blend=blend)
        k += 1


def zones(c, items):
    """soft tone zones: (outline, colour, opacity, blur)"""
    for spec, colr, a, bl in items:
        fill(c, path(spec), colr, a=a, blur=bl)


def strokes(c, items):
    """typed brush strokes: (centre line with widths, colour, opacity, blur)"""
    for spec, colr, a, bl in items:
        taper(c, spec, color=colr, a=a, blur=bl)


# ====================================================================================== sky and the fiery mane
# the V of sky between the two pale wing edges (its sides are the centre lines of those bands)
SKY = path("455,-80 1500,-80 1448,-40 1395,54 1350,110 1300,170 1250,230 1200,280 1165,312 1130,335 "
           "820,335 805,312 760,270 700,215 640,160 580,108 520,54 462,-40")
SKY_ZONES = [
    ("470,-60 790,-60 760,100 680,130 600,90 540,40", "#f8f0a0", 0.95, 26),  # lemon yellow, top left
    ("1180,-60 1400,-60 1340,40 1240,50", "#f6eaa6", 0.9, 26),              # yellow, top right
    ("1150,60 1330,60 1300,200 1200,290 1140,240", "#f3e4d6", 0.9, 30),     # white-peach on the right
    ("640,120 730,150 790,250 760,300 690,230", "#cbbdb9", 0.8, 20),        # grey-pink beside the left band
    ("1180,250 1260,200 1240,290 1190,320", "#d9c4c0", 0.7, 18),
]
# the fiery cloud round the head: (zone, palette, dabs, dab length, width)
MANE = [
    ("712,60 740,10 800,-20 880,-10 900,40 880,100 890,160 880,230 850,255 800,240 760,200 730,140",
     ["#e88a3c", "#f0a850", "#d85a28", "#f6d890", "#c84a20", "#e8b070", "#f8e8b0"], 170, 30, 13, "ml"),
    ("850,60 890,50 900,110 895,170 870,190 845,150 840,100",
     ["#8a3a28", "#a84a2c", "#5a2e24", "#c05a30", "#3e2620"], 70, 26, 11, "mi"),
    ("880,-20 960,-30 1040,-20 1090,20 1086,70 1030,60 960,50 900,60 870,30",
     ["#4a3428", "#6a4a34", "#2e221c", "#8a5a38", "#b87a48"], 90, 28, 12, "mt"),
    ("1021,60 1070,40 1100,100 1100,180 1085,240 1050,255 1025,200 1018,120",
     ["#3e2e26", "#5a3a30", "#b03028", "#2a201c", "#7a4030", "#d04030"], 100, 26, 11, "mr"),
    ("1090,20 1140,10 1170,60 1178,140 1165,215 1130,255 1100,240 1108,160 1104,80",
     ["#e88a3c", "#f0a850", "#d87a40", "#f6d890", "#c86a30"], 100, 28, 12, "mo"),
]
MANE_BASE = [
    ("720,40 800,-10 890,0 900,120 880,235 800,240 740,170", "#e09a5a", 0.85, 16),
    ("845,55 895,50 900,170 868,190 842,120", "#7a4a38", 0.85, 12),
    ("870,-30 1095,-20 1095,76 960,60 872,64", "#4e3a2e", 0.9, 14),
    ("1020,60 1100,60 1100,240 1050,255 1020,160", "#4a342c", 0.9, 12),
    ("1095,20 1170,40 1175,200 1130,255 1105,200", "#d99666", 0.85, 14),
    ("800,150 850,140 862,180 830,195 805,180", "#d85838", 0.6, 9),         # red-orange patch
    ("845,205 890,205 885,238 850,240", "#eaa860", 0.6, 9),
    ("1052,150 1082,150 1084,208 1056,210", "#b03028", 0.6, 7),             # red streaks right of the head
]


def draw_sky(c):
    fill(c, SKY, shader=lin((0, -40), (0, 335), ["#f6ecc0", "#f2e6d4", "#ecd6c6"], [0, 0.45, 1.0]), blur=10)
    with clip(c, rect(430, -80, 1100, 430)):
        zones(c, SKY_ZONES)
    zones(c, MANE_BASE)
    for spec, pal, n, L, w, seed in MANE:
        # pass 3: the dabs are only an underpainting now; the flame curls are typed in s39_god_p3.mane
        brush(c, spec, pal, n * 9 // 40, L * 2.2, w * 1.5, seed, jit=180.0, a=0.4, blur=5.0, bend=0.6)
    p3.mane(c)


# ====================================================================================== dark wings, pale edges
WING_R = path("1500,-80 2060,-80 2060,300 1900,335 1810,300 1746,208 1676,251 1638,305 1557,332 1476,359 "
              "1368,348 1260,326 1195,305 1165,312 1200,280 1250,230 1300,170 1350,110 1395,54 1448,-40")
ROOT_L, ROOT_R = (805, 330), (1165, 318)
WING_ZONES = [
    ("120,40 260,20 400,60 470,130 420,180 300,150 180,120", "#6a6054", 0.45, 22),     # lighter smoke, upper left
    ("300,180 450,170 560,200 660,260 600,290 480,260 360,230", "#2a2622", 0.7, 18),   # dark feathers over the arm
    ("-120,-60 200,-60 160,10 40,60 -120,90", "#2a2420", 0.7, 20),
    ("60,120 160,90 230,130 200,190 110,200", "#8a4a44", 0.6, 16),                     # red by the claw hand
    ("430,20 520,100 600,160 640,230 600,250 520,170 420,80", "#28261f", 0.8, 14),     # dark just under the edge
    ("1400,130 1500,110 1600,160 1620,240 1540,290 1440,270 1380,200", "#8c766f", 0.5, 22),    # grey-rose patch
    ("1560,-40 1960,-40 1960,120 1800,150 1650,110", "#342c28", 0.8, 20),
    ("1800,100 1900,90 1930,200 1880,290 1820,250", "#5a2a26", 0.7, 16),
    ("1380,290 1500,300 1600,270 1640,300 1560,335 1470,360 1380,345", "#5e4442", 0.7, 12),
    ("1330,150 1400,90 1450,60 1470,120 1400,190 1350,230", "#5a4e4c", 0.7, 14),       # dark just under the edge
]
WING_PAL_D = ["#33292a", "#3c302c", "#463a32", "#2a2320", "#4c3a34"]      # pass 4: warmer, lighter
WING_PAL_L = ["#6a5f52", "#5c5248", "#756a5c", "#6a403a", "#857868"]
WINGR_PAL_D = ["#46393a", "#3c2e2e", "#4c3c38", "#2e2624", "#54343a"]
WINGR_PAL_L = ["#8c766f", "#6e5e5a", "#634645", "#9a8880", "#7a5a56"]
# pale leading edges: (centre line with widths, colour, opacity, blur), drawn over the wings
BANDS = [
    # read on 2.6x tiles of 4470 (both edges of each band every 30..40 px): the left one is 43 px across at the
    # top, bends steeper below y 150 and widens to 80; the right one is 75..93 across; white on the sky side,
    # violet-grey low down, an orange rim on the right band's sky edge
    ("450,-52,40 489,6,42 537,77,44 590,110,46 640,142,52 660,170,60 678,200,68 698,230,74 719,262,80 752,300,84 "
     "790,335,60", "#bcb2c2", 0.96, 5),
    ("458,-58,16 497,0,20 545,70,22 598,102,24 650,134,26 672,162,28 692,192,30 714,222,30 737,254,28 770,292,24",
     "#ebe4ec", 0.92, 5),
    ("640,160,6 654,190,22 670,222,30 690,256,34 716,292,34 748,326,20", "#a39cb2", 0.7, 7),
    ("505,10,3 552,74,7 604,106,8 654,136,8 690,178,8 716,222,6", "#fbf8fb", 0.8, 3),
    ("1440,-40,70 1381,38,74 1329,77,78 1299,115,84 1281,154,90 1265,192,92 1252,231,92 1236,269,90 1218,300,80 "
     "1196,330,50", "#bfb6c6", 0.96, 5),
    ("1428,-46,30 1370,30,36 1320,70,40 1290,108,44 1272,148,46 1256,186,44 1242,224,38 1226,262,30", "#ece5ed",
     0.92, 5),
    ("1262,200,8 1250,235,30 1236,270,40 1220,300,40 1200,326,24", "#928cb0", 0.7, 8),
    ("1470,-20,10 1412,50,18 1362,92,20 1334,132,20 1318,172,18 1304,212,16 1292,252,14", "#857d90", 0.55, 7),
    ("1386,0,2 1340,31,5 1286,65,6 1252,96,6 1236,131,5 1228,162,5 1217,192,4 1202,231,2", "#e0b070", 0.8, 2.5),
]
WING_MARKS = [   # red strokes by the hands, the white claws at the far left, the red spike and glow at the right
    ("162,60,2 185,90,10 205,120,12 227,140,4", "#a8403a", 0.85, 4),
    ("103,32,3 108,108,10 124,184,14 178,205,16 270,232,16 378,270,14 486,308,10 540,324,4", "#c8453a", 0.8, 5),
    ("116,22,1 122,80,10 130,140,3", "#e4dbe2", 0.95, 2.0),
    ("108,184,2 115,250,12 135,310,14 160,360,12 180,400,3", "#e4dbe2", 0.95, 2.2),
    ("1746,27,3 1742,100,12 1736,160,14 1730,205,8", "#8a3a3a", 0.85, 3.5),
    ("1800,124,3 1830,170,12 1850,215,14 1855,260,6", "#a02a32", 0.8, 6),
]


def draw_wings(c):
    fill(c, WING_L, shader=lin((760, 300), (100, 0), ["#2e2623", "#3a2e2b", "#463a34"]), blur=8)
    fill(c, WING_R, shader=lin((1200, 300), (1850, 0), ["#3a2e2e", "#42322f", "#2e2622"]), blur=8)
    zones(c, WING_ZONES)
    brush(c, WING_L, WING_PAL_D, 120, 180, 28, "wld", root=ROOT_L, jit=8, a=0.55, blur=3.2, bend=0.06)
    brush(c, WING_L, WING_PAL_L, 50, 160, 26, "wll", root=ROOT_L, jit=9, a=0.2, blur=5.0, bend=0.06)
    brush(c, WING_L, WING_PAL_D + WING_PAL_L, 90, 90, 9, "wlf", root=ROOT_L, jit=16, a=0.3, blur=1.8, bend=0.14)
    brush(c, WING_L, ["#2a2220", "#34292a", "#665850", "#44362f"], 70, 70, 40, "wlp", jit=180, a=0.3, blur=7)
    brush(c, WING_R, WINGR_PAL_D, 120, 180, 28, "wrd", root=ROOT_R, jit=8, a=0.55, blur=3.2, bend=0.06)
    brush(c, WING_R, WINGR_PAL_L, 50, 160, 26, "wrl", root=ROOT_R, jit=9, a=0.2, blur=5.0, bend=0.06)
    brush(c, WING_R, WINGR_PAL_D + WINGR_PAL_L, 90, 90, 9, "wrf", root=ROOT_R, jit=16, a=0.3, blur=1.8, bend=0.14)
    brush(c, WING_R, ["#2a2220", "#34292a", "#766460", "#463a36"], 70, 70, 40, "wrp", jit=180, a=0.3, blur=7)
    # (pass 3: the pale edges are drawn by s39_god_p3.wings as bone shapes; BANDS is no longer stroked)
    # wing smoke drifting over the lower side of each pale edge
    brush(c, "420,0 500,90 600,160 650,250 700,320 660,330 600,240 480,120 400,30", WING_PAL_D, 40, 70, 10, "wls",
          ang=135, jit=10, a=0.4, blur=4.0)
    brush(c, "1490,0 1420,70 1350,140 1310,230 1280,320 1310,326 1350,240 1400,150 1470,80 1530,20", WINGR_PAL_D,
          40, 70, 10, "wrs", ang=50, jit=10, a=0.4, blur=4.0)
    strokes(c, WING_MARKS)


# ====================================================================================== the creature's arms
ARM_L_STROKES = [
    ("430,268,10 540,304,26 660,322,30 790,328,20", "#5a4840", 0.6, 9),           # the wing's shadow on its top
    ("470,330,8 560,350,36 660,372,44 760,392,24", "#f0dcb4", 0.85, 12),          # cream highlight along it
    ("440,372,6 540,415,16 660,440,18 770,455,10", "#d8a098", 0.7, 7),            # pink underside
    ("200,214,2 290,244,8 390,280,9 480,312,5", "#e58a5c", 0.8, 4),               # orange along the forearm
    ("250,150,4 300,200,26 350,250,30 390,290,10", "#3a342c", 0.5, 9),            # wing feathers across the forearm
    ("340,170,4 400,220,26 450,262,26 480,290,8", "#3a342c", 0.5, 9),
    ("150,130,4 200,170,18 240,205,18 262,225,6", "#3a302a", 0.5, 8),
    ("760,300,6 800,330,40 820,372,44 815,420,20", "#d87868", 0.8, 14),           # shoulder behind Light
    ("540,250,10 640,285,50 730,318,60 800,345,30", "#38322c", 0.72, 13),         # wing smoke over the arm
    ("150,190,10 230,222,44 320,262,52 400,300,30", "#4a2824", 0.6, 12),          # forearm: dark red-brown
]
ARM_R_STROKES = [
    ("1160,296,8 1260,322,18 1368,344,20 1476,352,16 1557,330,8", "#7a4034", 0.75, 6),   # dark red-brown top edge
    ("1180,350,10 1215,385,60 1240,425,40", "#b98468", 0.6, 14),                          # shoulder
    ("1280,412,8 1340,418,30 1400,420,36 1460,416,26 1500,410,8", "#f4e6c0", 0.9, 10),    # cream highlight
    ("1230,440,6 1320,456,14 1420,462,14 1520,452,8", "#c88878", 0.7, 6),
    ("1560,350,8 1620,330,30 1670,290,30 1700,250,12", "#7a4a3e", 0.8, 10),               # forearm, red-brown
    ("1580,400,6 1630,380,16 1680,340,14 1700,310,5", "#c06058", 0.6, 6),
]
FORE_R = "1557,332 1638,305 1676,251 1700,300 1692,380 1650,440 1600,500 1563,525 1540,440"
HAND_R = "1700,223 1746,208 1810,180 1830,230 1806,290 1740,300 1700,280"
ARM_PAL_L = ["#e05a38", "#f0b060", "#e88a50", "#f6dcb0", "#c04a38", "#f8ecc8", "#d87850"]
ARM_PAL_R = ["#e08040", "#f6e0b0", "#e8a060", "#d86a50", "#f0c080", "#c85a40"]
# the creature's orange body behind Light's left side (viewer's right), paling downwards
TORSO = path("1080,300 1160,290 1210,340 1215,430 1190,520 1160,600 1150,660 1040,660 1030,560 1060,430")


def draw_arms(c):
    fill(c, TORSO, shader=lin((0, 300), (0, 660), ["#c88058", "#d87858", "#e0a088", "#ecc8b8"], [0, 0.35, 0.7, 1.0]),
         blur=9)
    fill(c, FLAME_L, shader=lin((200, 220), (800, 400), ["#6a2e2a", "#c0503c", "#e89860", "#f2d8a8", "#e8a880"],
                                [0, 0.3, 0.55, 0.75, 1.0]), blur=7)
    fill(c, FLAME_R, shader=lin((1170, 330), (1690, 330), ["#c88050", "#e89058", "#eab080", "#a04a44", "#6a4040"],
                                         [0, 0.25, 0.5, 0.8, 1.0]), blur=12)
    strokes(c, ARM_L_STROKES)
    strokes(c, [("1090,300,6 1130,318,26 1180,330,30 1230,336,14", "#b83a30", 0.6, 9),
                ("1100,350,4 1120,400,18 1130,450,18 1128,500,8", "#c05a40", 0.5, 9)])
    strokes(c, ARM_R_STROKES)
    zones(c, [("300,240 380,262 430,300 380,318 310,290", "#8a3028", 0.55, 10),
              ("560,330 640,345 700,372 640,392 570,372", "#fbf0c8", 0.7, 10),
              ("450,300 520,312 540,350 480,352", "#d04a30", 0.5, 9),
              ("1290,395 1380,400 1470,402 1400,430 1300,425", "#fbf0c8", 0.6, 10),
              ("1230,330 1320,345 1400,352 1330,372 1240,360", "#c84a34", 0.5, 9),
              ("1500,360 1560,345 1600,380 1560,420 1510,410", "#9a3a38", 0.55, 10)])
    brush(c, FLAME_L, ARM_PAL_L, 40, 120, 34, "al", ang=163, jit=14, a=0.28, blur=6.0)
    brush(c, FLAME_R, ARM_PAL_R, 36, 120, 34, "ar", ang=-6, jit=14, a=0.28, blur=6.0)
    brush(c, FLAME_L, ARM_PAL_L, 46, 74, 30, "alf", ang=163, jit=40, a=0.38, blur=6.0)
    brush(c, FLAME_R, ARM_PAL_R, 40, 74, 30, "arf", ang=-6, jit=40, a=0.38, blur=6.0)
    brush(c, FLAME_L, ["#3a2a26", "#5a2e2a", "#2a2220"], 12, 90, 44, "ald", ang=140, jit=30, a=0.3, blur=9.0)
    brush(c, FLAME_R, ["#3a2a26", "#6a3430", "#2a2220"], 10, 90, 44, "ard", ang=20, jit=30, a=0.28, blur=9.0)
    fill(c, path(FORE_R), "#a04448", a=0.6, blur=12)
    brush(c, FORE_R, ["#824e40", "#705246", "#a0483c", "#4a2e28", "#c05a50"], 26, 90, 16, "fr", ang=40, jit=12,
          a=0.4, blur=4.5)
    fill(c, path(HAND_R), "#3e2b24", a=0.9, blur=8)
    brush(c, HAND_R, ["#4a2e28", "#7a2e30", "#2e221e", "#a03038"], 30, 44, 9, "hr", ang=70, jit=25, a=0.6, blur=3.0)


# ====================================================================================== sickles
def tongue(c, x0, y0, x1, y1, w, cb, ct):
    """a flame tongue: a soft yellow glow, the tongue rooted far back where it melts into the light, a pale core"""
    bx, by = x0 - (x1 - x0) * 0.45, y0 - (y1 - y0) * 0.45
    fill(c, path(leaf(bx, by, x1, y1, w * 1.5, 0.04)), "#f8e2b0", a=0.28, blur=9)
    fill(c, path(leaf(bx, by, x1, y1, w * 0.95, 0.05)), shader=lin((bx, by), (x1, y1), [cb, cb, ct], [0, 0.7, 1.0]),
         a=0.95, blur=2.6)
    taper(c, spine(bx, by, x1, y1, 0.05, 0.6, w * 0.3), color="#fdf6ee", a=0.7, blur=3.5)


def draw_sickles(c):
    for sick, rim, core in ((SICKLE_L, RIM_L, (440, 720, 90, 110, -30)), (SICKLE_R, RIM_R, (1670, 630, 70, 85, 20))):
        fill(c, sick, "#f4dcd8", blur=4)
        with clip(c, sick):
            for s, colr, bl, a in rim:
                taper(c, s, color=colr, a=a, blur=bl + 3)
            fill(c, ellipse(*core), "#fbeeee", blur=34)
    brush(c, SICKLE_L, ["#ee9693", "#ea8482", "#ecc8c6", "#f6e2de", "#e76d6f", "#f4b8b0"], 150, 80, 14, "sl",
          ang=-62, jit=12, a=0.3, blur=5.0)
    brush(c, SICKLE_R, ["#e69e98", "#e3a999", "#c95d61", "#f6e2de", "#e9d6d6", "#de7078"], 130, 80, 14, "sr",
          ang=62, jit=12, a=0.3, blur=5.0)
    zones(c, [("1600,800 1650,790 1668,840 1640,880 1612,850", "#9d2632", 0.8, 9),        # dark red lower tip
              ("430,880 500,900 520,985 470,960 440,920", "#d8505a", 0.7, 10)])
    # glows and the crossing rays in the left sickle
    fill(c, ellipse(450, 560, 150, 90, 25), "#f8dc80", a=0.8, blur=30)
    fill(c, ellipse(1460, 650, 120, 90, -30), "#f8dc80", a=0.75, blur=30)
    fill(c, circle(430, 640, 35), "#f8e070", a=0.9, blur=16)
    fill(c, circle(550, 758, 35), "#f6dc60", a=0.9, blur=14)
    taper(c, "346,548,2 400,620,10 470,720,12 540,820,4", color="#ffffff", a=0.5, blur=6)
    taper(c, "540,600,2 480,680,10 420,760,10 352,790,3", color="#ffffff", a=0.45, blur=6)
    fill(c, circle(1476, 750, 40), "#f8e070", a=0.8, blur=18)
    taper(c, "1668,445,20 1640,500,40 1610,560,44 1580,610,40 1560,645,20", color="#f6e0a0", a=0.85, blur=10)


def draw_dark_bands(c):
    fill(c, DARKBAND_L, shader=lin((300, 320), (800, 520), ["#3f3832", "#2f2a27", "#231d1c"]), blur=4.0)
    fill(c, DARKBAND_R, "#221b19", blur=3.4)
    brush(c, DARKBAND_L, ["#1c1614", "#2a2422", "#3a302c", "#4a3a36", "#120e0d"], 90, 76, 12, "dl", ang=200, jit=9,
          a=0.6, blur=2.6)
    brush(c, DARKBAND_R, ["#1c1614", "#2a2422", "#3a302c", "#4d2f28", "#120e0d"], 70, 70, 11, "dr", ang=-22, jit=9,
          a=0.6, blur=2.6)
    brush(c, DARKBAND_L, ["#6a5a56", "#7a5a50"], 14, 60, 5, "dlh", ang=200, jit=8, a=0.4, blur=2.4)
    strokes(c, [("1300,485,1 1318,490,5 1332,496,1", "#8a7a6a", 0.7, 1.6),
                ("1370,484,1 1382,488,4 1392,492,1", "#8a7a6a", 0.7, 1.6),
                ("1432,484,1 1450,494,6 1466,506,1", "#8a7a6a", 0.7, 1.8),
                ("540,452,1 580,462,5 620,466,1", "#6a5a56", 0.6, 2.0)])
    for i, (x0, y0, x1, y1, w) in enumerate(BLACK_L + BLACK_R):
        feather(c, x0, y0, x1, y1, w, "#1c1614", "#171311", bend=0.06 * (1 if i % 2 else -1), blur=2.0)
        taper(c, spine(x0, y0, x1, y1, 0.0, 0.7, 3.0), color="#4a4442", a=0.5, blur=1.6)


def draw_tongues(c):
    for teeth in (TEETH_R[:3],):        # pass 3: only the three top-right tongues; the fans are typed in s39_god_p3
        allt = []
        for i, t in enumerate(teeth):
            allt.append(t)
            if i + 1 < len(teeth) and i not in (2, 6):          # not across the gap between the two groups
                u = teeth[i + 1]
                if math.hypot(u[0] - t[0], u[1] - t[1]) < 140:
                    mid = [(t[j] + u[j]) * 0.5 for j in range(4)]
                    allt.append((mid[0], mid[1], t[0] + (mid[2] - t[0]) * 0.86 + (u[0] - t[0]) * 0.07,
                                 mid[3] - (mid[3] - mid[1]) * 0.12, (t[4] + u[4]) * 0.42, "#fbf2e6", "#f6dca0"))
        for (x0, y0, x1, y1, w, cb, ct) in allt:
            tongue(c, x0, y0, x1, y1, w, cb, ct)


# ====================================================================================== lower masses and cloth
CLOTH_A = "594,625 640,600 700,590 780,600 830,640 850,720 850,820 848,966 848,1230 560,1230 500,1100 500,880 " \
          "546,866 589,758 600,690"
CLOTH_B = "1000,640 1030,640 1080,700 1150,760 1250,790 1330,760 1355,830 1300,1000 1290,1230 990,1230 1000,900"
MASS_R = "1152,640 1200,625 1290,660 1345,740 1355,830 1340,960 1290,1000 1200,980 1160,900 1150,780"
FLESH = "1030,640 1080,632 1140,640 1165,700 1160,800 1150,880 1130,910 1105,880 1090,820 1060,800 1035,770 1028,700"
DOME_R = "1390,800 1480,790 1560,800 1620,840 1640,920 1600,1000 1500,1010 1420,960 1390,880"
UNDER_L = "572,470 700,455 807,480 830,560 800,626 680,640 600,600 560,540"
UNDER_R = "1129,487 1220,470 1303,500 1310,600 1290,660 1200,640 1150,620"
CLOTH_ZONES = [
    ("500,835 600,830 680,850 690,920 640,966 540,970 500,950", "#a82434", 0.75, 11),      # bright crimson, low left
    ("601,966 848,966 848,1230 620,1230", "#7e1c2a", 0.75, 11),
    ("480,990 600,987 620,1040 600,1230 480,1230", "#1a1418", 0.9, 8),
    ("717,705 780,700 806,740 790,780 730,776", "#c05868", 0.7, 12),                      # rose patch
    ("640,860 700,850 760,890 770,960 700,990 650,940", "#2e1016", 0.7, 10),
    ("700,1000 790,990 830,1060 800,1140 720,1120", "#2a0e14", 0.7, 12),
    ("1010,960 1080,975 1090,1060 1030,1090 1000,1020", "#3a1018", 0.65, 12),
    ("1100,960 1230,970 1260,1040 1240,1230 1090,1230", "#8a1c2c", 0.8, 10),
    ("1007,777 1090,790 1130,860 1110,922 1030,910 1005,850", "#c82838", 0.85, 9),        # crimson by his left leg
]
CLOTH_STROKES = [
    ("610,640,8 640,700,30 660,760,30 670,820,14", "#b02838", 0.8, 9),
    ("700,640,6 720,720,22 730,820,26 720,900,20 700,960,8", "#4a1620", 0.7, 8),
    ("780,800,6 800,860,22 810,930,22 800,990,8", "#3a1218", 0.7, 8),
    ("560,900,4 600,980,18 660,1060,22 740,1140,12", "#3a0d16", 0.7, 7),
    ("620,790,1 655,850,6 700,930,7 722,1000,3", "#e86a7a", 0.6, 3.5),
    ("1196,810,4 1240,830,14 1290,850,10 1320,880,4", "#a85060", 0.7, 6),                  # rose light on the mass
    ("1180,700,4 1230,720,18 1290,760,18 1320,800,6", "#3a1418", 0.7, 8),
    ("1123,990,1 1150,1010,4 1180,1040,4 1200,1067,1", "#e8a0a8", 0.7, 2.5),               # pale swirl lines
    ("1140,1030,1 1165,1045,3 1190,1070,3 1205,1100,1", "#e8a0a8", 0.6, 2.5),
    ("1040,930,1 1080,950,5 1120,985,5 1140,1020,1", "#e06070", 0.6, 3.5),
]
FLESH_STROKES = [
    ("1088,650,6 1092,700,14 1090,760,12 1082,800,5", "#b87060", 0.7, 6),                  # salmon middle
    ("1125,690,6 1128,760,16 1126,840,12 1122,900,4", "#f6e6e0", 0.8, 5),                  # pale streak
    ("1040,690,4 1046,740,12 1056,790,8", "#e8c8b0", 0.7, 5),
]
CLOTH_PAL = ["#a82434", "#7a1e30", "#3a1218", "#8a2a3c", "#541622", "#2a0e14", "#b83a4c"]


def draw_low(c):
    # (pass 5: the pale edge shape, the grey discs and the black dot are gone; the forms of the lower corners and
    # of the left edge are typed in s39_god_p5.low, drawn at the end of draw_back2)
    fill(c, LOW_L, shader=lin((250, 930), (350, 1200), ["#2a2226", "#3a3238"]), blur=5)
    fill(c, LOW_R, shader=lin((1400, 800), (1550, 1150), ["#3a3232", "#241e20"]), blur=5)
    fill(c, path(UNDER_L), "#231a1c", blur=9)
    fill(c, path(UNDER_R), "#2a1a1c", blur=9)
    brush(c, LOW_L, ["#67545a", "#4a3e46", "#2a2226", "#8a7a90"], 40, 70, 12, "ll", ang=-40, jit=14, a=0.4, blur=4)
    brush(c, LOW_R, ["#352929", "#4a3c3e", "#241e20", "#6a5a60"], 60, 80, 13, "lr", ang=35, jit=14, a=0.4, blur=4)


def draw_cloth(c):
    fill(c, path(CLOTH_A), shader=lin((600, 620), (760, 1080), ["#8a2436", "#5e1826", "#3a121a", "#6a1826"],
                                      [0, 0.35, 0.7, 1.0]), blur=7)
    fill(c, path(CLOTH_B), shader=lin((1010, 780), (1300, 1080), ["#9a2034", "#701c2c", "#40141c"]), blur=7)
    fill(c, path(MASS_R), shader=lin((1160, 640), (1340, 980), ["#5a2228", "#4a1c22", "#3e181c"]), blur=8)
    zones(c, CLOTH_ZONES)
    fill(c, path(FLESH), shader=lin((1030, 0), (1165, 0), ["#e8b890", "#ecd0c0", "#f0d8cc", "#d28d86"]), blur=6)
    strokes(c, FLESH_STROKES)
    strokes(c, CLOTH_STROKES)
    fill(c, path("560,860 848,840 848,1230 560,1230"), "#2a0c12", a=0.4, blur=30)
    fill(c, path("990,900 1300,880 1290,1230 990,1230"), "#2a0c12", a=0.35, blur=30)
    brush(c, CLOTH_A, CLOTH_PAL, 110, 64, 12, "ca", ang=-68, jit=40, a=0.34, blur=4.0, bend=0.3)
    brush(c, CLOTH_B, CLOTH_PAL, 70, 60, 12, "cb", ang=-50, jit=40, a=0.34, blur=4.0, bend=0.3)
    brush(c, MASS_R, ["#4a1c22", "#6a2a32", "#2e1216", "#9f4a57"], 50, 64, 12, "cm", ang=-60, jit=30, a=0.36, blur=4.0,
          bend=0.3)


TONE6 = [
    ("1725,105 1800,95 1890,115 1915,200 1900,290 1850,305 1795,290 1752,262 1728,200", "#3c2721", 0.85, 22),
    (ellipse(1757, 252, 34, 28), "#8a3137", 0.8, 14),
    (ellipse(1232, 462, 58, 50), "#b37c6b", 0.8, 18),
    (ellipse(1485, 452, 62, 20), "#c3826f", 0.8, 12),
    (ellipse(282, 660, 42, 52), "#e7cdc9", 0.7, 16),
    (ellipse(1200, 870, 90, 70), "#432a2b", 0.6, 30),
]
# ... and three multiplied shades where whole edges read too light: the foot of the painting left of his legs (rows
# 990..1050: +17 .. +39), the left edge between y 480 and 780 (+27 .. +44), the right edge below y 430 (+15 .. +39)
SHADE6 = [
    (rect(-MX, 950, 900 + MX, 300), lin((0, 950), (0, 1090), ["#ffffff", "#aaaaaa"]), 0),
    (ellipse(20, 640, 70, 190), "#b4b4b4", 30),
    (ellipse(1915, 760, 70, 340), "#a0a0a0", 30),
]


def tone6(c):
    for shape, colr, a, blur in TONE6:
        fill(c, shape, colr, a=a, blur=blur)
    with layer(c, blend="mul"):
        c.drawPaint(paint("#ffffff"))
        for shape, tone, blur in SHADE6:
            if isinstance(tone, str):
                fill(c, shape, tone, blur=blur)
            else:
                fill(c, shape, shader=tone)


def draw_back2(c):
    """the whole painting, in frame-4470 background coordinates (the caller has translated by the margin)"""
    c.drawPaint(paint(GROUND))
    draw_sky(c)
    draw_wings(c)
    p3.wings(c, bones=False)    # pass 3: feathered interiors
    p4.wings(c)                 # pass 4: brown-maroon tone, mauve / plum streaks, the mottled grey field
    p5.wings(c)                 # pass 5: olive-brown tone, typed feather groups, fine streaks between them
    p3.draw_bones(c)                # pass 3: bone-like pale edges
    p4.bones(c)                 # pass 4: their lilac-grey lower halves
    strokes(c, WING_MARKS)
    draw_low(c)
    draw_star_bands(c)
    fill(c, STARBAND_L, "#2a1412", a=0.32, blur=8, blend="mul")
    fill(c, STARBAND_R, "#2a1412", a=0.25, blur=8, blend="mul")
    draw_arms(c)
    p3.arms(c)                  # pass 3: red upper arm, shading and highlights
    p4.arms(c)                  # pass 4: drawn muscle and joint shadow shapes
    p5.tone(c)                  # pass 5: tone on the close frames (bone width, arm / body reds, wing edge)
    p4.mane(c)                  # pass 4: the deep fiery mass round his head (over wings and shoulders)
    p5.mane(c)                  # pass 5: typed curls and crescent dabs through the mane
    draw_sickles(c)
    # (pass 3: draw_dark_bands is no longer called; both black feather bands are typed in s39_god_p3.fans)
    draw_tongues(c)
    with clip(c, union(SICKLE_L, SICKLE_R), diff_=True):    # pass 5: the old cloth's soft tones no longer leak
        draw_cloth(c)                                       # over the sickles (it is the underpainting of p5.cloth)
        p3.cloth(c)             # pass 3: maroon / black shadow shapes, crimson planes, pale smoke, fold lines
    p3.fans(c)                # pass 3: typed flame tongues, black feather bands with their points
    p4.fans(c)                  # pass 4: the missing tongues and feather points, mottled fan tones
    p5.fans(c)                  # pass 5: cream tongue cores, feathered band (left); thin band of blades (right)
    p5.cloth(c)                 # pass 5: the cloth as folds, the flesh column, the crimson wedge, the horned mass
    p5.low(c)                   # pass 5: rocks, blades, dome, columns, the left edge (CLAWS is no longer stroked)
    tone6(c)                    # pass 6: tone patches by measurement (see TONE6)
    # paint texture: soft mottling so the tones read as brushed paint
    tex_fill(c, rect(-MX, -MY, BW, BH), noise(0.011, 0.014, 4, 7.0), a=0.2, blend="soft")
    tex_fill(c, rect(-MX, -MY, BW, BH), noise(0.05, 0.05, 2, 3.0), a=0.08, blend="overlay")
