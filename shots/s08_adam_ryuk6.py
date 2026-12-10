"""Replaces ryuk_back and ryuk5_claws in LAYERS (ryuk6_back, ryuk6_roots). Why: side by side on a brightened view the old right third was a flat grey-brown curtain with generated leaf shapes (ryuk_back's BROWN mass with tongues) that covered the boards, a fuzzy grey ball with claws and one thin curved line. The painting has a gnarled near-black trunk of rounded forms with dim grey edges (a skull-like boulder in profile beside Ryuk's body, a tall hooded form with a pointed hollow above it, lobes to the right), a hand that reaches to the left out of it (a long wrist form whose end turns down into a finger, ragged fingers hanging from it, a second crosses it, and thick curved roots that hang over the boards of the lower fan, which go on under the mass. the frame named beside it. pick.py; frame and point stand beside them). Seeded procedures only: knobby width of a typed root, pencil tremor, bloom(), scumble() along a typed direction. Layers: ryuk6_back   (18 gnarled twigs, TWIGS, lie over the trunk's forms.)  Multiply darkness (the old wash over the fan's top right end is kept as it was; a shadow over the boards under the roots, right of x ~1530 only), the ground right of the fans (paper showed there: dark red-brown boards, typed), the boards in the gap between the two fans beside the mass, the night behind the figure, then the trunk: silhouette, typed lumps (lump()), pale ridges, dark creases. ryuk6_roots  the roots (root(): typed centre line with widths, dark edge, core, shaded side, grey light along one side, knobby width), the hand, the knots of light."""
import math

from dn import *
import numpy as np
import skia

from .s08_adam_base import *
from .s08_adam_wc import pencil, pencils, pool, bloom, scumble
from .s08_adam_ryuk4 import NIGHT

F4, FR, F2 = 454, 400, 420
K4, KR = dict(F=F4), dict(F=FR)
INK6 = "#15100e"                 # the mass's darkest line (picks 454: 1860,300 = #0e0e08; 1900,900 = #21100e)
SOFT6 = 1.1                      # layer blur in art px: the painting has no crisp lines in the mass
SOFT6H = 0.55                    # the hand keeps its outlines


def _frame(xy):
    d = np.gradient(xy, axis=0)
    ll = np.hypot(d[:, 0], d[:, 1]) + 1e-9
    tng = d / ll[:, None]
    nrm = np.stack([-tng[:, 1], tng[:, 0]], 1)
    seg = np.hypot(*np.diff(xy, axis=0).T)
    s = np.concatenate([[0.0], np.cumsum(seg)])
    return tng, nrm, s


def soft_line(c, spec, col_, a=0.5, blur=2.0, F=F4, wk=1.0):
    c.drawPath(stroke_path(K(spec, F), wk=wk, step=2.0), paint(col_, a, None, None, blur))


def lump(c, outline, stops, p0, p1, F=F4, blur=3.0, a=1.0, rim=0.35, rim_w=7.0):
    """One rounded form of the mass: typed outline, a gradient with picked stops from p0 to p1 (frame-F px), a soft
    dark pooled edge inside it."""
    p = P(outline, F)
    c.drawPath(p, paint(a=a, shader=lin(A(p0[0], p0[1], F), A(p1[0], p1[1], F), stops), blur=blur))
    if rim > 0:
        pool(c, p, INK6, w=rim_w, a=rim, blur=3.0)
    return p


def root(c, spec, core, lit, seed, F=F4, side=1.0, la=0.5, oa=0.6, sa=0.2, knob=0.2, dark=INK6, blur=0.5, lw=0.3, ow=1.6,
         lo=0.24, wk=1.0, hatch=0):
    """One root / finger / claw on a typed centre line with widths ("x,y,w", frame-F px, times wk): a dark edge, the
    core, a shaded side, a grey light along the other side (side = +1: the left side of a root that grows downwards;
    lo = how far the light sits from the centre line, 0 = on it).  The width swells and thins every ~14 px by a seeded
    +-knob (knots of the wood); hatch = number of short seeded pencil strokes along it (bark / fur)."""
    P_, C, E = K(spec, F)
    xy, u = spline_xy((P_, C, E), step=1.5)
    wid = np.interp(u, np.arange(len(E), dtype=float), E) * wk
    tng, nrm, s = _frame(xy)
    rg = rng_for("s08root6", seed)
    n = int(s[-1] / 14.0) + 3
    wid = wid * np.interp(s / 14.0, np.arange(n, dtype=float), rg.uniform(1.0 - knob, 1.0 + knob, n))
    nrm = nrm * side
    po = skia.Path()
    ribbon(po, xy, wid + ow)
    c.drawPath(po, paint(dark, oa, None, None, 0.9))
    pb = skia.Path()
    ribbon(pb, xy, wid)
    c.drawPath(pb, paint(core, 1.0, None, None, blur))
    c.save()
    c.clipPath(pb, skia.ClipOp.kIntersect, True)
    ps = skia.Path()
    ribbon(ps, xy - nrm * (wid * 0.3)[:, None], np.maximum(wid * 0.5, 0.5))
    c.drawPath(ps, paint(dark, sa, None, None, max(0.8, float(wid.max()) * 0.14)))
    pl = skia.Path()
    ribbon(pl, xy + nrm * (wid * lo)[:, None], np.maximum(wid * lw, 0.6))
    c.drawPath(pl, paint(lit, la, None, None, max(0.7, float(wid.max()) * 0.1)))
    for _ in range(hatch):
        i = int(rg.uniform(0.05, 0.8) * (len(xy) - 1))
        j = min(len(xy) - 1, i + int(rg.uniform(4, 12)))
        if j - i >= 3:
            off = (nrm[i:j + 1] * (wid[i:j + 1] * rg.uniform(-0.35, 0.35))[:, None])
            pencil_draw(c, xy[i:j + 1] + off, np.full(j + 1 - i, 0.7), rg, dark if rg.rand() < 0.6 else lit, 0.4, 0.3, 0.1)
    c.restore()
    pencil_draw(c, xy - nrm * (wid * 0.5)[:, None], np.full(len(xy), 1.1), rg, dark, oa, 0.4, 0.06)
    pencil_draw(c, xy + nrm * (wid * 0.5)[:, None], np.full(len(xy), 0.8), rg, dark, oa * 0.7, 0.4, 0.12)


