"""The top of the frame is the hair mass itself: the vertical light ramp of the background (s31_evil_face.BG) carries its tone, here are only the ribbons on it. The high-contrast parts are the two clusters of locks that hang in front of the pale cheeks: left   trunk TRUNK_L with the spikes B1 (tip 109,697), B2 (97,831), B4 (228,925), B5 (222,956) and the long lock B6 down to the frame bottom; the thin spike B7 beside it; pale gaps G_L inside; the pale leaves of lit background LEAVES_L at the far left; the pale "ghost" lock GHOST_L behind. right  trunk TRUNK_R: narrows to a knot at 1619..1703,760 and fans into the spikes R3 (tip 1616,1025), R4 (1682,1076), R5 (1727,957), the pale olive lock R2, two long thin strands; right of it the lit background PALE_R with the dark lock LOCK_R3 and spike R4b across it, the disc at the frame edge. draw_hair_back: everything behind the face; draw_hair: the strands across the forehead and the clusters."""
from dn import *
import numpy as np
import skia

LOCK_L = lin((0, 250), (0, 1080), ["#4a4d2a00", "#60603a", "#83845b", "#9aa66d", "#c8d898"], [0, 0.14, 0.54, 0.78, 1.0])
LIT_LOCK = lin((0, 350), (0, 650), ["#74744c", "#7c7d54", "#909269", "#989a70"], [0, 0.33, 0.7, 1.0])
LOCK_R = lin((0, 0), (0, 1080), ["#2c2a17", "#4c4a2e", "#696742", "#8c8f63", "#c6ce9e"],
             [0, 0.26, 0.55, 0.74, 1.0])

# ------------------------------------------------------------------------------------------ left cluster
TRUNK_L = ("150,250! 172,320 181,356 178,425 187,487 166,562 "
               "150,600 128,650 109,697! 134,658 158,615 "                              # spike B1
               "147,655 141,706 125,762 97,831! 127,800 158,752 188,702 "               # spike B2
               "191,750 195,800 203,850 212,900 225,956! 235,900 240,845! "             # spike B4
               "252,870 258,930 252,1025! 270,960 284,890! "                            # spike B5
               "297,925 312,987 350,1050 410,1200! 497,1200! 431,1050 400,987 375,925 362,880 "   # long lock B6
               "353,800 350,720 362,650 375,550 381,487 400,425 437,362 470,300 490,250!")
B7 = "368,640,2 378,690,8 388,750,6 394,803,0.5"
# pale gaps in the trunk (lit skin / background seen between the locks) and lighter facets of lit hair
G_L = [("219,675 228,659 256,700 284,737 289,762 281,790! 266,756 241,712", "#b0b487"),
       ("294,828 303,800 312,850 316,878! 303,856", "#c2ca98"), ("353,862 362,864 370,909! 357,903", "#d2daa8"),
       ("134,642 161,601 153,640", "#c6ca98")]
FACETS_L = [("190,365! 212,353 250,362! 248,420 236,480 222,560 205,645! 196,600 190,540 186,480 184,420", "#8c8d62"),
            ("181,359 212,353 256,381 247,403 219,412 181,444", "#7b7a52"),
            ("237,425 281,409 262,462 240,470", "#77774e"),
            ("185,377 223,354 250,369 252,410 215,461 192,531 178,446", "#74744b")]
# lit background showing between the locks at the far left, top to bottom
LEAVES_L = [("123,54 165,4 173,8 135,69 115,104 98,92", "#868669"), ("96,108 104,115 96,150 75,187 73,173 81,135", "#6e6e50"),
            ("-80,196! 42,142 46,146 31,200 -80,246!", "#5c5c40"),
            ("-80,311! 50,308 88,304! 54,332 -80,365!", "#8e9068"), ("-80,385! 46,366 94,362! 62,402 25,434 -80,455!", "#9ba26f"),
            ("-80,490! 50,492 106,472! 70,510 40,545 -80,545!", "#b4bc86"),
            ("-80,588! 40,555 75,520 120,490 166,476! 150,515 120,560 80,595 40,606 -80,610!", "#bcc689"),
            ("-80,612! 60,604 120,575 150,600 147,644 119,653 62,669 -80,703!", "#d4d8a6")]
