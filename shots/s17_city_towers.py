"""Typed from frames 2300 (P 0..1080), 2200 (P 562..1642) and 2152 (P 833..1913). C left below P 860, the D / L0 pitches, A's dots) were replaced by these eye-read values in this pass."""
import math

from dn import *
import skia

from .s17_city_kit import *

def _merged_bands(c, face, seed, n, tone, slope=0.0):
    b = face.getBounds()
    box = rect(b.left() - 30, b.top() - 30, b.width() + 60, b.height() + 60)
    with layer(c):
        for i in range(n):
            rg = rng_for("s17band", seed, i)
            y = rg.uniform(b.top() + 20, b.bottom() - 20)
            x0 = rg.uniform(b.left() - 10, b.left() + b.width() * 0.4)
            x1 = rg.uniform(b.left() + b.width() * 0.6, b.right() + 10)
            hh = rg.uniform(13, 24)
            ya = y + slope * (x0 - b.right())
            yb = y + slope * (x1 - b.right())
            fill(c, poly(f"{x0},{ya - hh / 2} {x1},{yb - hh / 2} {x1},{yb + hh / 2} {x0},{ya + hh / 2}"), tone)
        mask_noise(c, box, 0.03, 0.09, seed + 0.7, bias=kb(0.8))


def _break(c, face, seed, wall, dark, k=1.0, bands=3, slope=0.0, tint=0.15):
    b = face.getBounds()
    box = rect(b.left() - 30, b.top() - 30, b.width() + 60, b.height() + 60)
    with clip(c, face), poster(c, 1.0, 1.6, 0.5):
        if tint:
            blotch(c, box, "#8e8a96", 0.006, 0.004, seed + 0.1, bias=-0.1, gain=2.5, a=tint)   # soft tone patches
        blotch(c, box, wall, 0.006, 0.005, seed + 0.2, bias=kb(0.10 * k))        # lit patches: windows swallowed
        blotch(c, box, wall, 0.006, 0.06, seed + 0.3, bias=kb(0.10 * k))         # long gaps that run along the rows
        blotch(c, box, dark, 0.008, 0.05, seed + 0.4, bias=kb(0.06 * k))         # long blots: neighbouring rows merged
        if bands:
            _merged_bands(c, face, seed, bands, dark, slope)


# ------------------------------------------------------------------------------------------------ tower E
# right-hand tower, x 1530..1920; flat roof box with two antennas; light walls with long dark window bands
E_SIL = path("1530,1450! 1530,262! 1587,210! 1607,210! 1607,149! 1867,157! 1867,212! 1920,214! 1920,1450!")
E_SIDE = path("1530,262! 1587,210! 1585,1000! 1578,1450! 1505,1450! 1520,1000!")
E_BOX = path("1607,149! 1867,157! 1867,213! 1607,211!")
E_MULL = [1601, 1613, 1626, 1641, 1656, 1670, 1701, 1721, 1751, 1781, 1811, 1841, 1851, 1866, 1881, 1897, 1912]
F_ = "1590-1925"
E_ROWS = [
    (232, "1760-1925", 10), (251, "1595-1640 1655-1720 1728-1742 1750-1772 1788-1925"),
    (272, "1668-1722 1728-1776 1782-1858 1866-1925"), (287, "1590-1650 1666-1722 1726-1764 1782-1800"),
    (336, "1592-1712 1722-1778 1784-1856 1866-1876 1900-1925"),
    (357, "1592-1712 1720-1778 1784-1858 1866-1874 1890-1898"), (383, "1645-1676 1682-1716 1720-1772 1780-1830"),
    (403, F_), (425, "1590-1692 1735-1772 1782-1846 1852-1925"), (448, "1622-1700 1782-1846"),
    (470, "1590-1662 1672-1795 1806-1848 1856-1862 1880-1925"), (495, "1590-1700 1718-1848 1858-1925", 15),
    (530, "1590-1702 1722-1840", 14), (550, "1590-1702 1718-1925", 11), (573, "1590-1832 1840-1870 1900-1925", 14),
    (603, "1592-1712 1735-1808 1815-1862 1876-1925", 16), (630, "1592-1856 1866-1876", 15),
    (657, "1735-1925", 15), (677, "1640-1925", 16), (702, "1735-1925", 14), (720, "1700-1925"),
    (752, "1733-1925", 16), (823, "1590-1690 1706-1780 1810-1820", 14), (845, "1752-1925", 14),
    (870, "1742-1925", 14), (893, "1752-1800 1820-1830 1900-1925", 11), (929, F_, 14), (950, F_, 12),
    (978, F_, 16), (1002, F_, 16), (1032, "1590-1745"), (1062, "1590-1785 1795-1925", 15),
    (1077, F_), (1102, F_), (1129, F_), (1154, F_), (1177, F_), (1202, F_), (1227, "1590-1850"),
    (1250, "1590-1830"), (1272, "1610-1840"), (1300, "1590-1760"), (1324, "1590-1740 1800-1925"), (1350, F_),
]