# ----------------------------------------------------------------------------- the ground right of the fans (454 px)
# Paper showed right of x ~1690 (the fans end there).  The painting's boards go on under the mass to the right edge:
# dark red-brown, nearly upright; the paper shows in an L-shaped notch (1832..1854 from y 999, 1793..1854 from y 1049)
# and in a small one at 1709..1731 from y 1056.  Picks (454): 1760,1000 = #5f3e37, 1780,960 = #4e3e33, 1880,960 =
# #49302e, 1840,900 = #4d3632, 1740,900 = #504342, 1900,1000 = #614a3d, 1900,900 = #21100e, 1700,1000 = #483c3a.
GROUND = ("1680,440! 1960,440! 1960,1110! 1856,1110! 1856,999! 1831,999! 1831,1047! 1792,1050! 1792,1110! 1733,1110! "
          "1731,1058! 1709,1056! 1707,1110! 1680,1110!")
# (centre line with widths, colour): boards under the mass at the far right, their ends at the bottom
GBOARDS = (("1694,1110,15 1696,1000,15 1702,900,14 1712,800,13", "#58403a"), ("1720,1110,15 1722,1000,15 1730,900,14 1742,800,13", "#6a4a44"),
           ("1742,1100,15 1746,1000,15 1756,900,14 1768,800,13", "#5f3e37"), ("1764,1110,15 1768,1000,15 1780,900,14 1794,800,13", "#4e3e33"),
           ("1784,1110,14 1788,1000,14 1800,900,14 1816,800,13", "#553a33"), ("1866,1110,15 1868,1000,15 1876,900,14 1888,800,13", "#59402f"),
           ("1886,1110,15 1890,1000,15 1898,900,14 1910,800,13", "#5a443a"), ("1906,1110,15 1910,1000,15 1920,900,14 1932,800,13", "#614a3d"),
           ("1928,1110,15 1932,1000,15 1942,900,14 1954,800,13", "#553d32"), ("1808,1040,14 1812,950,14 1826,860,13", "#4a342f"),
           ("1840,990,15 1844,900,14 1856,800,13", "#553c36"))
# the boards seen in the gap between the two fans, beside the mass (paper showed there): picks 454:
# 1400,522 = #896c7b, 1420,548 = #90706f, 1474,498 = #82585b, 1462,528 = #553c39, 1440,500 = #634b52
GAP = "1380,470! 1520,440! 1530,560! 1380,570!"
GAPB = (("1396,528,9 1412,514,9 1428,502,8", "#96788a"), ("1404,544,13 1426,528,13 1448,512,12", "#90706f"),
        ("1412,562,13 1436,544,13 1458,528,12", "#967470"), ("1444,494,16 1456,486,16 1466,478,14", "#8e6c70"),
        ("1456,512,16 1474,498,16 1492,480,14", "#82585b"), ("1452,522,12 1466,520,12 1480,524,10", "#96706a"),
        ("1470,540,12 1488,524,12 1500,508,10", "#6a4a48"))

# ----------------------------------------------------------------------------- the trunk (454 px)
# the whole dark mass against the night (top), the boards (left) and the roots (below)
MASS = ("1738,188 1752,168 1770,152 1795,142 1830,136 1870,132 1960,126! 1960,950! 1900,948 1871,952 1815,962 1749,946 "
        "1730,930 1700,890 1680,870 1640,850 1610,830 1590,790 1582,750 1575,700 1556,690 1530,700 1500,706 1478,722 "
        "1470,700 1452,690 1420,690 1408,680 1420,656 1432,634 1436,620 1420,604 1408,584 1428,554 1446,538 1478,529 "
        "1494,516 1499,484 1472,470 1486,446 1494,432 1524,426 1560,416 1590,412 1606,408 1616,392 1615,378 1617,364 "
        "1623,350 1630,330 1640,320 1656,313 1676,308 1694,304 1700,300 1704,282 1708,265 1716,238 1726,210")