GHOST_L = path("-80,703! 62,669 119,653 150,645! 160,700 190,775! 100,881 -80,994!")
ARC_L = "0,703,1 62,669,3 119,653,3 147,644,1"
BRIGHT_L = path("-80,994! 100,881 190,775! 215,900 240,1000 250,1200! -80,1200!")
# the cheek beside the trunk: lit above, a tone darker below the line 447,837 -> 500,1080
CHEEK_L = path("378,655 431,665 450,737 456,800 447,837 400,812 356,800 352,720 366,650")
CHEEK_SH_L = path("352,800 400,810 447,837 450,894 475,956 500,1200! 440,1200! 400,987 375,925 352,862")

# ------------------------------------------------------------------------------------------ right cluster
TRUNK_R = path("1500,-20! 1705,-20! 1712,150 1718,300 1722,430 1716,500 1692,580 1677,650 1673,705 1672,765 "
               "1691,825 1714,893 1727,957! 1712,925 1690,862 1668,812! "               # spike R5
               "1664,864 1674,925 1684,990 1682,1076! 1672,1041 1650,985 1622,932! "    # spike R4
               "1612,960 1616,1025! 1603,990 1587,925 1580,884! "                       # spike R3
               "1560,878 1543,874! 1580,850 1619,822! 1608,780 1593,731! "              # round the pale triangle
               "1593,700 1593,651 1571,600 1539,500 1520,400 1510,250")
R2 = path("1543,874! 1580,880! 1576,925 1561,990 1540,1200! 1470,1200! 1513,1022 1523,957 1535,900")
STRANDS_R = ["1590,728,2 1548,860,4 1510,977,4 1440,1200,3", "1719,815,1 1787,877,3.5 1852,932,3.5 2000,1005,2",
             "1727,950,3 1745,962,2 1758,966,0.5", "1735,538,3 1740,620,5 1742,718,0.5"]
G_R = [("1632,728 1648,751 1640,767! 1628,745", "#d6daac"), ("1606,790 1622,800 1614,812", "#c8cc9e")]
LEAF_R2 = path("1713,344 1732,338 1748,377 1739,448 1730,512! 1722,441 1711,383")
SLIVER_R = path("1764,341! 1787,364 1786,430! 1771,377")
PALE_R = path("1797,360! 1845,322! 2000,435! 2000,568! 1852,499 1819,486 1797,448!")
LOCK_R3 = path("1722,440! 1797,448 1819,486 1852,499 2000,566! 2000,630! 1852,577 1787,545 1735,532 1722,520!")
R4B = path("1787,545! 1813,590 1829,654 1839,716! 1819,667 1797,603")
WEDGE_R = path("1735,532! 1745,615 1736,680 1684,699! 1700,640 1719,603 1703,583!")
BRIGHT_R = path("1543,874! 1593,731! 1619,822! 1703,770 1736,680 1736,560! 2000,620! 2000,1200! 1465,1200!")
BAND_R = path("1755,654 1819,706 1884,757 2000,790! 2000,856! 1864,815 1787,770 1703,731!")
R_LIGHT = ["1587,23,3 1583,200,6 1578,350,6 1575,531,3", "1645,46,1 1660,200,5 1682,300,4 1698,331,1"]
# the left third of the trunk is a lighter lock; the dark hair right of the trunk up to the frame corner
BAND_TL = path("1500,-20! 1578,-20! 1578,400 1595,500 1608,600 1600,650! 1571,600 1539,500 1520,400 1510,250")
DARK_UR = path("1705,-20! 2000,-20! 2000,435! 1845,322! 1797,360! 1797,448! 1722,440!")
LIGHT = [
    "1496,10,6 1465,155,14 1414,289,16 1352,392,14 1270,485,10 1187,557,7 1105,619,3",
    "1342,247,4 1208,294,10 1063,325,12 940,350,14 837,371,12 734,397,8 651,423,3",
    "1404,134,3 1300,170,8 1146,232,10 1040,270,8 940,309,5", "1352,103,3 1208,155,10 1084,222,12 990,280,6",
    "1345,10,4 1252,45,8 1152,75,10 1063,108,10 960,141,10 795,186,10 703,206,8 589,211,6 465,216,2",
    "730,0,8 723,31,14 705,120,12 692,206,3", "620,0,14 600,60,14 574,134,4",
    "223,19,10 320,55,30 423,96,30 538,155,22 640,190,6", "473,223,10 400,290,28 320,350,26 254,400,8",
    "837,340,4 692,402,10 589,454,12 527,515,10 476,588,4", "878,381,3 734,443,8 661,515,3",
    "620,258,4 507,340,10 435,443,12 393,536,6",
]
# broad darker locks of the fringe between the ribbons
SHADE = ["1404,340,10 1321,412,40 1105,485,50 899,540,40 744,577,10", "1311,186,8 1150,240,26 950,309,10",
         "1230,120,6 1100,170,22 960,230,24 820,290,8"]