def _e_side_slope(y):
    return rows_slope(y, [(250, -0.85), (750, 0.0), (1350, 0.9)])


def draw_E(c):
    fill(c, E_SIL, LIGHT)
    bb = rect(1490, 140, 440, 1320)
    with clip(c, E_SIL), poster(c, 1.0, 1.6, 0.5):
        fill(c, bb, shader=lin((0, 200), (0, 1450), ["#b8b3bd", "#b6b2bc", "#b6b2bc"]))
        blotch(c, bb, "#7f7a86", 0.09, 0.07, 52, bias=-0.2, gain=3.0, a=0.38)
        pass  # blotch(c, bb, "#a29da8", 0.22, 0.006, 53, bias=-0.25, gain=3.0, a=0.3)
        fill(c, E_SIDE, "#b4afb9", a=0.8)
        # side wall: two columns of small windows on sloping rows
        side = []
        for y, *_ in E_ROWS:
            side.append((y + 6, "1532-1548 1564-1582"))
        eroded_rows(c, side, 8, DARK, bb, 51, slope=_e_side_slope, xref=1560, wob=2.0, keep=0.85, fat=1.6, fat_keep=0.25)
        stroke(c, "1587,210 1585,1000 1578,1450", WHITE, 5)
        fill(c, E_BOX, "#b2aeb7")
        # faint grey storeys where the dark bands drop out (2300: the rows go on at the same pitch, only paler)
        eroded_rows(c, [(y, F_, 6) for y in (311, 776, 800, 911)], 6, "#8a8692", bb, 54, wob=1.0, keep=0.75, fat=1.3,
                    fat_keep=0.15)
        eroded_rows(c, [(r[0], r[1], (r[2] if len(r) > 2 else 12) * 0.9) for r in E_ROWS], 12, DARK, bb, 50, wob=0.8, keep=0.97, fat=1.3, fat_keep=0.08)
    _break(c, inter(E_SIL, rect(1588, 215, 340, 1240)), 207, "#b6b2bc", DARK, k=0.8, bands=3)
    with clip(c, E_SIL):
        for x in E_MULL:
            stroke(c, f"{x},215 {x},1450", "#c4bfc9", 2.6, a=0.6, cap="butt")
    # antennas
    stroke(c, "1592,98 1592,212", "#a8a4b0", 3, cap="butt")
    stroke(c, "1866,95 1866,157", "#a8a4b0", 3, cap="butt")


D_SIL = path("1210,1300! 1210,502! 1212,494 1222,486 1240,465 1256,450 1272,442 1286,437 1293,421! 1302,428 "
             "1316,438 1326,450 1334,441! 1342,455 1348,470 1352,488! 1365,470 1376,456 1386,447! 1396,452 "
             "1420,460 1442,466 1462,470 1478,462! 1490,470 1505,484 1518,502 1532,516! 1532,1300!")
D_ROOF = path("1205,400! 1540,400! 1540,524! 1520,516 1500,508 1450,500 1400,494 1352,494! 1340,500 1300,500 "
              "1250,500 1205,505!")
D_NOTCH = path("1328,452! 1336,444 1344,458 1350,476 1352,496! 1330,497!")
D_BAND = path("1352,494! 1400,494 1450,500 1500,508 1528,520! 1528,532! 1500,519 1450,511 1400,506 1352,506!")
D_STRIPS = [path("1210,500! 1245,490! 1246,1300! 1210,1300!"),
            path("1268,488! 1283,488! 1282,1000 1280,1300! 1266,1300! 1268,1000!"),
            path("1313,494! 1328,496! 1328,1000! 1326,1200! 1311,1200! 1312,1000!")]