BOULDER = ("1694,304 1676,308 1656,313 1640,320 1630,330 1623,350 1617,364 1615,378 1618,392 1620,410 1619,422 1622,432 "
           "1626,442 1632,454 1636,463 1646,472 1664,476 1684,470 1698,462 1704,440 1702,410 1700,382 1696,374 1694,354 1696,330")
TALL = ("1700,300 1704,282 1708,265 1716,238 1726,210 1738,188 1752,168 1770,152 1795,142 1830,136 1870,132 1960,126! "
        "1960,480! 1900,470 1850,440 1800,420 1760,440 1735,452 1712,455 1706,430 1702,410 1700,382 1696,374 1694,354 1696,330")
HOLLOW = "1703,322 1708,316 1714,319 1718,330 1718,346 1714,358 1708,364 1703,358 1701,344 1701,332"
LOBE_A = "1755,470 1760,440 1775,415 1800,405 1830,410 1850,430 1858,470 1850,510 1830,540 1800,550 1775,530 1760,500"
LOBE_B = "1776,520 1800,505 1828,514 1850,544 1858,580 1850,614 1830,634 1800,632 1782,604 1774,560"
LOBE_C = "1700,514 1730,500 1770,506 1790,540 1794,580 1780,606 1750,616 1716,606 1700,588 1702,551"
LOBE_D = "1610,562 1636,551 1654,562 1658,588 1643,614 1620,620 1604,604 1602,580"
LOBE_E = "1806,648 1824,670 1832,699 1828,729 1810,750 1786,744 1776,712 1780,676"
LOBE_F = "1865,514 1884,551 1888,596 1880,640 1900,700 1960,720! 1960,500! 1900,490"
# (spec with widths, colour, alpha, blur): the dim pale edges and ridges of the forms
RIDGES = (
    # the tall form: its lit left rim (1704,285 = #38363b), the drip (1710,412 = #474540), the ochre-grey patch (1730,390 = #3d3937)
    ("1700,300,7 1704,282,9 1708,265,9 1716,238,8 1726,210,7 1738,188,5 1752,168,3", "#4c4a50", 0.95, 2.0),
    ("1708,398,3 1710,414,5 1712,426,3", "#4c4a45", 0.85, 1.3), ("1714,388,6 1730,386,10 1746,392,6", "#3d3937", 0.8, 2.6),
    ("1718,294,4 1724,320,7 1728,350,7 1730,374,5", "#2c292a", 0.8, 3.0),
    # the right lobes' dim lower-left rims (1780,500 = #33302e, 1800,470 = #2b2926, 1800,650 = #23201d)
    ("1763,478,4 1770,500,7 1785,518,7 1800,530,4", "#46413e", 0.9, 2.0),
    ("1798,499,3 1828,514,5 1850,544,5 1858,581,4 1850,614,3", "#3a3633", 0.8, 2.0),
    ("1865,514,3 1884,551,5 1888,596,4", "#2a2523", 0.6, 2.8),
    ("1806,648,3 1824,670,5 1832,699,5 1828,729,3", "#3c3733", 0.8, 2.0),
    ("1722,470,3 1715,520,6 1722,570,6 1745,600,3", "#383431", 0.7, 2.6),
    # the middle, left of the boulder and under it (1567,460 = #625b5d, 1620,468 = #3d3a3a, 1610,500 = #3b3936,
    # 1640,625 = #4c4643, 1530,512 = #4e4343, 1680,481 = #403a39)
    ("1562,485,4 1567,460,8 1575,442,8 1585,432,4", "#665f61", 0.9, 1.5),
    ("1602,470,3 1620,467,5 1640,472,5 1650,477,3", "#4e4747", 0.8, 1.6),
    ("1580,520,3 1595,507,5 1610,500,5 1630,495,3", "#4e4746", 0.8, 1.6), ("1572,510,3 1578,503,6 1585,505,3", "#5c5454", 0.8, 1.4),
    ("1595,547,2 1610,540,4 1625,535,4 1640,527,2", "#4c4544", 0.7, 1.4), ("1505,540,3 1517,520,5 1530,510,3", "#5c4e50", 0.8, 1.6),
    ("1550,580,2 1552,600,4 1557,615,2", "#504847", 0.7, 1.4), ("1650,510,3 1665,492,5 1680,480,5 1697,470,3", "#4a4342", 0.8, 1.6),
    ("1625,620,4 1640,625,8 1655,635,4", "#5a5350", 0.8, 2.0),
    ("1545,414,3 1528,419,6 1514,424,3", "#7a6c7c", 0.6, 1.6), ("1530,412,3 1502,426,5 1482,440,3", "#5a4c50", 0.7, 1.5),
    ("1500,450,3 1482,468,5 1468,488,3", "#5a4c4e", 0.7, 1.5), ("1520,470,3 1506,482,5 1495,492,3", "#54474a", 0.7, 1.5),
    ("1530,500,3 1520,520,5 1510,540,3", "#4c3f3e", 0.6, 1.8), ("1640,480,3 1670,490,5 1700,482,3", "#454040", 0.7, 1.8),
    ("1630,510,3 1680,520,5 1720,502,3", "#403b3a", 0.6, 2.0), ("1600,570,3 1640,590,5 1680,600,5 1700,615,3", "#413938", 0.6, 2.2),
    ("1565,500,3 1580,492,4 1600,488,4 1616,490,3", "#473d3d", 0.6, 1.6),
)
# dark creases: (points, width, alpha)
CREASES = (
    ("1648,388 1660,386 1670,392 1674,402 1668,414 1664,428", 3.2, 0.75), ("1638,472 1660,474 1680,468 1696,462", 3.2, 0.75),
    ("1694,304 1696,330 1694,354 1696,374 1700,382 1702,410 1706,432", 3.0, 0.7),
    ("1748,270 1754,310 1758,350 1756,400", 6.0, 0.4), ("1698,621 1713,614 1732,618 1739,627", 3.0, 0.6),
    ("1755,470 1760,440 1775,415 1800,405", 2.6, 0.5), ("1623,350 1630,330 1640,320 1656,313 1676,308", 2.0, 0.35),
    ("1640,520 1650,560 1640,600", 3.0, 0.45), ("1780,606 1750,616 1716,606", 3.0, 0.45),
    ("1560,470 1590,462 1600,452", 2.6, 0.5), ("1520,560 1560,552 1600,560", 2.6, 0.45),
    ("1568,496 1575,520 1570,548", 4.0, 0.5), ("1590,476 1612,482 1636,486", 2.6, 0.45), ("1540,430 1552,470 1548,500", 3.0, 0.4),
)


