"""Shot 27 (frames 3037..3056): a blood-smeared hand gripping a chain-link fence from behind it, fingertips hooked through the mesh, in front of a yellow-gold sky with dark clouds and black tree silhouettes."""
import math

from dn import *
import numpy as np
import skia

from .s27_handfence_hand import draw_hand, HAND_SIL, FRONT


F0, F1 = 3037, 3056
CAM = {
    3037: (0.99994, 0.0040, -1.14, 6.33), 3038: (0.99994, 0.0040, -1.14, 6.33), 3039: (0.99998, 0.0029, -2.89, 6.82),
    3040: (0.99996, 0.0017, -3.69, 7.11), 3041: (1.00002, 0.0019, -4.18, 7.14), 3042: (0.99999, 0.0000, -3.59, 6.90),
    3043: (0.99999, -0.0002, -3.38, 6.71), 3044: (1.00002, -0.0010, -1.79, 3.64), 3045: (1.00005, 0.0025, -0.99, 2.07),
    3046: (1.00011, 0.0017, -0.18, 0.33), 3047: (1.00007, 0.0032, -0.04, 0.02), 3048: (1.0, 0.0, 0.0, 0.0),
    3049: (0.99995, 0.0000, -1.48, 1.87), 3050: (1.00000, -0.0006, -2.23, 2.75), 3051: (0.99995, -0.0015, -1.52, 4.14),
    3052: (0.99994, -0.0029, 1.36, 5.10), 3053: (1.00000, 0.0009, 2.78, 5.47), 3054: (0.99993, 0.0002, 0.67, 6.28),
    3055: (0.99998, 0.0005, -0.43, 6.59), 3056: (0.99998, -0.0003, -1.49, 6.94),
}


def cam_matrix(f):
    i = min(max(int(math.floor(f)), F0), F1)
    j = min(i + 1, F1)
    t = min(max(f - i, 0.0), 1.0)
    a, b = CAM[i], CAM[j]
    return sim_matrix(*[a[q] + (b[q] - a[q]) * t for q in range(4)])


# ---------------------------------------------------------------------------------------- sky
def vg(c0, c1, y0, y1):
    return lin((0, y0), (0, y1), [c0, c1])