D_DOTS = [
    (517, "1340-1395 1420-1470 1490-1510"), (528, "1345-1370"), (543, "1335-1365 1400-1420"),
    (556, "1335-1395"), (566, "1455-1485"), (578, "1425-1445 1466-1474 1488-1496"), (597, "1440-1455 1475-1480"), (620, "1336-1395"),
    (635, "1490-1520"), (642, "1336-1395"), (670, "1350-1510"), (700, "1355-1405"), (715, "1440-1450"),
    (732, "1450-1490"), (752, "1345-1352"), (780, "1335-1345 1415-1425"), (805, "1438-1446"),
    (830, "1460-1468"), (880, "1340-1345 1355-1360 1440-1500"), (905, "1372-1378"), (925, "1375-1445"),
    (945, "1373-1385 1435-1460"), (965, "1430-1460"), (990, "1338-1344 1418-1424"), (1032, "1335-1395"),
    (1050, "1335-1405 1438-1444"), (1075, "1340-1390"), (1092, "1350-1385"), (1105, "1428-1434 1458-1464"),
    (1135, "1405-1460"),
]


def draw_D(c):
    fill(c, D_SIL, BLACK)
    bb = rect(1200, 400, 340, 1000)
    with clip(c, D_SIL), poster(c, 1.0, 1.6, 0.5):
        fill(c, bb, "#0c0b10")
        # crown: white lumps with grey inner marks (tones before the poster curve)
        fill(c, D_ROOF, "#c4c0c8")
        blotch(c, D_ROOF, "#8a8690", 0.06, 0.08, 63, bias=-0.15, gain=4.0, a=0.8)
        for sp, w in (("1228,488 1240,470 1258,458 1278,456", 4), ("1262,494 1270,476 1290,466 1306,470", 4),
                      ("1300,488 1310,470 1322,462", 3), ("1400,472 1450,478", 4), ("1430,486 1470,490", 3),
                      ("1380,465 1396,458 1410,466", 3)):
            stroke(c, sp, "#5e5a66", w)
        fill(c, D_NOTCH, "#3a2834")
        fill(c, D_BAND, "#2a1822")
        fill(c, ellipse(1500, 500, 8, 6), "#5a1830")
        for s_ in D_STRIPS:
            fill(c, s_, "#bcb8c2")
        blotch(c, rect(1205, 490, 130, 900), "#08080c", 0.08, 0.03, 64, bias=-0.7, gain=6.0)
        # storey ticks on the strips and beside the white pilaster
        ticks = [(514 + 20.2 * k, "1215-1224 1232-1241") for k in range(40)]
        eroded_rows(c, ticks, 7, DARK, bb, 60, wob=1.0, keep=0.8, fat=1.5, fat_keep=0.25)
        ticks = [(514 + 20.2 * k, "1329-1360") for k in range(34)]
        eroded_rows(c, ticks, 7, "#c8c4cc", bb, 61, wob=2.0, keep=0.85, fat=1.4, fat_keep=0.3)
        ticks = [(514 + 20.2 * k, "1362-1394") for k in range(34)]
        eroded_rows(c, ticks, 7, "#c8c4cc", bb, 65, wob=3.0, keep=0.4, fat=1.3, fat_keep=0.15)
        eroded_rows(c, D_DOTS, 8, "#d0ccd4", bb, 62, gap=6, mull=list(range(1340, 1530, 12)), wob=1.5, keep=0.92,
                    fat=1.3, fat_keep=0.2)
        top = [(514, "1372-1392 1410-1445 1452-1482 1492-1520"), (534, "1368-1398 1412-1440 1455-1470 1486-1522"),
               (554, "1370-1396 1420-1450 1462-1500"), (574, "1372-1392 1408-1428 1470-1512"),
               (594, "1370-1390 1440-1466 1490-1524"), (655, "1370-1400 1420-1500"), (675, "1372-1392 1440-1520"),
               (938, "1380-1400 1412-1450 1462-1496"), (958, "1376-1396 1420-1440 1470-1500"),
               (978, "1380-1400 1440-1486")]
        eroded_rows(c, top, 7, "#d4d0d8", bb, 66, wob=1.5, keep=0.9, fat=1.3, fat_keep=0.2)
    _break(c, inter(D_SIL, rect(1330, 520, 210, 800)), 206, "#0c0b10", "#c8c4cc", k=0.6, bands=0, tint=0)