TWIGS = (
    "1612,470,5 1590,484,6 1566,500,6 1540,520,5 1520,542,4", "1606,486,5 1584,504,6 1562,524,6 1544,548,4",
    "1630,490,5 1610,510,6 1592,534,6 1578,560,4", "1584,432,4 1566,446,5 1548,462,5 1530,482,4 1516,500,3",
    "1560,420,4 1540,432,5 1518,446,5 1498,462,4 1484,478,3", "1650,500,5 1636,524,6 1624,550,6 1616,578,4",
    "1598,440,4 1580,458,5 1560,478,5 1546,496,3", "1672,506,5 1664,534,6 1658,562,5 1656,590,4",
    "1540,500,4 1524,520,5 1508,544,5 1498,566,3", "1572,540,4 1556,562,5 1544,586,5 1538,606,3",
    "1700,480,5 1694,510,6 1690,540,6 1690,570,4", "1620,430,4 1606,444,5 1596,460,3",
    "1640,600,5 1626,622,6 1612,646,6 1600,668,4", "1700,640,5 1684,660,6 1668,684,6 1656,706,4", "1740,600,5 1730,630,6 1724,660,5",
    "1596,596,5 1580,616,6 1562,640,5 1548,662,4", "1760,680,5 1744,710,6 1730,740,6 1722,770,4", "1680,700,5 1664,726,6 1650,752,5",
)


def ryuk6_back(c):
    # ---- soft darkness (multiply)
    with layer(c, blend="mul"):
        c.drawPaint(paint("#ffffff"))
        # kept from ryuk_back (its FAN3 branch): the fan's top right end sinks into the hair
        wash(c, "1400,-40 1960,-40 1960,300 1500,300 1440,250 1400,160", "#4a3038", a=0.9, blur=30, **K4)
        # the boards under the roots (right of x ~1530 only; tuned on box means, see the notes)
        wash(c, "1582,792 1612,800 1700,812 1760,860 1960,880 1960,962 1760,966 1650,963 1578,953 1556,900 1553,842",
             "#8c8280", a=1.0, blur=11, **K4)
    with layer(c, blur=SOFT6):
        _back6(c)