# (shape, colour or shader, opacity, blur) painted in this order over the base tone; typed from frame 3048
SKY = [
    # ---- broad fields
    ("-40,-40! 1960,-40! 1960,330 1500,300 1150,330 800,300 330,250 -40,300!", "#54491f", 1.0, 60),
    ("1130,330 1500,300 1960,330! 1960,620! 1500,570 1250,570 1150,480", "#5a4f2a", 1.0, 45),
    ("480,870! 760,862 1000,870 1500,850 1960,860! 1960,1120! 480,1120!", vg("#d0c482", "#a39347", 870, 1080), 1.0, 25),
    # ---- top left: corner glow, olive, the gold swirl
    ("-40,-40 130,-40 125,95 60,115 -40,105", "#8a7435", 1.0, 28),
    ("-40,105 190,95 200,250 250,340 150,430 -40,430", "#544820", 1.0, 35),
    ("100,-30 200,-30 200,95 110,95", "#4a4020", 0.6, 25),
    ("60,150 110,95 170,55 215,40 190,80 140,120 100,170", "#a88a34", 0.8, 14),
    ("-40,140 60,120 150,150 210,230 150,250 60,200 -40,210", "#7a6628", 0.6, 24),
    ("330,40 420,30 470,60 430,85 350,80", "#6e5d28", 0.6, 16),
    ("200,30 225,35 262,88 296,150 325,185 345,215 320,235 290,205 262,160 236,100 208,60", "#c9a234", 1.0, 12),
    ("290,190 350,205 400,250 340,268 285,235", "#d8bc60", 0.9, 18),
    ("215,60 300,60 335,150 330,215 280,220 250,150", "#b89232", 0.9, 20),
    # ---- top: the dark cloud with its cores, olive lower lobe, gold wisps
    ("320,-30 330,60 345,120 380,170 440,185 500,195 560,215 620,250 680,285 730,290 770,265 790,220 765,170 790,120 "
     "800,60 790,-30", "#3c351b", 1.0, 28),
    ("370,46 477,40 480,123 400,130", "#2c2714", 0.9, 22),
    ("492,54 630,50 640,146 560,160 495,130", "#2e2915", 0.9, 22),
    ("654,154 740,160 770,230 720,262 670,235", "#332d17", 0.85, 20),
    ("330,170 420,190 520,222 610,262 640,292 600,300 520,275 430,245 350,215", "#6a5c2c", 0.95, 16),
    ("640,150 700,128 760,140 770,200 740,262 690,270 650,230", "#f4e6c4", 0.9, 18),
    ("575,133 620,138 665,158 692,180 660,186 620,170 585,152", "#b89a3a", 0.9, 9),
    ("690,100 760,96 790,130 770,158 710,150", "#c0a23e", 0.85, 16),
    # ---- top centre and right: gold, olive, the dark band
    ("770,-30 960,-30 1010,60 1020,170 940,190 850,160 800,110", "#9a8438", 1.0, 30),
    ("808,115 870,105 923,130 935,177 880,185 830,165", "#bfa84e", 0.9, 20),
    ("930,70 1000,60 1020,130 1010,200 950,205", "#b89a3c", 0.9, 22),
    ("1010,-30 1400,-30 1400,120 1150,115 1020,60", "#6a5b2b", 1.0, 30),
    ("1145,115 1300,110 1400,150 1390,223 1250,230 1150,200", "#4a4024", 0.9, 25),
    ("1390,-30 1660,-30 1650,140 1500,160 1400,120", "#6a6030", 1.0, 30),
    ("1500,77 1600,70 1650,110 1640,154 1540,160", "#7a7038", 0.8, 22),
    # ---- the white glow, centre left
    ("200,185 338,185 430,250 330,330 250,330", "#dccba0", 1.0, 28),
    ("240,340 400,340 420,520 300,560 230,460", "#e6d9aa", 1.0, 30),
    ("254,250 330,235 400,240 460,275 480,330 440,360 360,350 290,320 250,290", "#fbf5e8", 1.0, 22),
    ("380,320 500,300 620,305 740,320 800,390 805,480 790,560 700,590 600,585 480,560 410,510 380,420", "#fffdf8", 1.0, 26),
    ("746,172 830,180 900,215 930,255 900,290 840,300 790,270 750,220", "#fbf0e0", 1.0, 20),
    ("760,250 830,280 850,340 790,360 740,320", "#f6ecd8", 1.0, 22),
    ("640,290 700,292 750,320 772,372 740,380 690,350 650,320", "#c9b565", 0.6, 16),
    ("480,560 640,550 800,560 835,640 845,740 810,845 700,872 600,868 540,810 560,720 500,660", "#f9f2e2", 1.0, 24),
    ("400,640 540,640 580,700 520,720 430,700", "#e6d890", 0.8, 22),
    ("338,670 438,670 440,770 345,770", "#d8c858", 0.45, 18),
    ("77,446 192,446 192,531 77,531", "#c8a830", 1.0, 14),
    ("140,340 300,335 310,440 170,450", "#a8963f", 0.6, 22),
    ("360,500 520,520 560,640 520,700 420,680 380,600", "#f1e6c4", 1.0, 30),
    ("330,345 400,335 470,360 480,400 410,410 340,385", "#c9b76a", 0.75, 16),
    ("300,430 380,425 460,470 520,540 470,560 380,510 310,470", "#d6c57c", 0.7, 20),
    # ---- low: yellow, darker by the wrist, slanted rays
    ("385,1000 500,990 560,1120 385,1120", "#b8a650", 1.0, 20),
    ("1060,900 1214,900 1230,1120 1060,1120", "#9a8c48", 0.6, 40),
    ("1380,870! 1420,870! 1270,1100! 1220,1100!", "#dcd296", 0.5, 14),
    ("1560,870! 1610,870! 1470,1100! 1410,1100!", "#dcd296", 0.5, 14),
    ("1720,875! 1760,875! 1660,1100! 1610,1100!", "#dcd296", 0.45, 14),
    ("700,870! 750,870! 640,1100! 580,1100!", "#dcd296", 0.4, 14),
    # ---- right of the hand: gold band with a hot spot, dark cloud under it, lighter olive
    ("1006,230 1100,235 1200,255 1283,290 1290,308 1200,318 1100,312 1020,300", "#b8a548", 1.0, 22),
    ("990,235 1080,240 1110,290 1040,310 985,290", "#cdb85c", 0.9, 20),
    ("1066,292 1104,282 1142,300 1144,332 1109,348 1070,334", "#fff6e0", 1.0, 18),
    ("1150,323 1300,335 1375,375 1370,430 1250,432 1160,405", "#453c20", 0.95, 25),
    ("1214,446 1300,440 1360,470 1360,538 1280,545 1220,520", "#857838", 0.9, 22),
    ("1268,455 1340,455 1356,500 1290,505", "#a8a050", 0.7, 16),
    ("1085,500 1180,500 1185,590 1085,590", "#dccb8a", 1.0, 10),
    ("1180,600 1280,590 1300,650 1280,760 1160,790 1150,720 1175,660", "#cfc276", 1.0, 26),
    ("1250,540 1390,535 1400,600 1260,605", "#8a7c3c", 0.9, 22),
    # ---- right: the big dark cloud, its tail, the bright band under it
    ("1268,640 1300,600 1400,586 1560,580 1700,590 1800,620 1960,640! 1960,775! 1730,772 1500,770 1350,768 1290,740 1262,690",
     "#3d3820", 1.0, 20),
    ("1360,640 1500,625 1650,640 1650,732 1500,740 1360,732", "#2e2b18", 0.9, 24),
    ("1168,655 1290,650 1295,740 1200,745 1165,700", "#6a6030", 0.9, 22),
    ("1140,770 1300,765 1500,772 1720,790 1960,780! 1960,870! 1500,862 1160,860", "#e2da8c", 1.0, 22),
    ("1268,794 1360,785 1452,800 1450,840 1360,850 1275,840", "#fbf7e6", 1.0, 16),
    ("1568,796 1650,790 1730,805 1725,855 1640,865 1572,850", "#f8f4e4", 1.0, 16),
    ("215,-30 330,-30 440,-30 455,70 420,125 330,120 250,95 220,40", "#4d4220", 0.75, 30),       # the dark cloud reaches further left
    ("120,150 250,125 380,140 450,190 420,240 300,235 190,250 130,220", "#8f7d36", 0.6, 28),     # olive-gold above the white glow
    ("780,-30 1000,-30 1005,60 950,115 850,110 790,60", "#4f4420", 0.5, 30),                     # darker top centre
    ("1090,375 1200,370 1275,400 1270,500 1180,525 1100,505", "#8a7a3a", 0.45, 28),              # olive right of the fingers
    ("1260,545 1390,535 1450,575 1445,650 1330,665 1265,625", "#7a6c34", 0.5, 26),               # olive over the dark cloud's head
    ("480,930 600,915 655,960 650,1120 480,1120", "#7a6a2c", 0.4, 30),                           # olive low, by the left tree
    ("600,110 700,95 800,120 870,170 880,240 820,300 740,290 680,230 620,170", "#c9aa40", 0.6, 26),   # gold rays above the fingers
]