# ------------------------------------------------------------------------------------------------ tower C
# the tall centre tower, x 760..1214: left face (light, dark cells on rows that flatten downwards), a narrow
# chamfered front face, a black right face with light cells; everything turns black below P ~1000.
C_SIL = path("760,1623! 760,236! 764,226! 856,186! 856,150! 900,141! 935,99! 1042,99! 1052,126! 1068,140! "
             "1080,138! 1086,160! 1124,178! 1124,200! 1214,241! 1214,1623!")
C_LEFT = path("760,236! 764,226! 903,166! 905,1660! 760,1660!")
C_FRONT = path("903,166! 1040,166! 1040,1660! 905,1660!")
C_RIGHT = path("1040,166! 1086,160! 1124,178! 1124,200! 1214,241! 1214,1660! 1040,1660!")
C_TOP = path("856,186! 856,150! 900,141! 935,99! 1042,99! 1052,126! 1068,140! 1080,138! 1086,160! 1124,178! "
             "1124,200! 1040,172! 903,170!")
C_LROWS = [(190, "815-900"), (212, "795-900"), (250, "775-900"), (292, "835-900"), (335, "790-870"),
           (352, "770-900"), (437, "770-900"), (490, "770-900"), (512, "770-900"), (540, "770-900"),
           (578, "775-900"), (600, "790-900"), (622, "770-880"), (700, "800-885"), (725, "770-860"),
           (746, "770-885"), (785, "770-885"), (820, "762-900"),
           (862, "762-900"), (898, "770-890"), (921, "762-900"), (944, "762-900"), (975, "762-900"),
           (998, "762-900")]


def _c_left_slope(y):
    return rows_slope(y, [(190, -0.42), (500, -0.33), (650, -0.12), (800, -0.05), (1300, 0.08)])


def _c_right_tone(u, v, rg):
    """colour of a blob window on C's right face (u across 0..1 from the front corner, v down the quad)."""
    y = 170 + v * 1490
    x = 1042 + u * 170
    # lit patch of pale cells up to the right (2300: x 1100..1200, y 200..430)
    lit = math.exp(-((x - 1150) / 75.0) ** 2 - ((y - 300) / 140.0) ** 2)
    if y < 440:
        if rg.random() < 0.1:
            return None
        return mix("#2a2830", "#d8d4dc", min(1.0, 0.35 + lit * 0.8 + rg.uniform(-0.15, 0.15)))
    # lower: dim grey cells, paler near the front corner (2300: x 1040..1100, y 560..1000)
    if rg.random() < 0.1 + 0.25 * clamp((y - 900) / 300.0, 0, 1):
        return None
    k = 0.25 + 0.3 * clamp((1110 - x) / 70.0, 0, 1) + rg.uniform(-0.1, 0.1)
    return mix("#121116", "#7a7682", clamp(k + 0.15, 0, 1))