# thin dark strands of the fringe across the forehead (root to tip)
DARK = [
    "960,515,3 880,540,4 780,570,4 700,595,3 670,605,0.5", "960,455,3 850,470,4 760,492,3 700,512,0.5",
    "700,440,2 620,470,6 540,520,8 470,570,5 430,600,0.5", "600,420,2 520,470,7 460,530,7 420,575,0.5",
    "880,395,2 780,410,4 690,430,3 640,445,0.5",
    "945,698,1 1100,655,4 1250,612,5 1400,575,4 1525,538,1",
    "1440,560,4 1452,620,8 1462,680,6 1466,705,0.5",
    "381,566,1 437,578,3 462,586,3", "475,575,1 437,625,3 417,669,0.5", "431,487,1 427,520,3 425,550,0.5",
    "1532,541,1 1458,577,3 1400,602,2",
]


FRINGE_EDGE = path("655,597! 700,594 800,583 900,568 1000,548 1100,523 1200,492 1320,450! 1330,420 1375,330 "
                   "1440,200! 400,200! 400,553! 560,583")
LOCK_A = path("655,596! 700,578 800,556 900,530 1000,505 1100,478 1200,442 1250,420 1330,370! 1320,450! 1200,492 "
              "1100,523 1000,548 900,568 800,583 700,594")
LOCK_B = ["1515,0,4 1490,90,5 1440,200,5 1375,330,5 1330,420,5 1270,500,5 1200,570,5 1100,640,4 1000,690,3 900,725,2 "
          "860,738,0.5", "1345,330,2 1300,420,3 1245,490,3 1180,560,3 1110,615,2 1050,652,0.5"]


def draw_hair_back(c):
    """Behind the face: the lit background at both sides, the pale ghost locks, the disc at the right edge."""
    for spec, colr in LEAVES_L:
        fill(c, path(spec), colr, blur=2.2)
    fill(c, GHOST_L, "#b1b588", blur=3)
    taper(c, ARC_L, color="#8a8c64", blur=1.2)
    fill(c, BRIGHT_L, shader=lin((0, 780), (0, 1000), ["#eef2c4", "#fefcd8"]), blur=5)
    # right
    fill(c, BRIGHT_R, shader=lin((0, 560), (0, 900), ["#dfe4b0", "#f3f3c6"]), blur=4)
    fill(c, BAND_R, "#d1ce9f", blur=4)
    fill(c, PALE_R, "#c0c787", blur=2)
    fill(c, circle(1819, 386, 10), "#84865c", blur=4)
    fill(c, WEDGE_R, "#c0c494", blur=2.5)
    fill(c, ellipse(1915, 195, 60, 105), "#959a70", blur=4)
    fill(c, ellipse(1905, 160, 26, 40), "#aab288", blur=10)
    fill(c, ellipse(1898, 250, 18, 26), "#a6ae84", blur=10)