SKY_TEX = ((0.004, 0.009, 3, 5.0, 1.7, 0.45), (0.012, 0.03, 2, 9.0, 1.6, 0.30))


def sky(c):
    c.drawPaint(paint("#6a5d2e"))
    for spec, colr, a, bl in SKY:
        if isinstance(colr, str):
            fill(c, path(spec), colr, a=a, blur=bl)
        else:
            fill(c, path(spec), shader=colr, a=a, blur=bl)
    for fx_, fy_, oc, seed, gain, a in SKY_TEX:
        tex_fill(c, rect(-60, -60, 2040, 1200), noise(fx_, fy_, oc, seed, gain=gain), a=a, blend="soft")


# ---------------------------------------------------------------------------------------- trees
TREE_L = ("-40,338! 20,340 50,352 62,380 100,392 112,425 104,450 95,468 112,478 130,468 150,455 185,446 208,448 240,455 "
          "262,462 285,472 305,490 318,512 318,535 322,552 330,560 340,575 350,598 358,622 362,648 360,668 362,694 372,722 "
          "392,745 415,752 428,744 438,722 446,698 452,676 458,662 472,656 492,655 "
          "515,656 538,663 556,672 569,686 570,708 565,732 578,762 592,794 592,815 585,832 570,850 554,863 548,882 "
          "546,901 540,922 531,940 520,960 508,978 500,992 492,1001 462,1010 431,1017 410,1032 392,1048 394,1064 "
          "400,1120! -40,1120!")