def _back6(c):
    # ---- the ground right of the fans: dark red-brown boards
    g = P(GROUND, F4)
    c.drawPath(g, paint(shader=lin(A(1800, 760, F4), A(1800, 1080, F4), ["#2a2220", "#45322e", "#5a3e37", "#63453c"],
                                   [0.0, 0.45, 0.8, 1.0]), blur=1.0))
    with clip(c, g):
        for i, (spec, col_) in enumerate(GBOARDS):
            P_, C, E = K(spec, F4)
            xy, u = spline_xy((P_, C, E), step=3.0)
            wid = np.interp(u, np.arange(len(E), dtype=float), E)
            p = skia.Path()
            ribbon(p, xy, wid)
            c.drawPath(p, paint(shader=lin(tuple(xy[0]), tuple(xy[-1]), [col(col_), col(col_, 0.0)]), blur=0.6))
            tng, nrm, s = _frame(xy)
            rg = rng_for("s08gb6", i)
            pencil_draw(c, xy + nrm * (wid * 0.5)[:, None], np.full(len(xy), 1.6), rg, "#2a1612", 0.6, 0.4, 0.1)
    # ---- paper showed between the two fans beside and under the arm: a board-toned underlay below the upper fan's
    # lower edge (454: 1380,542 = #95717f, 1420,548 = #90706f)
    fill(c, P("1090,501! 1160,500! 1250,494! 1350,478! 1450,468! 1530,462! 1530,566! 1300,548! 1090,553!", F4), "#93706f", blur=1.0)
    # ---- the boards in the gap between the fans
    with clip(c, P(GAP, F4)):
        for i, (spec, col_) in enumerate(GAPB):
            P_, C, E = K(spec, F4)
            xy, u = spline_xy((P_, C, E), step=2.0)
            wid = np.interp(u, np.arange(len(E), dtype=float), E)
            p = skia.Path()
            ribbon(p, xy, wid)
            c.drawPath(p, paint("#3a2226", 0.8, None, None, 0.8, style="stroke", w=2.2))
            c.drawPath(p, paint(col_, 1.0, None, None, 0.5))
    # ---- the night behind the figure (the hair and the head are drawn over it by s08_adam_ryuk7)
    n_ = P(NIGHT, 440)
    c.drawPath(n_, paint("#07050f", 0.97, None, None, 4.0))
    fill(c, P("1640,60! 1960,60! 1960,360! 1640,360!", F4), "#07050f", blur=6.0)
    _trunk6(c)


def _trunk6(c):
    m_ = P(MASS, F4)
    # picks 454 along y ~560: 1540 = #393231, 1600 = #413636, 1680 = #282623, 1740 = #272424, 1820 = #342623 / 1860,640 = #170f0b
    c.drawPath(m_, paint(shader=lin(A(1500, 560, F4), A(1920, 520, F4), ["#3d3433", "#3c3533", "#2a2725", "#23201d", "#150f0d"],
                                    [0.0, 0.25, 0.5, 0.75, 1.0]), blur=3.0))
    with clip(c, m_):
        # the top right sinks into black (1800,200 = #171315, 1860,300 = #0e0e08, 1760,330 = #130e14)
        wash(c, "1760,110 1960,100 1960,420 1860,400 1790,330 1750,240", "#0c0a08", a=0.75, blur=26, **K4)
        wash(c, "1850,540 1960,520 1960,760 1900,760 1860,700", "#120c0a", a=0.6, blur=26, **K4)
        # the lower right is a warm dark brown, not black (1750,700 = #33302c, 1800,760 = #35302d, 1840,900 = #4d3632)
        wash(c, "1730,760 1800,740 1900,780 1930,880 1900,950 1800,950 1740,900", "#3e322e", a=0.6, blur=22, **K4)
        bloom(c, m_, "r6mass", ["#4a4340", "#1c1816", "#3a3431", "#120e0c"], 110, size=(8, 24), a=(0.06, 0.18), blur=6.0)
        # ---- the tall hooded form: dark (1724,330 = #201d1e, 1754,310 = #1f1a1c, 1780,320 = #191617)
        lump(c, TALL, ["#262324", "#201d1e", "#171315", "#0e0c0a"], (1700, 300), (1880, 240), blur=3.0, rim=0.0)
        wash(c, "1740,100 1960,90 1960,330 1850,330 1780,270 1750,200", "#08060c", a=0.9, blur=16, **K4)
        # ---- the boulder beside the body, a skull in profile to the left: dome lit from the left (1634,376 = #584c50,
        # 1640,345 = #3d3944), cheek 1680,410 = #443e3c, shadows 1660,440 = #363331, 1676,330 = #242123
        lump(c, BOULDER, ["#3d3944", "#443e3c", "#3a3634", "#302e2b"], (1622, 330), (1700, 466), blur=2.2, rim=0.3, rim_w=7)
        wash(c, "1622,352 1630,338 1644,332 1650,346 1648,368 1644,388 1632,392 1621,386 1618,368", "#6a5e62", a=0.9, blur=4.0, **K4)
        wash(c, "1660,316 1690,308 1696,340 1694,372 1676,366 1664,344", "#242123", a=0.75, blur=6, **K4)
        fill(c, ellipse(*A(1655, 395, F4), 6, 5), "#2c2722", a=0.8, blur=2.4)
        soft_line(c, "1676,382,5 1684,398,8 1680,418,8 1674,438,5", "#4e4745", a=0.75, blur=2.4)
        fill(c, ellipse(*A(1625, 398, F4), 3.2, 3.6), "#1c1816", a=0.85, blur=1.4)                 # the socket
        fill(c, ellipse(*A(1624, 423, F4), 4.0, 4.6), "#6e676a", a=0.95, blur=1.4)                 # 1624,423 = #595356 (a 3 px box)
        fill(c, ellipse(*A(1637, 463, F4), 4.2, 3.6), "#5a5251", a=0.9, blur=1.6)                  # 1637,463 = #4f4847
        # the hollow (a pointed oval) in the tall form, its paler core (1710,341 = #211f1c)
        h_ = P(HOLLOW, F4)
        c.drawPath(h_, paint("#3a3836", 0.8, None, None, 1.8, style="stroke", w=3.4))
        fill(c, h_, "#141210", a=0.92, blur=1.2)
        fill(c, ellipse(*A(1709, 328, F4), 2.6, 4.0), "#2c2a28", a=0.8, blur=1.4)
        soft_line(c, "1706,296,2 1720,288,3.5 1734,288,3.5 1746,290,2", "#3c3420", a=0.8, blur=1.4)
        # ---- lobes to the right and in the middle (picks: 1800,470 = #2b2926, 1780,500 = #33302e, 1840,520 = #25201e,
        # 1830,440 = #201e1b, 1760,620 = #2c2a22, 1800,650 = #23201d, 1650,600 = #3a3431, 1640,560 = #433733, 1700,540 = #29221f)
        lump(c, LOBE_F, ["#25201e", "#170f0b"], (1870, 520), (1950, 640), rim=0.0, blur=7.0)
        lump(c, LOBE_A, ["#33302e", "#2b2926", "#201e1b"], (1765, 500), (1850, 430), rim=0.0, blur=7.0)
        lump(c, LOBE_B, ["#2e2b28", "#25201e", "#1c1816"], (1780, 600), (1855, 540), rim=0.0, blur=7.0)
        lump(c, LOBE_C, ["#302c29", "#29221f", "#201d1b"], (1702, 520), (1790, 600), rim=0.0, blur=7.0)
        lump(c, LOBE_D, ["#4a3f3c", "#413633", "#322d2b"], (1608, 566), (1654, 612), rim=0.3, blur=3.0)
        lump(c, LOBE_E, ["#2c2826", "#231e20"], (1780, 690), (1830, 700), rim=0.0, blur=7.0)
        # the pale pink spot (1713,632 = #433b3a) under its dark arc; the hole with the boards in it (1505,570 = #6f585b)
        fill(c, ellipse(*A(1718, 630, F4), 10, 8, 10), "#4c3e3e", a=0.9, blur=3.0)
        fill(c, ellipse(*A(1506, 567, F4), 6, 8), "#806468", a=0.9, blur=2.0)
        for spec, col_, a_, bl in RIDGES:
            soft_line(c, spec, col_, a=a_, blur=bl)
        for spec, w_, a_ in CREASES:
            L(c, spec, w_, INK6, a=a_, w0=0.3, w1=0.3, blur=1.2, **K4)
        for i, spec in enumerate(TWIGS):
            root(c, spec, "#463e3c", "#6a605e", ("twig", i), side=-1.0, la=0.55, oa=0.5, sa=0.25, knob=0.25, ow=1.8, wk=1.15)
        # the grain of the wood: short hatching along the forms' fall (down and to the left), seeded places
        scumble(c, P("1500,430 1700,470 1740,640 1640,700 1560,690 1440,600", F4), "r6grain", 118, 150, ["#5a504e", INK6], a=0.22,
                length=(8, 22), width=(0.5, 1.1), jitter=26, bend=(-0.2, 0.2), clip_to=m_)