FRINGE2 = [
    "780,240,60 720,300,54 667,373,44 610,440,34 565,506,24 520,580,12 483,649,1",
    "700,330,14 640,400,16 580,470,14 540,520,10 505,565,1",
    "910,240,90 880,300,76 861,353,62 835,430,50 810,506,36 790,580,18 774,649,1",
    "970,300,36 955,350,30 942,404,26 925,480,22 905,560,14 886,629,1",
    "1330,300,40 1300,340,34 1250,400,30 1146,537,24 1075,629,16 1034,690,1",
    "1350,300,24 1356,380,18 1361,455,14 1368,540,14 1371,608,12 1362,680,8 1355,731,1",
    "1455,380,40 1452,440,30 1450,480,22 1448,540,18 1445,590,10 1442,629,1",
    "1210,300,30 1180,380,22 1150,460,18 1120,550,12 1105,629,1", "800,220,40 760,300,30 720,390,24 690,470,14 668,540,1",
    "560,260,50 520,340,40 480,420,26 450,500,12 432,560,1", "1050,250,50 1030,330,40 1010,420,24 995,500,10 985,560,1",
    "1425,250,14 1430,400,16 1428,560,12 1425,650,1", "1490,250,20 1495,450,18 1500,620,12 1500,720,1",
    "190,520,30 150,600,44 100,690,36 55,750,16 20,790,1",
]
FRINGE_SH = lin((0, 200), (0, 720), ["#5a5736", "#6e6c47", "#807f58", "#8a8b62", "#94966c"], [0, 0.2, 0.45, 0.75, 1.0])
LIFT2 = lin((0, 0), (0, 360), ["#2c2a1a", "#00000000"])
_M3309 = skia.Matrix()
sim_matrix(1.0036, -0.613, -20.6, -25.7).invert(_M3309)


def _grown(spec, g):
    """A lock at growth g: its points pulled back towards the root (0.3 of the length at g = 0)."""
    P, C, E = pts(spec)
    q = 0.3 + 0.7 * min(g, 1.2)
    return P[0] + (P - P[0]) * q, C, E


def draw_fringe(c, g):
    if g <= 0.01:
        return
    with xf(c, m=_M3309):
        with layer(c, a=min(1.0, g), blend="screen"):
            c.drawRect(skia.Rect.MakeLTRB(-300, -300, 2300, 380), paint(shader=LIFT2))
        with layer(c, a=min(1.0, g * 1.6)):
            for spec in FRINGE2:
                lock = taper_path(_grown(spec, g))
                c.drawPath(lock, paint(shader=FRINGE_SH, blur=1.4))
                stroke(c, lock, "#5c5a38", 2.4, a=0.6, closed=True, blur=1.0)


def _bend(shape, g):
    if g <= 0:
        return shape
    P, C, E = pts(shape)
    P = P.copy()
    u = ((P[:, 1] - 280.0) / 720.0).clip(0.0, 1.0)
    P[:, 0] -= 55.0 * g * np.sin(np.pi * u)
    return P, C, E


def _thin(shape, g):
    """A pale leaf of lit background at the far left at fall g: the hair closes over it from the right."""
    P, C, E = pts(shape)
    P = P.copy()
    P[:, 0] = -80.0 + (P[:, 0] + 80.0) * (1.0 - 0.45 * min(g, 1.0))
    return P, C, E


# L2, upper right (3309 coordinates): the hair has closed over the lit background there, one pale leaf is left; a
# broad dark lock sweeps down to the right edge
UR2 = path("1700,-80! 2000,-80! 2000,600! 1900,560 1800,520 1740,560 1700,600!")
UR2_SH = lin((0, 0), (0, 600), ["#34321e", "#4c4a2e", "#605c3a", "#6c6a46"], [0, 0.4, 0.75, 1.0])
UR2_LEAF = path("1812,392 1900,396 1905,440 1820,432")
UR2_LOCK = "1690,590,26 1800,700,40 1930,825,30"


def draw_right2(c, g):
    if g <= 0.01:
        return
    with xf(c, m=_M3309):
        with layer(c, a=min(1.0, g * 1.4)):
            fill(c, UR2, shader=UR2_SH, blur=4)
            fill(c, UR2_LEAF, "#c6cd94", blur=2)
            taper(c, UR2_LOCK, shader=lin((0, 580), (0, 830), ["#6a6844", "#8a8c62"]), blur=2)