def draw_C(c):
    fill(c, C_SIL, LIGHT)
    lb = rect(755, 150, 155, 1520)
    fb = rect(900, 150, 145, 1520)
    with clip(c, C_SIL):
        with clip(c, C_LEFT), poster(c, 1.0, 1.6, 0.5):
            fill(c, lb, shader=lin((0, 200), (0, 1000), ["#b6b2bc", "#b8b4be", "#bcb8c2"]))
            # fine grey vertical streaks on a white face (2230 / 2300)
            blotch(c, lb, "#8e8a96", 0.3, 0.004, 74, bias=kb(0.25), gain=5.0, a=0.55)
            cell_rows(c, [r for r in C_LROWS if r[0] < 830], _c_left_slope, 900, 70, band_h=17, band_col="#d2ced6",
                      cell_col=DARK, pitch=12.5, cw=8, ch=11, keep=0.85, band_keep=0.95)
            cell_rows(c, [r for r in C_LROWS if r[0] >= 830], _c_left_slope, 900, 75, band_h=12, band_col="#c2bec8",
                      cell_col=DARK, pitch=16, cw=12, ch=13, keep=0.85, band_keep=0.8)
            with clip(c, rect(755, 840, 155, 900)):
                blotch(c, lb, "#18161d", 0.045, 0.06, 76, bias=kb(0.2), gain=6.0)
            fill(c, rect(760, 230, 13, 1400), "#c8c4cc")
        # ---- front face: white pilasters, broken dark mullion streaks, faint storey lines, a dark grey band
        # (x 905..940) from P ~545 down
        with clip(c, C_FRONT), poster(c, 0.8, 1.6, 0.5):
            fill(c, fb, "#bcb8c0")
            for y in range(176, 1660, 12):
                stroke(c, f"903,{y} 1040,{y}", "#a29ea8", 1.6, a=0.6)
            blotch(c, fb, "#8e8a94", 0.25, 0.005, 77, bias=-0.15, gain=3.0, a=0.5)
            fill(c, path("903,560 912,548 925,552 940,540! 940,1660! 903,1660!"), "#8a8692")
            for x, w, sd in ((948, 5, 1), (987, 5, 2), (1028, 5, 3), (918, 3, 4)):
                with layer(c):
                    stroke(c, f"{x},182 {x},1660", "#3a3842", w, cap="butt")
                    mask_noise(c, fb, 0.5, 0.03, 78 + sd, bias=0.5, gain=6.0)
            fill(c, rect(958, 182, 22, 1480), "#c6c2ca", a=0.6)
        fill(c, C_TOP, "#ddd9e1")
        fill(c, rect(950, 168, 60, 32, 6), BLACK)
        # ---- right face: black, blob windows on a perspective grid (pale lit patch near the top)
        with clip(c, C_RIGHT), poster(c, 0.9, 1.5, 0.5):
            fill(c, C_RIGHT, BLACK)
            blotch(c, C_RIGHT, "#2a2830", 0.3, 0.012, 79, bias=kb(0.3), gain=3.0, a=0.4)
            grid_cells(c, [(1042, 170), (1212, 243), (1212, 1652), (1042, 1660)], 9, 70, _c_right_tone, 71,
                       fx=0.66, fy=0.6, jit=0.1, wob=0.25)
        _break(c, inter(C_LEFT, rect(772, 150, 140, 1520)), 204, "#bcb8c2", DARK, k=1.0, bands=3, slope=-0.12)
        _break(c, C_RIGHT, 205, "#0c0b10", "#8a8692", k=0.8, bands=0, tint=0)
        stroke(c, "1205,240 1205,1000", "#c9c4cd", 12, cap="butt")
        slot_rows(c, [(y, "1199-1211") for y in range(250, 1000, 18)], 5, DARK, seed=72)


# ------------------------------------------------------------------------------------------------ left cluster
# L0: tall pale tower cut by the left frame edge (x 0..165), thin grey storey lines that tilt more and more
# (rising to the right) lower down.  A, B, B2: lower white towers with dark cells; the crowned tower behind B2.
def _l0_slope(y):
    return rows_slope(y, [(0, 0.0), (900, -0.12), (1300, -0.42), (1900, -0.5)])


A_SIL = path("166,1690! 166,764! 244,762! 244,1690!")
DCOL1 = path("244,762! 292,764! 292,1450! 244,1450!")
B_SIL = path("292,1640! 292,774! 398,772! 400,742! 442,740! 446,1640!")
DCOL2 = path("446,772! 494,770! 496,1300! 446,1300!")
B2_SIL = path("494,1300! 494,737! 520,737! 520,714! 685,712! 692,1155! 567,1158! 565,1210! 494,1210!")
CROWN = path("518,592! 553,553! 685,548! 692,560! 712,610! 700,622! 700,712! 525,712! 525,612!")
SMALLR = path("692,1155! 692,790! 720,782! 760,790! 768,1150!")
B_ROWS = [(821, "310-327 344-362"), (850, "300-443"), (877, "300-410 423-437"), (903, "330-390"), (925, "300-443"),
          (953, "303-443"), (980, "303-443"), (1001, "303-443"), (1033, "310-403"), (1053, "330-363"),
          (1082, "303-443"), (1109, "310-443"), (1132, "303-430"), (1152, "303-443"), (1179, "320-440"),
          (1205, "303-443"), (1219, "310-430"), (1245, "303-443"), (1270, "303-443"), (1295, "310-440")]
B_MULL = [300 + 17.5 * k for k in range(1, 9)]


def _b_slope(y):
    return rows_slope(y, [(820, 0.0), (1000, -0.07), (1150, -0.13), (1300, -0.16)])


B2_ROWS = [(y, "503-574" + (" 585-615 620-656" if y < 810 else "")) for y in
           (761, 775, 790, 808, 832, 847, 861, 885, 901, 920, 937, 952, 965, 981, 995, 1017, 1032, 1045, 1062, 1077,
            1092, 1105, 1122, 1139, 1155, 1172, 1185)]