TREE_R = ("1698,-40! 1685,0 1670,25 1655,40 1640,50 1625,60 1610,72 1592,86 1575,100 1558,112 1540,125 1520,138 "
          "1498,150 1460,165 1422,177 1398,183 1375,192 1360,206 1352,223 1358,240 1368,254 1355,268 1345,285 1350,305 "
          "1360,323 1372,342 1383,362 1378,385 1368,408 1355,430 1345,454 1346,474 1352,492 1362,512 1375,531 1391,540 "
          "1400,553 1414,563 1432,566 1452,563 1475,557 1498,555 1522,562 1545,571 1568,575 1591,578 1615,582 1637,586 "
          "1658,600 1675,617 1688,640 1698,663 1705,686 1710,709 1722,726 1737,740 1750,752 1760,763 1758,776 1756,786 "
          "1742,792 1729,801 1722,816 1722,832 1726,850 1733,863 1745,870 1756,871 1768,862 1775,848 1777,828 1774,809 "
          "1776,796 1779,786 1784,777 1791,771 1806,762 1822,755 1845,765 1868,778 1895,772 1920,763 1960,760! 1960,-40!")
# the dense part of the right tree (TREE_R is the hazy, out-of-focus foliage behind and left of it)
TREE_R2 = ("1700,-40! 1690,10 1668,40 1650,70 1640,105 1625,140 1600,180 1585,230 1590,280 1580,330 1570,380 1540,410 "
           "1490,430 1440,445 1400,470 1385,490 1400,515 1430,535 1470,560 1520,580 1560,590 1600,596 1637,600 1658,612 "
           "1675,627 1688,645 1698,663 1705,686 1710,709 1722,726 1737,740 1750,752 1760,763 1758,776 1756,786 1742,792 "
           "1729,801 1722,816 1722,832 1726,850 1733,863 1745,870 1756,871 1768,862 1775,848 1777,828 1774,809 1776,796 "
           "1779,786 1784,777 1791,771 1806,762 1822,755 1845,765 1868,778 1895,772 1920,763 1960,760! 1960,-40!")
# sky seen through the foliage: (shape, blur)
THIN_L = [("84,460 130,452 160,470 165,520 120,535 84,510", 10, 0.3), ("300,470 400,560 410,650 350,660 300,560", 10, -0.25),
          ("450,650 600,650 600,880 540,900 470,800", 10, -0.4), ("330,650 450,640 470,720 440,790 350,790 320,720", 12, -0.5),
          ("330,960 500,950 520,1100 330,1100", 14, -0.7), ("200,560 270,560 275,620 210,625", 8, -0.9)]
THIN_R = [("1680,215 1790,215 1800,330 1700,340", 12, -1.3)]
# small bright holes (sky) in the left tree and its larger lit leaves, typed: (x, y, rx, ry, rot)
SKYHOLES_L = [(110, 507, 15, 7, 0), (178, 550, 7, 10, 0), (245, 607, 5, 8, 0), (292, 650, 8, 10, 20)]
LIT_L = [(40, 705, 20, 12, 20), (100, 780, 9, 20, 10), (8, 770, 9, 20, 0), (160, 855, 11, 6, 0), (245, 775, 15, 10, 30),
         (332, 870, 12, 9, 0), (380, 760, 20, 13, 15), (145, 970, 14, 20, 30), (320, 1010, 20, 9, 0), (375, 1040, 24, 9, 0),
         (485, 845, 14, 9, 0), (280, 932, 10, 7, 0), (455, 770, 14, 8, 0), (410, 905, 10, 6, 0), (215, 905, 9, 12, 0)]
# clusters of lit leaves: (cx, cy, rx, ry, count)
LEAVES_L = [(40, 720, 40, 30, 5), (150, 630, 30, 20, 3), (220, 760, 30, 20, 4), (90, 780, 25, 20, 3), (135, 950, 35, 40, 6),
            (320, 870, 30, 25, 4), (330, 1070, 40, 30, 5), (250, 890, 60, 60, 5), (480, 740, 40, 60, 10), (520, 860, 35, 60, 8),
            (400, 600, 40, 40, 5), (60, 500, 40, 60, 5), (250, 500, 40, 40, 6), (40, 1000, 40, 60, 4)]