def draw_hair(c, k=0.0, g=0.0):
    """k: narrowed glare (unused here); g: how far the fringe has fallen (0 = drawing L of 3300, 1 = L2 of 3309)."""
    # ribbons in the mass, thin dark strands over the forehead
    for spec in SHADE:
        taper(c, spec, color="#1c1a0c", a=0.16, blur=7.0)
    for spec in LIGHT:
        taper(c, spec, color="#2a2a18", blend="screen", blur=4.0)
    fa = 1.0 - 0.6 * min(g, 1.0)                           # the fringe of 3300 gives way to the fallen one of 3309
    with xf(c, -10 * g, 34 * g):
        with layer(c, a=0.25 * fa):
            fill(c, FRINGE_EDGE, "#86895f", blur=1.8)
            # (it fades out upwards into the mass and to the left into the side cluster)
            c.drawPaint(paint(shader=lin((0, 220), (0, 430), ["#ffffff00", "#ffffffff"]), blend="dstin"))
            c.drawPaint(paint(shader=lin((440, 0), (640, 0), ["#ffffff00", "#ffffffff"]), blend="dstin"))
        fill(c, LOCK_A, "#7b7958", a=0.45 * fa, blur=1.5)
        for spec in LOCK_B:
            taper(c, spec, color="#6c6b46", a=0.9 * fa, blur=1.0)
        for spec in DARK:
            taper(c, spec, color="#6c6b46", a=0.9 - 0.4 * min(g, 1.0), blur=1.0)
    if g > 0.01:                                           # the hair closes over the lit leaves at the far left
        with layer(c, a=min(1.0, 1.5 * g)):
            fill(c, rect(-90, 290, 270, 420), shader=lin((0, 290), (0, 710), ["#55532f", "#6a6a42", "#7a7b52"]), blur=6)
            for spec, colr in LEAVES_L[3:]:
                fill(c, path(_thin(spec, g)), colr, blur=2.2)
    draw_fringe(c, g)
    # left cluster
    for spec, colr in LEAVES_L[:3]:
        fill(c, path(spec), colr, blur=2.5)
    trunk = path(_bend(TRUNK_L, g))
    fill(c, trunk, shader=LOCK_L, blur=1.4)
    with clip(c, trunk):
        fill(c, path(_bend(FACETS_L[0][0], g)), shader=LIT_LOCK, blur=3)
        for spec, colr in FACETS_L[1:]:
            fill(c, path(_bend(spec, g)), colr, a=0.6, blur=3)
    for spec, colr in G_L:
        fill(c, path(_bend(spec, g)), colr, blur=1.6)
    taper(c, _bend(B7, g), shader=LOCK_L, blur=1.2)
    # right cluster
    fill(c, DARK_UR, shader=lin((0, 0), (0, 450), ["#2c2a17", "#45422a", "#5f5c40", "#6a6746"], [0, 0.33, 0.67, 1.0]), blur=2)
    fill(c, ellipse(1915, 195, 60, 105), "#959a70", blur=4)
    fill(c, ellipse(1905, 160, 26, 40), "#aab288", blur=10)
    fill(c, LOCK_R3, shader=LOCK_R, blur=1.6)
    fill(c, R4B, shader=LOCK_R, blur=1.3)
    fill(c, SLIVER_R, "#c0c690", blur=1.6)
    draw_right2(c, g)
    with xf(c, -22 * g, 40 * g, sx=1 + 0.3 * g, sy=1.0, about=(1650, 600)):
        fill(c, R2, shader=lin((0, 870), (0, 1080), ["#a0a678", "#b7be90", "#c8d0a0"]), blur=1.6)
        fill(c, TRUNK_R, shader=LOCK_R, blur=1.4)
        fill(c, LEAF_R2, "#706d4a", blur=2.5)
        for spec, colr in G_R:
            fill(c, path(spec), colr, blur=1.5)
        for spec in STRANDS_R:
            taper(c, spec, shader=LOCK_R, blur=1.1)
        with clip(c, TRUNK_R):
            fill(c, BAND_TL, "#787650", a=0.45, blend="screen", blur=6)
            for spec in R_LIGHT:
                taper(c, spec, color="#34341f", blend="screen", blur=3)