# ----------------------------------------------------------------------------- the roots
# (centre line with widths, frame, core, light, lit side, alpha of the light).  Picks: lit sides 420: 1553,900 =
# #695b56, 1600,826 = #625451; 454: 1595,792 = #65625d; cores 420: 1470,857 = #4e3a34, 1500,863 = #52433c, 1650,780 =
# #544542; 454: 1612,960 = #534641, 1693,901 = #614b4c, 1728,910 = #4a3733, 1567,810 = #433732; shade 420: 1556,860 = #3c2d28
ROOTS = (
    # dim forms that hang inside the dark at the far right
    ("1826,690,10 1830,740,12 1834,790,11 1836,840,9", F4, "#3a3633", "#4c4946", 1.0, 0.3),
    ("1868,700,10 1874,760,11 1880,820,10 1884,880,8", F4, "#2e2927", "#433f3c", 1.0, 0.25),
    # the dark line under the mass at the right, the two pale roots that run down to it
    ("1749,946,6 1784,956,8 1815,962,8 1846,959,8 1871,952,7 1900,948,5", F4, "#3a2e2e", "#4c3534", -1.0, 0.3),
    ("1765,874,6 1777,902,8 1790,927,8 1800,945,6", F4, "#5a4c49", "#7a6a68", -1.0, 0.5),
    ("1706,840,7 1716,870,9 1730,900,10 1746,925,10 1760,945,8", F4, "#5e4e4b", "#8a7876", -1.0, 0.6),
    ("1721,956,7 1720,1002,8 1727,1034,8 1740,1059,6", F4, "#4a3a36", "#5f4c48", 1.0, 0.3),
    # the long roots that hang over the boards
    ("1695,865,8 1698,909,9 1703,952,9 1707,996,8 1708,1040,6", F4, "#57443f", "#6c5652", 1.0, 0.4),
    ("1707,815,8 1704,852,9 1701,890,9", F4, "#554541", "#6b5755", 1.0, 0.45),
    ("1670,880,8 1673,927,9 1679,971,9 1686,1015,8 1690,1050,6", F4, "#5a4641", "#705a55", 1.0, 0.4),
    ("1689,793,9 1682,821,10 1676,852,10 1670,877,9", F4, "#544844", "#6a5e5a", 1.0, 0.45),
    ("1657,771,9 1645,800,10 1636,821,10 1632,852,9 1636,880,8", F4, "#514a47", "#6a625e", 1.0, 0.45),
    ("1639,890,9 1645,921,10 1648,959,10 1650,996,9 1651,1034,8 1650,1066,6", F4, "#5a4842", "#705c57", 1.0, 0.4),
    ("1626,793,8 1617,821,9 1611,846,9", F4, "#5a524e", "#7c7670", 1.0, 0.6),
    ("1608,846,10 1602,884,12 1598,928,12 1600,971,12 1604,1015,11 1611,1046,10 1620,1072,8", F4, "#5c4d47", "#725f5a", 1.0, 0.45),
    ("1560,870,7 1557,900,8 1554,930,8 1556,960,8 1568,985,8 1573,1010,8 1573,1040,7 1571,1064,4", F4, "#4c3c36", "#62504a", 1.0, 0.35),
    ("1545,884,5 1532,909,5 1520,937,5 1514,955,4", F4, "#4a3a34", "#5e4a44", 1.0, 0.3),
    # the tangle beside the big C
    ("1554,699,7 1548,740,8 1545,777,8 1548,800,6", F4, "#574944", "#72635f", 1.0, 0.45),
    ("1604,716,8 1590,744,9 1583,772,9 1580,790,7", F4, "#544c4a", "#75716b", 1.0, 0.5),
    ("1578,780,8 1560,794,9 1540,802,9 1520,808,8 1505,812,6", F4, "#5a4c47", "#796a65", 1.0, 0.5),
    ("1479,859,6 1510,862,8 1545,856,9 1570,846,9 1583,837,8", F4, "#62524a", "#7c6d67", -1.0, 0.5),
    # the big C: a thin inner strand, the thick outer one (454: 1485,870 = #524740)
    ("1516,740,5 1503,775,6 1495,815,6 1493,852,6 1495,888,6 1502,918,5", F4, "#5a4a45", "#72635e", 1.0, 0.35),
    ("1508,721,8 1495,746,10 1486,777,11 1481,815,11 1479,852,11 1481,890,11 1489,921,10 1501,946,10 1517,965,9 1532,974,7 1540,978,4", F4,
     "#63534b", "#80716b", 1.0, 0.6),
    # the hook that lies on the boards
    ("1412,810,2 1418,820,5 1428,832,7 1445,846,8 1470,858,8 1500,864,8 1530,862,8 1550,854,7", F2, "#5e4a43", "#7a6a61", -1.0, 0.5),
)