LEAVES_R = [(1667, 115, 25, 40, 10), (1752, 142, 40, 45, 12), (1640, 385, 50, 35, 14), (1700, 400, 40, 30, 8),
            (1560, 490, 60, 40, 14), (1450, 520, 40, 25, 7), (1863, 430, 50, 40, 12), (1820, 520, 60, 40, 10),
            (1880, 200, 50, 60, 6)]
GLINTS_R = [(1795, 496, 7), (1760, 531, 6), (1852, 469, 6), (1890, 500, 5), (1905, 610, 5)]   # bluish sky glints
# olive depth inside the right tree (lighter foliage masses)
DEPTH_R = [           ("1700,240 1740,232 1772,255 1770,300 1740,322 1705,305", "#2e2a18", 0.8, 10),
           ("1806,250 1860,245 1890,285 1870,330 1820,325", "#27240f", 0.7, 12),
           ("1440,230 1520,215 1560,260 1520,300 1450,290", "#25220f", 0.7, 14)]


def _foliage(spec, seed, bump=(17.0, -4.0, 11.0, 12, 9.0), bite=(20.0, 4.0, 24.0, 10, 9.0), r=(2.4, 7.0)):
    """Leafy edge for a typed silhouette, generated (seeded): clusters of small leaf shapes pushed out over the
    edge (bump) and clusters bitten into it (bite). Each tuple: spacing of the clusters along the edge, nearest and
    farthest distance of a cluster's centre from the edge, leaves per cluster, spread of a cluster.
    Returns (leaves to add, gaps to cut) as two paths."""
    xy, _ = sample_spline(spec, closed=True, step=2.0)
    n = len(xy)
    rg = rng_for("s27fol", seed)
    add, cut = skia.Path(), skia.Path()
    for dest, (gap, d0, d1, cnt, sig), sign in ((add, bump, 1.0), (cut, bite, -1.0)):
        i = 0.0
        while i < n - 1:
            k = int(i)
            a, b = xy[max(k - 3, 0)], xy[min(k + 3, n - 1)]
            L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1.0
            nx, ny = (b[1] - a[1]) / L, -(b[0] - a[0]) / L          # outward for a clockwise outline
            d = rg.uniform(d0, d1) * sign
            cx, cy = xy[k][0] + nx * d, xy[k][1] + ny * d
            i += gap * rg.uniform(0.6, 1.5) / 2.0
            if cx < -40 or cx > 1960 or cy < -40 or cy > 1120:
                continue
            for _ in range(int(cnt * rg.uniform(0.6, 1.4))):
                rr = rg.uniform(r[0], r[1])
                dest.addPath(ellipse(cx + rg.normal(0, sig), cy + rg.normal(0, sig), rr, rr * rg.uniform(0.4, 0.9),
                                     rg.uniform(0, 180)))
    add.setFillType(skia.PathFillType.kWinding)
    cut.setFillType(skia.PathFillType.kWinding)
    return add, cut


def _specks(clusters, seed, r=(2.0, 5.5)):
    """Small gaps of sky inside the foliage, in typed clusters (cx, cy, rx, ry, count)."""
    rg = rng_for("s27spk", seed)
    p = skia.Path()
    for cx, cy, rx, ry, cnt in clusters:
        for _ in range(cnt):
            a, d = rg.uniform(0, 6.2832), rg.rand() ** 0.6
            rr = rg.uniform(r[0], r[1])
            p.addPath(ellipse(cx + math.cos(a) * rx * d, cy + math.sin(a) * ry * d, rr, rr * rg.uniform(0.4, 0.9), rg.uniform(0, 180)))
    p.setFillType(skia.PathFillType.kWinding)
    return p


def _flecks(clusters, seed, k=1.0):
    rg = rng_for("s27f", seed)
    out = []
    for cx, cy, rx, ry, n in clusters:
        for _ in range(n):
            a, d = rg.uniform(0, 6.2832), rg.rand() ** 0.6
            out.append((cx + math.cos(a) * rx * d, cy + math.sin(a) * ry * d, rg.uniform(3.5, 8.0) * k, rg.uniform(0.35, 0.7),
                        rg.uniform(0, 180), rg.rand(), rg.uniform(0.55, 1.0)))
    return out