# the right-hand group of B2 (another face): short dashes on rows that rise to the right (2300)
B2_RROWS = [(y, "590-655") for y in (828, 842, 858, 872, 890, 905, 925, 945, 968, 990, 1012, 1035, 1058, 1080)]


def draw_left(c):
    bb = rect(0, -300, 780, 2300)
    # L0
    with clip(c, rect(0, -300, 166, 2300)), poster(c, 0.9, 1.6, 0.5):
        fill(c, bb, "#b8b4bd")
        blotch(c, bb, "#9894a0", 0.2, 0.006, 88, bias=-0.3, gain=3.0, a=0.5)
        lines = [(16 + 25.0 * k, "0-78 84-166") for k in range(-13, 77)]      # ~40 lines per 1000 px (2300)
        eroded_rows(c, lines, 5, "#77737f", bb, 80, slope=_l0_slope, xref=80, wob=0.4, keep=0.8, fat=1.5,
                    fat_keep=0.2, nfx=0.06, nfy=0.05)
        stroke(c, "80,-300 80,1920", "#c8c4cc", 4, cap="butt")
        stroke(c, "163,-300 163,1920", "#8a8692", 4, cap="butt")
    with clip(c, rect(166, 530, 614, 1500)), poster(c, 1.0, 1.6, 0.5):
        # A: pale, a few dark dots
        fill(c, A_SIL, "#96929c")
        with clip(c, A_SIL):
            blotch(c, A_SIL, "#8e8a96", 0.1, 0.01, 89, bias=-0.4, gain=3.0, a=0.6)
            for x, y in ((175, 832), (207, 941), (229, 1053), (210, 1171), (190, 1300), (222, 1420)):
                fill(c, rect(x - 5, y - 6, 10, 12, 3), "#2a2832")
            fill(c, path("213,764! 236,764! 238,776! 216,778!"), "#55525c")
        fill(c, DCOL1, "#121118")
        fill(c, rect(259, 770, 15, 840), "#c2bec8")
        eroded_rows(c, [(y, "258-275") for y in range(778, 1590, 20)], 8, "#121118", bb, 82, keep=0.8, fat=1.4,
                    fat_keep=0.3)
        # B
        fill(c, B_SIL, "#bcb8c1")
        with clip(c, B_SIL):
            blotch(c, B_SIL, "#9a96a2", 0.12, 0.012, 90, bias=-0.2, gain=3.0, a=0.5)
            eroded_rows(c, B_ROWS, 11, DARK, bb, 83, mull=B_MULL, gap=5, slope=_b_slope, xref=300, wob=2.0,
                        keep=0.92, fat=1.25, fat_keep=0.3)
            fill(c, rect(398, 740, 44, 34), "#aaa6b0")
        fill(c, DCOL2, "#0e0d13")
        fill(c, rect(463, 778, 14, 530), "#c2bec8")
        eroded_rows(c, [(y, "462-478") for y in range(786, 1300, 20)], 9, "#0e0d13", bb, 94, keep=0.8, fat=1.4,
                    fat_keep=0.3)
        fill(c, CROWN, "#6e6c76")
        with clip(c, CROWN):
            blotch(c, CROWN, "#55525c", 0.08, 0.05, 91, bias=-0.2, gain=4.0, a=0.6)
            fill(c, path("520,593! 577,553! 683,550! 713,620! 700,622! 640,612 580,606 530,604!"), "#6a6872")
            fill(c, path("548,586! 580,566! 680,564! 700,600! 640,596 590,592!"), "#4c4a54")
            fill(c, path("528,598! 600,588 660,592 708,612! 704,624! 650,614 590,610 532,608!"), "#d2ced8")
            fill(c, path("615,596! 628,606! 604,606!"), "#2a2932")
            for x0, x1 in ((520, 560), (566, 602), (606, 642), (648, 674)):
                fill(c, rect(x0, 660, x1 - x0, 24, 9), "#c8c4ce")
                fill(c, ellipse((x0 + x1) / 2, 672, (x1 - x0) * 0.25, 6), "#2b2933")
            fill(c, rect(676, 622, 26, 92), "#c2bec8")
            slot_rows(c, [(y, "681-697") for y in (640, 655, 670, 685, 700)], 7, "#2b2933", seed=84, wob=1.5)
        stroke(c, path("518,592! 553,553! 685,548! 692,560! 712,610!", closed=False), "#d2ced8", 6)
        # B2: small blob windows on a 19 px column pitch, a dark ladder at x ~681
        fill(c, B2_SIL, "#bcb8c1")
        with clip(c, B2_SIL):
            blotch(c, B2_SIL, "#9a96a2", 0.12, 0.012, 92, bias=-0.2, gain=3.0, a=0.5)
            eroded_rows(c, B2_ROWS, 10, DARK, bb, 85, mull=list(range(512, 680, 19)), gap=8, wob=2.5, keep=0.85,
                        fat=1.4, fat_keep=0.3)
            eroded_rows(c, B2_RROWS, 6, "#3a3842", bb, 93, mull=[606, 622, 638], gap=6, slope=-0.25, xref=590,
                        wob=2.0, keep=0.7, fat=1.3, fat_keep=0.2)
            # the ladder of slanted dark ticks down the right edge (every ~15 px from the crown tower to P ~1065)
            for k in range(30):
                yy = 632 + 15.0 * k
                fill(c, path(f"677,{yy + 4}! 688,{yy - 3}! 689,{yy + 4}! 678,{yy + 10}!"), DARK)
        fill(c, SMALLR, "#b0acb6")
        with clip(c, SMALLR):
            eroded_rows(c, [(y, "700-712 724-740 748-758") for y in range(800, 1300, 18)], 7, "#3a3842", bb, 87,
                        keep=0.7, fat=1.4, fat_keep=0.25)
    _break(c, rect(0, -300, 160, 2300), 201, "#b8b4bd", "#77737f", k=0.35, bands=0, tint=0.1)
    _break(c, B_SIL, 202, "#bcb8c1", DARK, k=1.0, bands=2)
    _break(c, B2_SIL, 203, "#bcb8c1", DARK, k=1.0, bands=2)


