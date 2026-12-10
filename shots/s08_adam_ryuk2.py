"""lumps and roots in the dark mass, the darkness that swallows the right of the ruff. Frame-400 pixels."""
import math

from dn import *
import numpy as np
import skia

from .s08_adam_base import *
from .s08_adam_wc import pencil, pencils, bloom, pool, scumble
from .s08_adam_ryuk import FACE, PAD, RUFF4, BROWN

FH = 400
KH = dict(F=FH)
BK = "#0e0b14"


def ryuk_head2(c):
    """Construction: tall skull seen three-quarter from the left.  Two pale forehead bands with a dark lock between
    them, the big red eye under the left band, the cheekbone below it, the nose ridge running down-left from the
    eye and turning under, the mouth gap with the tooth edge, the ear with its slit, and the two bright bone
    plates (jaw plate running down-left from the ear, a second plate under it at the neck)."""
    fill(c, FACE, shader=lin(A(1488, 90, FH), A(1590, 210, FH), ["#4a4854", "#3e3c48", "#2e2c38", "#201e28"]), blur=1.4)
    with clip(c, FACE):
        wash(c, "1500,82 1506,78 1512,84 1514,100 1512,114 1503,112 1500,98", "#666672", a=0.85, blur=2.5, **KH)
        wash(c, "1502,84 1507,82 1510,92 1509,104 1504,102", "#8a8a94", a=0.5, blur=1.6, **KH)
        wash(c, "1537,82 1546,78 1553,86 1553,104 1548,114 1540,110 1537,96", "#4e4c66", a=0.75, blur=3, **KH)
        wash(c, "1516,80 1530,76 1534,96 1532,116 1520,116 1516,100", "#0c0a12", a=0.85, blur=3, **KH)
        wash(c, "1556,84 1574,96 1588,118 1594,140 1580,128 1566,108 1554,98", "#0c0a14", a=0.85, blur=4, **KH)
        wash(c, "1494,108 1506,104 1516,110 1516,134 1503,138 1493,130", "#0c0812", a=0.95, blur=2, **KH)     # eye socket
        # cheekbone, nose ridge, the shadow side of the nose
        wash(c, "1514,134 1524,130 1536,134 1540,144 1534,152 1522,154 1514,146", "#70707a", a=0.9, blur=3.5, **KH)
        wash(c, "1519,138 1528,136 1533,143 1526,149 1519,146", "#94949c", a=0.6, blur=1.5, **KH)
        L(c, "1498,138 1495,153 1498,163 1508,167 1515,168 1518,177", 4.5, "#7c7c86", a=0.85, blur=0.8, w0=0.5, w1=0.3, **KH)
        wash(c, "1502,140 1512,148 1514,162 1506,162 1500,152", "#1a1822", a=0.7, blur=2, **KH)
        wash(c, "1520,158 1540,158 1552,174 1548,196 1536,190 1524,176", "#15121c", a=0.85, blur=3, **KH)    # hollow cheek
        # ear with its slit; the jaw plate and the plate under it (the brightest things in the head)
        wash(c, "1565,134 1578,130 1592,138 1596,152 1588,162 1574,158 1566,148", "#5e5876", a=0.8, blur=2.5, **KH)
        wash(c, "1570,138 1576,140 1577,152 1572,154", "#0c0812", a=0.9, blur=1.0, **KH)
        wash(c, "1570,158 1576,162 1574,172 1568,182 1560,190 1556,186 1560,176 1565,166", "#7e7e92", a=0.9, blur=2.0, **KH)
        wash(c, "1569,163 1573,166 1570,174 1565,181 1562,180 1565,172", "#a4a4b8", a=0.6, blur=1.4, **KH)
        wash(c, "1549,204 1560,200 1572,206 1574,222 1568,236 1556,236 1548,224", "#74748a", a=0.85, blur=2.5, **KH)
        wash(c, "1551,210 1560,208 1564,218 1558,226 1551,220", "#9c9cb0", a=0.55, blur=1.8, **KH)
        # mouth: dark gap, the edge of the upper teeth with the gaps between them
        wash(c, "1500,172 1516,176 1532,182 1544,190 1536,198 1518,194 1502,184", "#0a070e", a=0.92, blur=1.5, **KH)
        L(c, "1499,171 1508,174 1520,177.6 1532,182 1542,187", 2.0, "#8e8e9a", a=0.8, **KH)
        for x_, y_ in ((1504, 173), (1510, 175), (1516, 177), (1522, 179), (1528, 181.4), (1534, 184)):
            L(c, "%g,%g %g,%g" % (x_, y_ - 0.6, x_ - 1.4, y_ + 4.0), 0.8, "#1c1822", a=0.85, **KH)
        wash(c, "1508,188 1524,192 1536,196 1530,200 1514,196", "#50505c", a=0.7, blur=1.6, **KH)
        bloom(c, FACE, "rface", ["#0e0c16", "#4a4a58", "#2a2836"], 16, size=(3, 8), a=(0.12, 0.3), blur=2.0)
    pencil(c, "1487,106 1496,102 1506,102 1516,108", 2.0, "#141019", a=0.9, **KH)                              # brow line
    pencil(c, "1518,112 1524,126 1522,140", 1.1, "#1e1c26", a=0.7, **KH)
    pencil(c, "1560,190 1566,182 1572,172 1575,163", 1.2, BK, a=0.7, **KH)
    pencil(c, "1548,224 1549,206 1560,200 1572,206", 1.2, BK, a=0.6, **KH)
    # the eye: a tall red glow with a hot core
    with glow_layer(c, 3.4, a=0.9):
        fill(c, ellipse(*A(1506, 123, FH), D(5.5, FH), D(10, FH), 0), "#e01838")
    fill(c, ellipse(*A(1506, 123, FH), D(3.6, FH), D(8.4, FH), 0), "#f4324e", blur=0.9)
    fill(c, ellipse(*A(1505.6, 120, FH), D(1.8, FH), D(3.4, FH), 0), "#ff8a96", a=0.8, blur=0.6)
    # the pale pad on the shoulder (in the shade)
    fill(c, PAD, shader=lin(A(1616, 200, FH), A(1670, 240, FH), ["#6a6272", "#544c62", "#3c364a"]), blur=2.2)
    wash(c, "1624,204 1644,198 1660,206 1656,222 1638,228 1624,220", "#7a7084", a=0.45, blur=3.5, **KH)
    pool(c, PAD, "#2a2434", w=4, a=0.5, blur=1.6)
    # hair locks over the brow and temple, then the contour: brow to nose, snout, chin; jaw
    for s_, w_ in (("1540,58 1548,84 1552,106", 5), ("1562,68 1574,96 1580,124", 5), ("1586,94 1594,124 1596,152", 4),
                   ("1520,56 1524,74 1522,90", 4), ("1500,58 1502,70 1498,80", 3), ("1528,60 1530,84 1526,104", 3.5)):
        L(c, s_, w_, "#0c0a14", a=0.92, w0=1.0, w1=0.0, peak=0.1, **KH)
    pencil(c, "1487,73,0.8 1485,93,1.3 1488,120,1.4 1495,140,1.3 1492,157,1.3 1500,173,1.2 1513,187,1.2 1533,193,1.2 "
              "1543,193,1.0", None, BK, a=0.85, restate=0.3, **KH)
    pencil(c, "1543,193 1550,213 1560,233 1580,237 1593,220 1597,180 1593,140", 1.2, BK, a=0.7, **KH)
    # the top feathers of the ruff under the chin: pale lilac bands
    for s_, a_ in (("1470,205 1490,201 1510,202 1528,206", 0.5), ("1470,214 1492,210 1512,212 1530,218", 0.45),
                   ("1472,224 1494,221 1514,223 1530,228", 0.4)):
        L(c, s_, 5.0, "#a898b4", a=a_, blur=1.2, w0=0.3, w1=0.3, **KH)
        pencil(c, s_, 0.9, "#2a2234", a=0.5, **KH)