SPECKS_L = [(120, 500, 50, 40, 16), (300, 560, 60, 70, 22), (230, 640, 50, 40, 14), (370, 700, 40, 60, 18),
            (500, 740, 60, 80, 30), (430, 880, 70, 70, 26), (150, 760, 80, 50, 14), (330, 990, 80, 60, 20),
            (60, 620, 40, 60, 10), (520, 930, 40, 60, 18), (250, 860, 60, 50, 12)]
SPECKS_R = [(1700, 280, 60, 60, 22), (1620, 420, 60, 40, 20), (1500, 500, 70, 40, 22), (1790, 480, 60, 50, 18),
            (1860, 300, 50, 80, 16), (1660, 150, 50, 60, 18), (1750, 640, 40, 60, 14), (1880, 620, 40, 60, 10)]
_TL = (path(TREE_L),) + _foliage(TREE_L, "L") + (_specks(SPECKS_L, "L"),)
_TR = (path(TREE_R2),) + _foliage(TREE_R2, "R") + (_specks(SPECKS_R, "R"),)
_TH = (path(TREE_R),) + _foliage(TREE_R, "H", bump=(26.0, 0.0, 22.0, 12, 14.0), bite=(34.0, 6.0, 30.0, 10, 13.0), r=(4.0, 10.0))
_FL = _flecks(LEAVES_L, "L")
_FR = _flecks(LEAVES_R, "R", 1.5)


def _tree(c, parts, colr, a=1.0):
    with layer(c, a=a):
        fill(c, parts[0], colr)
        fill(c, parts[1], colr)
        fill(c, parts[2], "#000", blend="dstout")
        if len(parts) > 3:
            fill(c, parts[3], "#000", a=0.6, blend="dstout")


def trees(c):
    # hazy foliage behind the right tree (far out of focus)
    with layer(c, blur=3.4):
        _tree(c, _TH, "#33311f", a=0.9)
    with layer(c, blur=2.4):
        for parts, fl, sh in ((_TL, _FL, "#17160d"), (_TR, _FR, "#16160d")):
            _tree(c, parts, sh)
            with clip(c, parts[0]):
                if parts is _TR:
                    for spec, colr, a, bl in DEPTH_R:
                        fill(c, path(spec), colr, a=a, blur=bl)
                for x, y, r, k, rot, t, a in fl:
                    fill(c, ellipse(x, y, r, r * k, rot), mix("#6a6428", "#b4ad52", t), a=a * 0.85, blur=1.2)
        for x, y, rx, ry, rot in LIT_L:
            fill(c, ellipse(x, y, rx * 0.7, ry * 0.6, rot), "#a9a046", a=0.75, blur=2.0)
        for x, y, r in GLINTS_R:
            fill(c, ellipse(x, y, r, r * 0.8), "#c8d6dc", a=0.9, blur=1.5)


# ---------------------------------------------------------------------------------------- fence
# knots of the even rows (A, C, E, G) and of the odd rows (Z, B, D, F); odd[i] lies between even[i] and even[i+1].
# Rows Z and G and the first / last columns are outside the frame (extrapolated).
KE = {
    "A": [(-300, 138), (62, 138), (446, 131), (779, 132), (1128, 138), (1460, 138), (1806, 124), (2150, 124)],
    "C": [(-320, 510), (40, 507), (402, 496), (768, 483), (1120, 484), (1466, 502), (1840, 494), (2200, 495)],
    "E": [(-390, 880), (-12, 880), (369, 871), (752, 858), (1137, 864), (1506, 866), (1893, 875), (2270, 880)],
    "G": [(-400, 1255), (-15, 1255), (365, 1250), (750, 1250), (1140, 1248), (1510, 1250), (1895, 1255), (2280, 1255)],
}
KO = {
    "Z": [(-90, -50), (263, -50), (630, -50), (956, -50), (1292, -50), (1606, -50), (1943, -50), (2290, -50)],
    "B": [(-130, 325), (236, 322), (600, 301), (946, 306), (1296, 306), (1643, 310), (1990, 305), (2340, 305)],
    "D": [(-170, 700), (201, 696), (575, 678), (940, 680), (1310, 678), (1671, 679), (2035, 680), (2400, 680)],
    "F": [(-230, 1065), (148, 1062), (541, 1062), (940, 1058), (1333, 1052), (1702, 1061), (2080, 1065), (2460, 1065)],
}
ROW_ORDER = "ZABCDEFG"
BAR = 8.0            # half length of the short horizontal twist of a knot: the wires leave from its two ends
# hand-drawn irregularities. FIX: an apex whose arriving and leaving wire do not meet (hidden behind the middle
# finger); VIA: a point a bowed wire passes through between two apexes. Keys: (strand kind, column, row it leaves).
FIX = {("P", 3, "B"): ((931, 287), (931, 315)), ("Q", 4, "B"): ((961, 311), (961, 306))}
VIA = {("P", 4, "C"): [(1219, 581)]}