# ------------------------------------------------------------------------------------------------ moon (scene 1)
# the lower edge of a mottled yellow-green moon above tower C, seen from ~2298 (bottom ~P 25 at x 975;
# chord widths read on 2305 and 2318)
MOON1 = circle(975, -235, 260)


def draw_moon1(c):
    fill(c, circle(975, -235, 266), "#d8de7a", a=0.6, blur=6)
    fill(c, MOON1, "#b4ba68")
    with clip(c, MOON1):
        for i in range(260):
            rg = rng_for("m1", i)
            x = 715 + rg.random() * 520
            y = -200 + rg.random() * 230
            r = 4 + rg.random() * 13
            fill(c, ellipse(x, y, r, r * 0.6, rg.random() * 180), "#4f5a22" if rg.random() < 0.5 else "#e9ebb4",
                 a=0.7, blur=1.5)
        stroke(c, circle(975, -235, 258), "#8c9248", 6, closed=True, a=0.6)
    # tower C's mast and roof dishes
    fill(c, ellipse(987, 54, 6, 8), "#2b2a33")
    fill(c, rect(985, 60, 3, 40), "#55535e")
    fill(c, ellipse(926, 103, 7, 6), "#2b2a33")
    fill(c, ellipse(1033, 101, 7, 6), "#2b2a33")


# aircraft warning lights (pink/red glows) read on 2300
LIGHTS = [(760, 232, 1.0), (1213, 242, 1.0), (905, 152, 0.7), (1046, 156, 0.7), (1298, 420, 0.8), (1336, 442, 0.6),
          (1512, 500, 0.8), (553, 553, 0.8), (684, 549, 0.8), (518, 592, 0.8), (710, 610, 0.8), (400, 738, 0.7),
          (1395, 445, 0.5)]


def draw_lights(c):
    for x, y, k in LIGHTS:
        fill(c, circle(x, y, 16 * k), "#ff3c78", a=0.45, blur=9)
        fill(c, circle(x, y, 4.5 * k), "#ff6a95")


def draw_towers(c):
    draw_moon1(c)
    draw_left(c)
    draw_C(c)
    draw_D(c)
    draw_E(c)
    draw_lights(c)


def skyline():
    """union of everything that is building or street (no sky), for the photo-grain overlay"""
    u = rect(0, -300, 166, 2300)
    for sh in (A_SIL, DCOL1, B_SIL, DCOL2, B2_SIL, CROWN, SMALLR, C_SIL, D_SIL, E_SIL, rect(0, 1150, 1920, 780)):
        u = union(u, sh)
    return u