def ryuk_marks(c):
    """Over ruff and mass: the right half of the ruff and everything behind it sinks into near-black; rounded lumps
    with a lit top in the brown mass (typed), roots that cross them."""
    wash(c, "1600,215 1700,215 1800,240 1820,330 1800,430 1740,460 1660,440 1620,400 1596,320", "#120e18", a=0.6, blur=24, **KH)
    wash(c, "1700,-40 1960,-40 1960,420 1860,380 1780,300 1720,200", "#08060a", a=0.6, blur=40, **KH)
    with clip(c, BROWN):
        for i, (s_, top) in enumerate((
                ("1778,300 1790,276 1816,266 1840,274 1854,300 1852,340 1836,366 1808,372 1784,352", "1790,282 1814,272 1838,280 1830,300 1804,300"),
                ("1866,220 1882,198 1904,192 1920,206 1922,250 1908,280 1884,284 1868,262", "1878,204 1900,198 1914,210 1902,226 1882,224"),
                ("1720,470 1744,450 1776,452 1796,476 1794,516 1770,540 1738,536 1720,510", "1734,458 1760,454 1784,468 1770,484 1742,482"),
                ("1810,560 1838,544 1866,552 1880,584 1870,620 1840,632 1814,612", "1822,552 1846,548 1868,562 1850,576 1828,572"),
                ("1690,640 1716,622 1744,630 1756,660 1746,696 1716,706 1692,684", "1700,630 1722,626 1744,638 1730,652 1706,650"))):
            p = P(s_, FH)
            fill(c, p, "#2a2622", a=0.4, blur=9.0)
            pool(c, p, "#080606", w=14, a=0.35, blur=7.0)
            wash(c, top, "#4e473f", a=0.32, blur=9, **KH)
        # the whole mass is close to black; only the lumps and a few roots lift out of it
        c.drawPaint(paint("#100d0c", 0.22))
    pencils(c, [("1640,470 1680,452 1720,448 1760,430 1800,424", 3.0, 0.7), ("1700,520 1750,548 1800,552 1850,540", 2.6, 0.6),
                ("1660,600 1700,596 1740,612 1790,650 1830,700", 2.6, 0.6), ("1720,448 1716,420 1730,392", 1.8, 0.5),
                ("1760,430 1784,410 1812,404", 1.8, 0.5), ("1750,548 1744,580 1752,610", 1.8, 0.5),
                ("1620,700 1660,720 1700,760 1730,820", 2.4, 0.55), ("1800,424 1840,420 1880,400", 2.0, 0.5)], 2.2, "#0a0807", **KH)
    pencils(c, [("1642,468 1680,450 1718,446", 1.0, 0.4), ("1702,518 1750,545 1798,549", 1.0, 0.35)], 1.0, "#6a6258", **KH)