def wire_w(y):
    return 8.6 + 3.2 * min(max(y / 1080.0, 0.0), 1.0)


def _strands():
    """Every wire as a list of polylines (one per knot-to-knot piece). Strand P_i zigzags between the knots
    even[i] (on its left) and odd[i] (on its right); strand Q_i between odd[i-1] (left) and even[i] (right).
    An apex sits at the near end of the knot's twist."""
    out = []
    for i in range(8):
        for kind in "PQ":
            if kind == "Q" and i == 0:
                continue
            ap = []
            for r in ROW_ORDER:
                if kind == "P":
                    x, y = KO[r][i] if r in KO else KE[r][i]
                    x += -BAR if r in KO else BAR
                else:
                    x, y = KO[r][i - 1] if r in KO else KE[r][i]
                    x += BAR if r in KO else -BAR
                arrive, leave = FIX.get((kind, i, r), ((x, y), (x, y)))
                ap.append((r, arrive, leave))
            for (r0, _, p0), (_, p1, _) in zip(ap[:-1], ap[1:]):
                out.append([p0] + VIA.get((kind, i, r0), []) + [p1])
    return out


STRANDS = _strands()
KNOTS = [k for r in list(KE.values()) + list(KO.values()) for k in r]


def fence(c, edge="#3a3327", core="#575040", a=0.85, blur=0.9, k=1.0):
    with layer(c, a=a, blur=blur):
        for colr, dw in ((edge, 0.0), (core, -3.4)):
            for S in STRANDS:
                ys = [p[1] for p in S]
                xs = [p[0] for p in S]
                if max(ys) < -20 or min(ys) > 1100 or max(xs) < -20 or min(xs) > 1940:
                    continue
                stroke(c, poly(S, closed=False), colr, wire_w(sum(ys) / len(ys)) * k + dw)
            for x, y in KNOTS:
                stroke(c, line(x - BAR, y, x + BAR, y), colr, wire_w(y) * 1.12 * k + dw)


# ---------------------------------------------------------------------------------------- frame
M = 16  # margin (art px) round the cached picture so the shake never shows an edge


def picture(c):
    """The whole drawing in key-frame coordinates (the cache has a margin of M px on every side)."""
    c.translate(M, M)
    sky(c)
    trees(c)
    fence(c)
    draw_hand(c)
    # the fence passes in front of the hand, except where the fingertips hook over it
    with clip(c, HAND_SIL):
        with clip(c, FRONT, diff_=True):
            fence(c, edge="#17100a", core="#241a11", a=0.88, blur=1.0, k=0.75)


def draw(c, f, ctx):
    img, ppa = ctx.cache("s27_art", 1920 + 2 * M, 1080 + 2 * M, picture)
    m = skia.Matrix.Concat(cam_matrix(f), skia.Matrix.Scale(1.0 / ppa, 1.0 / ppa))
    m = skia.Matrix.Concat(m, skia.Matrix.Translate(-M * ppa, -M * ppa))
    sh = img.makeShader(skia.TileMode.kClamp, skia.TileMode.kClamp, skia.SamplingOptions(skia.FilterMode.kLinear), m)
    c.drawPaint(paint(shader=sh))


def post(rgb, f, ctx):
    return fx.soften(rgb, ctx, 1.3)