# ----------------------------------------------------------------------------- the hand (400 px)
# picks 400: wrist 1500,615 = #463534, 1540,600 = #504140; its lit top 1450,603 = #66494b, 1475,598 = #62514e; finger 1
# 1400,620 = #9e817f (the light at its root); finger 2 1390,675 = #624c48; finger 3 1410,700 = #6f504a; finger 5
# 1462,690 = #725e5e; knuckles 1437,643 = #705c5b, 1447,646 = #8d7a7b; second hand 1560,705 = #675d5b, its fingers
# 1527,745 = #7e7270, 1555,740 = #65605c; thumb 1570,800 = #594b48; white specks 1588,742 = #bba8a7, 1605,600 = #a09595
WRIST = "1580,628,50 1540,608,52 1505,616,50 1480,615.5,39 1455,613,19 1430,611,8 1414,611,3"
KNUCK = "1418,628 1436,624 1458,630 1472,642 1474,660 1456,664 1436,662 1420,658 1412,646"
# (spine with widths, core, light): the ones that hang from the knuckles, then the finger the wrist's end turns into
FINGERS = (
    ("1412,658,9 1396,672,10 1384,684,8 1376,697,6 1371,710,3.5 1369,720,1.5", "#624c48", "#7c6864"),
    ("1424,660,9 1415,678,10 1408,696,9 1403,714,8 1401,730,7 1403,744,5 1409,753,2", "#6a5450", "#84716c"),
    ("1437,660,8 1432,676,9 1427,694,9 1423,710,8 1420,723,6 1421,736,2.5", "#5e4c48", "#7a6864"),
    ("1460,650,18 1461,676,18 1462,700,16 1462,716,11 1461,728,5 1464,738,3 1468,746,1.5", "#6e5a5a", "#857372"),
    ("1410,611,8 1398,620,8 1387,631,7 1378,642,6 1371,655,4 1367,668,2", "#7a6462", "#a08a88"),
)
HAND2 = "1516,690 1540,682 1570,684 1600,694 1610,714 1600,734 1575,730 1548,728 1524,726 1514,710"
FINGERS2 = (
    ("1566,706,8 1565,722,8 1566,740,8 1567,752,5 1567,761,2", "#65605c", "#7e7874"),
    ("1551,704,9 1552,722,9 1555,740,9 1558,754,6 1559,763,2", "#6a645f", "#827c78"),
    ("1544,702,8 1543,720,8 1541,738,8 1539,752,6 1539,764,2", "#6e6a64", "#868078"),
    ("1534,700,9 1531,720,9 1527,742,9 1524,762,8 1522,778,5 1522,787,2", "#746a68", "#8e8480"),
)
THUMB = "1604,796,22 1578,799,22 1560,801,20 1549,803,13"
KNOTS = (("1490,592,8 1508,602,10 1522,612,10 1536,622,8", "#6e6968", 0.6, 3.0),
         ("1705,732,8 1721,746,11 1752,765,12 1784,784,12 1821,806,11 1850,822,8 1870,832,4", "#55524e", 0.7, 3.5),
         ("1470,580,4 1480,589,10 1492,596,6", "#958b8b", 0.85, 2.4), ("1522,611,3 1526,616,5 1530,621,3", "#b0a8a6", 0.9, 1.2),
         ("1549,634,6 1560,643,12 1575,650,11 1590,654,8 1602,657,4", "#989290", 0.9, 2.4),
         ("1605,662,5 1625,675,9 1640,687,9 1650,700,6", "#8a8483", 0.9, 2.2), ("1672,712,5 1688,721,10 1702,730,7", "#a39c9b", 0.9, 2.2),
         ("1812,800,5 1821,806,10 1830,812,5", "#5e5a57", 0.8, 2.4))