# the lower hand: fingers that end in long claws (root -> tip), widths in frame-400 px
CLAWS = (("1433,611,12 1414,614,11 1392,623,9 1377,642,6 1364,667,3 1361,673,0.5", 0),
         ("1449,648,13 1424,664,12 1402,686,9 1383,707,5 1371,723,0.5", 1),
         ("1464,661,18 1442,673,17 1421,695,14 1408,717,10 1403,739,6 1408,754,0.5", 2),
         ("1471,664,14 1461,689,13 1455,711,10 1458,732,6 1464,745,0.5", 3),
         ("1549,701,15 1533,720,14 1524,745,10 1521,770,5 1518,786,0.5", 4),
         ("1561,714,12 1555,739,10 1558,761,6 1561,773,0.5", 5),
         ("1546,795,7 1549,807,8 1568,811,7 1589,804,3", 6))
HAND_BACK = P("1399,607 1433,604 1471,595 1505,582 1549,576 1600,578 1650,596 1680,640 1684,700 1660,744 1620,760 1580,740 "
              "1561,714 1549,701 1510,690 1471,664 1449,648 1433,611", FH)


def ryuk_claws2(c):
    """The dark hand under the arm (brown-black, a few lumpy lights, feathers hanging from it) with seven long
    curved claws over the fan."""
    wash(c, "1440,572 1560,562 1660,600 1700,700 1660,800 1570,800 1500,740 1450,680 1410,640", "#1c1616", a=0.3, blur=14, **KH)
    fill(c, HAND_BACK, shader=lin(A(1410, 610, FH), A(1680, 720, FH), ["#56504a", "#46403a", "#34302c", "#221e1c"]), blur=5.0)
    with clip(c, HAND_BACK):
        for s_, a_ in (("1590,592 1606,588 1616,600 1608,612 1594,608", 0.5), ("1500,600 1530,592 1552,604 1540,622 1512,620", 0.3),
                       ("1576,730 1590,726 1598,740 1588,750 1578,744", 0.45), ("1450,620 1476,612 1492,626 1478,640 1456,636", 0.3)):
            wash(c, s_, "#77726a", a=a_, blur=4, **KH)
        bloom(c, HAND_BACK, "claw-b", ["#1c1818", "#5a554e", "#141010", "#46413c"], 40, size=(6, 18), a=(0.12, 0.3), blur=4, F=FH)
    # ragged feathers that hang from the hand between the fingers
    scumble(c, P("1420,600 1560,580 1680,640 1680,740 1600,790 1500,740 1440,680", FH), "claw-f", 112, 90,
            ["#15110f", "#2a2420", "#3a3430"], a=0.8, length=(18, 46), width=(1.2, 3.2), jitter=22, bend=(-0.2, 0.2),
            clip_to=P("1340,560 1720,560 1720,840 1340,840", FH))
    for s_, i in CLAWS:
        P_, C, E = K(s_, FH)                                   # K() already scaled the widths to art px
        E = E * 0.66
        ink_path(c, stroke_path((P_, C, (E + 2.2) * LW)), "#120e0c", 0.95)
        ink_path(c, stroke_path((P_, C, E * LW * 0.84)), ["#46413b", "#4e4942", "#3e3934"][i % 3], 0.95, blur=0.6)
        # a pale light down the upper side, a dark crease near the root
        Q = P_.copy()
        Q[:, 1] -= E * 0.2
        pencil(c, (Q[1:-1], C[1:-1], None), 1.1, "#7a756c", a=0.4, wob=0.3)
        pencil(c, (P_[:3] + np.array([2.0, 3.0]), C[:3], None), 1.2, "#0e0b0a", a=0.6, wob=0.3)
    # the tail-like arc below (frame 400)
    L(c, "1465,845 1480,870 1510,889 1560,898 1610,893 1642,880", 8, "#2e211c", a=0.95, F=FH, w0=0.6, w1=0.8)
    pencil(c, "1470,848 1486,869 1512,884 1560,892 1606,888", 2.0, "#7a6a5c", a=0.6, **KH)