def ryuk6_roots(c):
    with layer(c, blur=1.0):
        for i, (spec, F, core, lit, side, la) in enumerate(ROOTS):
            root(c, spec, core, lit, ("r", i), F=F, side=side, la=la, wk=1.25, hatch=2)
    with layer(c, blur=SOFT6H):
        _hand6(c)
    with layer(c, blur=0.6):
        for spec, col_, a_, bl in KNOTS:
            soft_line(c, spec, col_, a=a_, blur=bl)


def _hand6(c):
    # ---- the hand: the wrist form that comes out of the mass and thins to the left; its end turns down into a finger
    root(c, WRIST, "#3e3231", "#5e4648", "wrist", F=FR, side=-1.0, la=0.55, oa=0.5, sa=0.2, knob=0.1, lw=0.12, lo=0.36, ow=1.6, hatch=44)
    for i, (spec, core, lit) in enumerate(FINGERS):
        root(c, spec, mix(core, "#2a2220", 0.45), mix(lit, "#2a2220", 0.2), ("f", i), F=FR, side=1.0, la=0.45, oa=0.8, sa=0.2, knob=0.16, ow=1.6, lw=0.3, lo=0.2, wk=1.5, hatch=4)
    # the knuckles over the fingers' roots (400: 1437,643 = #705c5b; its shade 1420,650 by the wrist's tone)
    k_ = P(KNUCK, FR)
    c.drawPath(k_, paint(shader=lin(A(1416, 632, FR), A(1474, 656, FR), ["#463a39", "#4a3c3b", "#3c3130"]), blur=1.0))
    pool(c, k_, INK6, w=3, a=0.35, blur=1.4)
    for s_ in ("1444,643 1450,641 1453,647 1448,651", "1434,640 1440,639 1441,646 1436,647", "1457,650 1463,650 1464,657 1458,657"):
        wash(c, s_, "#8a787c", a=0.7, blur=1.0, **KR)
    wash(c, "1396,616 1406,612 1410,620 1402,627 1394,624", "#a48a88", a=0.8, blur=1.4, **KR)   # the light at finger 1's root
    pencils(c, [("1418,628 1436,624 1458,630 1472,642 1476,656", 1.3, 0.7), ("1412,646 1420,658 1436,662 1456,664", 1.1, 0.6),
                ("1430,662 1428,652 1431,644", 0.9, 0.5), ("1444,664 1443,654 1446,648", 0.9, 0.5)], 1.1, INK6, **KR)
    # ---- the second group: a grey-green back of the hand that comes out of the mass, four short fingers, the
    # blunt thumb under them
    root(c, THUMB, "#594b48", "#75686a", "thumb", F=FR, side=-1.0, la=0.3, oa=0.9, sa=0.25, knob=0.05, ow=2.6, hatch=6)
    h2 = P(HAND2, FR)
    c.drawPath(h2, paint(shader=lin(A(1518, 706, FR), A(1608, 716, FR), ["#514947", "#4a4240", "#3c3533"]), blur=1.8))
    for i, (spec, core, lit) in enumerate(FINGERS2):
        root(c, spec, mix(core, "#2a2624", 0.25), lit, ("g", i), F=FR, side=1.0, la=0.4, oa=0.8, sa=0.2, knob=0.12, ow=1.6, lw=0.3, lo=0.2, wk=1.35, hatch=3)
    for s_, a_ in (("1583,736 1590,734 1594,742 1588,749 1582,745", 0.95), ("1590,696 1598,696 1600,704 1592,706", 0.6),
                   ("1551,712 1558,711 1560,718 1553,719", 0.5)):
        wash(c, s_, "#bba8a7", a=a_, blur=1.4, **KR)
    pencil(c, "1516,692 1540,683 1570,685 1600,695", 1.1, INK6, a=0.5, **KR)
