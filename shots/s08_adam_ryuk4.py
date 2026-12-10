"""Replaces ryuk_arm, ryuk_marks and ryuk3 in LAYERS; ryuk_back (the haze, the brown mass with its strokes, the first hair) and ryuk_claws2 stay under it. Layers (in this order): ryuk4_arm    the forearm of s08_adam_apple (ryuk_arm, unchanged) drawn inside ARM_CLIP, which ends it where the arm goes under the shoulder feathers (its old right end was a hard vertical cut that showed under the ruff); a warm mauve tint, the darker upper arm, three pale streaks, four ink lines ryuk4_body   NIGHT (the near-black hair / darkness behind the figure, two faint violet blooms), the dark hair mass left of the face with seven dark boughs, the trunk at the right (a 40 % tone over ryuk_back's brown mass, five typed LUMPS with soft outline, rim light and pooled edge, the hollow, creases), the piece of fan between shoulder and roots (paper showed there), the root bed and eight typed ROOTS ryuk4_ruff   the collar as 37 SEPARATE typed feathers; blade() = ink outline, body, a shaded side, a pale edge on the other side, a rachis, one seeded barb near the tip. Rows (drawn in this order, each feather lies over the one before it so only its pale edge and its tip show): S  6 short ragged ones between the long tips at the left edge          (frame 440 px) C  3 broad ones over the shoulder and the upper arm                    (frame 400 px) D  7 down the body, mauve at the left to near-black violet at the right (frame 400 px) T  5 long ones to the left from under the jaw                          (frame 440 px) A  6 that fan over the fan boards, tips at different lengths            (frame 400 px) B  3 long ones curving down the middle (the pale C-shaped edges)        (frame 400 px) E  7 short dark ones along the collar under the ornaments              (frame 440 px) under them CORE (the body mass) and UNDER (a dark mauve so the fan shows only between the TIPS), the pink triangle of fan between rows A and B, the body's ink lines, the pale pink wedge ryuk4_head   12 hair spikes (soft lit streaks), the tuft and four lit locks behind the head, the raised thin arm with the splayed four-finger hand, the long gaunt face in three-quarter view looking down-left: SKULL is 63 x 114 px on frame 440, 91 px wide with the ear (the third-pass face was 43 x 96): forehead plane, dark lock, the dimmer second band, eye socket with the deep red eye (glow, body, lighter core), cheekbone, the broad jaw with its dimple, the pale snout line (bridge, tip, upper lip), the dark grin with nine small teeth, lower jaw; the ear loop with its slit, the bright jaw plate at its lower left, the earring (a lobe on a short chain), the mauve dome of the shoulder, four dark feathery strokes, the shoulder ornament (BALL) (about 0.64 at the hair top, 0.80 at the face, 0.95 at the ruff, 0.75 at the trunk): hair #06040f, lit spike #3d3e46, forehead #605c65 (drawn #5a5660), face #3e343c, cheek #726c71, jaw plate #9792a4 (drawn #8a8597), ear #5c5b64, earring #8d8498, eye #993042 at its brightest pixel / #6f2833 (the painting's eye is a deep red, NOT pink-white), ruff #6c5668 (left) / #5c4e62 / #534b5d / #3b3346 (right), pale feather edge #796b7b..#8e7f8d, fan triangle #92646f, arm #735c71 / #634a61, trunk #42403b / #3d3534 / #1a1718, roots #3e3739. Values checked with single-point probes of are blade() and spike() below (seeded barbs / pencil tremor)."""
import math

from dn import *
import numpy as np
import skia

from .s08_adam_base import *
from .s08_adam_wc import pencil, pencils, pool, bloom
from .s08_adam_apple import ryuk_arm

F4, FR = 440, 400
K4, KR = dict(F=F4), dict(F=FR)
INKB = "#0c0a14"
INKM = "#231a24"                 # the ruff's ink: a dark mauve-black


# ----------------------------------------------------------------------------- the feather
def blade(c, spec, w, body, edge, F=FR, side=1.0, seed=0, ink=INKM, ea=0.75, barbs=1, tip=0.0, peak=0.3, oa=0.62, ew=0.15):
    """One inked feather along a typed spine (root -> tip, frame-F px; w = widest width in frame-F px):
    ink outline, body, a shaded side, a thin pale edge on the other side (side = +1: left of the direction of
    growth), a rachis and a few seeded barbs cut into the edge near the tip."""
    q = K(spec, F)
    wa = D(w, F)
    xy, _ = spline_xy(q, step=2.0)
    wid = wprofile(xy, wa, 0.7, tip, peak)
    d = np.gradient(xy, axis=0)
    ll = np.hypot(d[:, 0], d[:, 1]) + 1e-9
    nrm = np.stack([-d[:, 1] / ll, d[:, 0] / ll], 1) * side
    po = skia.Path()
    ribbon(po, xy, wid + 2.2)
    c.drawPath(po, paint(ink, oa, None, None, 1.0))
    pb = skia.Path()
    ribbon(pb, xy, wid)
    c.drawPath(pb, paint(body, 1.0, None, None, 0.8))
    c.save()
    c.clipPath(pb, skia.ClipOp.kIntersect, True)
    ps = skia.Path()
    ribbon(ps, xy - nrm * (wid * 0.30)[:, None], wid * 0.5)
    c.drawPath(ps, paint(ink, 0.20, None, None, 2.4))
    pe = skia.Path()
    ribbon(pe, xy + nrm * (wid * (0.47 - ew * 0.5))[:, None], np.maximum(wid * ew, 0.6))
    c.drawPath(pe, paint(edge, ea, None, None, 1.1))
    c.restore()
    rg = rng_for("s08blade", seed)
    if len(xy) > 8:
        pencil_draw(c, xy[2:-2], np.full(len(xy) - 4, 0.7), rg, ink, 0.22)
        for _ in range(barbs):
            i = int(rg.uniform(0.5, 0.9) * (len(xy) - 1))
            t_ = d[i] / ll[i]
            p0 = xy[i] + nrm[i] * wid[i] * 0.55
            p1 = xy[i] - t_ * wid[i] * rg.uniform(0.7, 1.2) + nrm[i] * wid[i] * 0.08
            pencil(c, (np.array([p0, (p0 + p1) * 0.5, p1]), np.zeros(3, bool), None), 0.8, ink, a=0.4, seed=("barb", seed, i))


def spike(c, spec, w, lit, a, F=F4, seed=0):
    """One hair spike: a soft lit blade, the black lock laid over its right side, a thin ink line."""
    q = K(spec, F)
    wa = D(w, F)
    c.drawPath(stroke_path(q, wa, 0.9, 0.0, 0.2), paint(lit, a, None, None, 3.0))
    P_, C, E = q
    c.drawPath(stroke_path((P_ + np.array([wa * 0.42, wa * 0.1]), C, E), wa * 0.55, 0.9, 0.0, 0.2), paint("#07050f", 0.8, None, None, 1.8))


# ----------------------------------------------------------------------------- the arm
ARM_CLIP = ("900,300 1404,300 1408,424 1432,462 1456,490 1452,514 1436,536 1414,553 1392,566 1384,700 900,700")   # 440 px


def ryuk4_arm(c):
    with clip(c, P(ARM_CLIP, F4)):
        ryuk_arm(c)
        with clip(c, P("1130,470 1240,480 1300,474 1350,460 1392,436 1412,424 1460,492 1420,552 1380,572 1300,566 1200,556 1130,556", F4)):
            c.drawPaint(paint("#6a4658", 0.24))
            wash(c, "1372,452 1400,436 1420,430 1462,492 1424,552 1392,570 1376,540", "#553d52", a=0.4, blur=10, **K4)
            wash(c, "1150,528 1250,540 1340,552 1400,548 1400,572 1250,566 1150,552", "#4a3448", a=0.3, blur=6, **K4)
        for s_, w_, a_ in (("1296,506 1320,510 1346,518", 6.0, 0.45), ("1338,496 1356,502 1372,512", 5.0, 0.4), ("1250,508 1272,510 1292,514", 5.0, 0.3)):
            L(c, s_, w_, "#a394a6", a=a_, w0=0.3, w1=0.3, blur=1.6, **K4)
        pencils(c, [("1296,492 1330,485 1362,472 1388,456 1406,436", 1.8, 0.7), ("1262,556 1310,560 1350,565 1384,563 1410,553", 1.6, 0.65),
                    ("1330,500 1362,510 1392,528 1412,548", 1.2, 0.5), ("1350,478 1376,492 1400,512", 1.0, 0.4)], 1.4, INKM, **K4)


# ----------------------------------------------------------------------------- night, trunk, roots (440 px)
NIGHT = ("1394,152 1390,100 1392,40 1398,-30! 1960,-30! 1960,112! 1860,120 1795,128 1762,136 1744,180 1724,230 1704,268 "
         "1682,290 1656,308 1648,330 1620,312 1560,302 1500,298 1470,292 1452,272 1440,258 1412,240 1400,200 1396,172")
TRUNK = ("1762,136 1795,128 1860,120 1960,112! 1960,640! 1640,640 1600,600 1560,560 1530,520 1560,470 1610,440 1644,420 "
         "1646,380 1648,330 1656,308 1682,290 1704,268 1724,230 1744,180")
# lumps of the trunk: (outline, lit rim along its upper left as an open line)
LUMPS = (
    ("1650,314 1668,303 1690,299 1712,306 1726,322 1731,350 1729,386 1722,420 1708,446 1688,458 1668,452 1654,436 1647,410 1644,378 1645,346",
     "1648,400 1645,360 1650,322 1668,306 1690,302"),
    ("1716,300 1712,268 1724,230 1744,180 1764,140 1800,132 1850,128 1880,160 1890,220 1880,290 1850,340 1800,360 1756,350 1734,330",
     "1718,292 1716,266 1728,228 1746,184 1764,146"),
    ("1668,472 1690,456 1720,452 1746,462 1757,486 1746,506 1716,513 1686,506",
     "1670,474 1690,459 1720,455 1742,462"),
    ("1760,372 1800,362 1850,372 1890,400 1900,450 1880,500 1830,520 1786,506 1762,470 1752,420",
     "1756,418 1762,378 1800,366 1846,374"),
    ("1790,540 1840,528 1890,540 1915,580 1900,625 1850,640 1800,630 1780,590",
     "1784,586 1792,546 1840,532 1884,542"),
)
ROOTS = ("1622,424 1600,440 1578,462 1558,492 1542,528", "1690,470 1650,484 1615,500 1585,522 1566,548",
         "1562,436 1548,470 1540,508 1541,546", "1640,520 1610,540 1582,566", "1700,522 1672,546 1652,576",
         "1606,452 1640,446 1672,452", "1530,470 1516,500 1512,530", "1596,560 1630,572 1664,596")


def ryuk4_body(c):
    # ---- the darkness behind him: near-black with a faint blue-violet bloom over the crown
    n_ = P(NIGHT, F4)
    c.drawPath(n_, paint("#07050f", 0.97, None, None, 4.0))
    with clip(c, n_):
        wash(c, "1440,36 1500,26 1548,56 1540,108 1484,130 1446,112", "#1a1630", a=0.4, blur=14, **K4)
        wash(c, "1690,56 1740,60 1752,110 1716,138 1688,112", "#161428", a=0.4, blur=12, **K4)
        wash(c, "1540,250 1600,238 1680,250 1690,286 1620,304 1552,298", "#15111f", a=0.8, blur=8, **K4)
    wash(c, "1400,96 1384,104 1368,124 1358,150 1356,180 1362,210 1376,232 1398,240 1408,200 1404,150", "#15120f", a=0.8, blur=7, **K4)
    for i, (s_, w_) in enumerate((("1392,122 1360,112 1329,107 1279,100 1221,107 1170,104", 7.0),
                                  ("1372,146 1340,146 1314,143 1257,129 1193,136", 6.0),
                                  ("1374,206 1350,220 1329,236 1293,286 1264,336", 6.5),
                                  ("1329,107 1310,84 1296,56 1290,20", 4.5), ("1314,143 1296,168 1270,186 1240,192", 4.5),
                                  ("1329,236 1300,232 1272,240", 3.5), ("1279,100 1262,124 1257,129", 3.5))):
        L(c, s_, w_, "#1e1813", a=0.85, w0=1.0, w1=0.25, peak=0.1, blur=1.2, **K4)
        P_, C, E = K(s_, F4)
        pencil(c, (P_ - np.array([0.0, D(w_, F4) * 0.5]), C, E), 0.9, "#4a4038", a=0.4, seed=("bough", i))
    # ---- the trunk at the right: olive-grey, darker to the right and to the top, typed lumps with a lit rim
    t_ = P(TRUNK, F4)
    c.drawPath(t_, paint(a=0.4, shader=lin(A(1650, 420, F4), A(1930, 260, F4), ["#403d39", "#34312e", "#211e1d", "#121011"]), blur=3.0))
    with clip(c, t_):
        bloom(c, t_, "r4trunk", ["#45423c", "#1c1a19", "#2e2b27"], 46, size=(10, 28), a=(0.08, 0.2), blur=6.0)
        wash(c, "1716,120 1960,100 1960,340 1850,345 1770,330 1716,296", "#0f0d0e", a=0.5, blur=20, **K4)
        for i, (out, rim) in enumerate(LUMPS):
            p = P(out, F4)
            fill(c, p, "#45423c", a=0.14 if i != 1 else 0.07, blur=7.0)
            pool(c, p, "#100e0d", w=9, a=0.4, blur=4.5)
            L(c, rim, 5.0, "#5e5a52", a=0.26, w0=0.3, w1=0.2, blur=2.2, **K4)
            pencil(c, out + " " + out.split()[0], 1.3, "#0c0a0a", a=0.42, blur=1.0, **K4)
        # the hollow in the tall form (an eye-socket shape), creases, the pale claw-like chip
        fill(c, P("1730,316 1736,302 1744,306 1746,326 1742,344 1734,342 1729,330", F4), "#15120f", a=0.8, blur=1.4)
        pencils(c, [("1728,318 1735,300 1745,304 1748,326 1743,346 1733,344 1728,330", 1.4, 0.8), ("1740,200 1762,232 1792,250 1824,250", 1.4, 0.6),
                    ("1730,282 1762,292 1802,300", 1.2, 0.5), ("1656,380 1664,392 1662,404", 1.6, 0.7), ("1672,340 1690,336 1706,344", 1.1, 0.5),
                    ("1668,420 1690,430 1712,426", 1.1, 0.5), ("1800,400 1830,420 1850,452", 1.2, 0.5), ("1780,180 1810,200 1840,196", 1.1, 0.45)],
                1.3, "#100e0d", **K4)
        fill(c, P("1650,386 1656,382 1660,392 1657,402 1651,398", F4), "#6a665e", a=0.5, blur=1.4)
        wash(c, "1880,100 1960,100 1960,640 1900,640 1890,400", "#0c0a0b", a=0.55, blur=24, **K4)
        wash(c, "1640,420 1700,400 1780,420 1800,520 1780,640 1640,640 1600,600 1560,560", "#12100e", a=0.38, blur=16, **K4)
    # ---- the roots under the ruff: a dark bed, then typed roots (lit upper side, ink under)
    # the fan seen between the shoulder feathers and the roots (paper showed here): warm boards with dark gaps
    wash(c, "1452,470 1500,446 1534,462 1540,520 1520,566 1480,580 1440,560 1436,520", "#6a4848", a=0.95, blur=4, **K4)
    wash(c, "1470,520 1500,500 1530,506 1530,560 1490,576 1460,560", "#5e4a48", a=0.6, blur=6, **K4)
    pencils(c, [("1446,520 1470,505 1496,486 1524,462", 2.2, 0.7), ("1452,548 1480,530 1508,510 1532,490", 1.8, 0.6),
                ("1470,566 1496,550 1520,530", 1.6, 0.5), ("1480,470 1500,476 1516,470", 1.2, 0.5)], 1.6, "#2e1c1c", **K4)
    wash(c, "1520,440 1600,424 1650,418 1672,470 1680,560 1600,600 1540,560 1512,520", "#3c3536", a=0.93, blur=5, **K4)
    for i, s_ in enumerate(ROOTS):
        L(c, s_, 7.5, "#544d4a", a=0.7, w0=0.5, w1=0.3, blur=1.4, **K4)
        P_, C, E = K(s_, F4)
        pencil(c, (P_ + np.array([0.0, 3.2]), C, E), 1.3, "#110e0e", a=0.7, seed=("root", i))
        pencil(c, (P_ - np.array([0.0, 2.2]), C, E), 1.0, "#6c655e", a=0.5, seed=("rootl", i))


# ----------------------------------------------------------------------------- the ruff
CORE = ("1548,240 1600,232 1650,240 1700,250 1748,266 1772,300 1776,340 1768,374 1726,396 1664,403 1604,403 1586,452 "
        "1573,497 1547,516 1514,537 1492,547 1466,516 1440,484 1446,440 1470,402 1522,399 1522,350 1534,300")             # 400 px
B_L, B_C, B_S = "#6c5668", "#665669", "#5c4858"
B_R = ("#5e5064", "#5b4e62", "#584d60", "#534b5d", "#474053", "#3b3346", "#2e2838")
E_L, E_C, E_R = "#94848f", "#8c7f92", "#5e566a"
UNDER = ("1478,250 1440,252 1400,256 1368,264 1348,280 1344,304 1348,326 1356,346 1368,366 1384,388 1400,410 1420,424 1440,400 "
         "1460,360 1480,320 1500,290")                                                                                  # 440 px
# short ragged feathers between the long tips at the left edge (440 px)
ROW_S = (("1362,268 1340,270 1322,278", 8, "#5a4658", E_L, 0.4), ("1356,292 1336,298 1318,310", 8, "#5a4658", E_L, 0.4),
         ("1352,322 1332,330 1314,346", 9, "#5e4a5c", E_L, 0.45), ("1358,346 1340,358 1326,376", 9, "#5a4658", E_L, 0.4),
         ("1372,370 1356,386 1346,404", 9, "#5a4658", E_L, 0.4), ("1392,392 1378,410 1370,428", 9, "#564356", E_L, 0.35))
# (spine root -> tip, width, body, pale edge, alpha of the edge) ; drawn in this order (the outer rows first)
ROW_C = (("1566,446 1556,478 1540,504 1520,526 1500,542", 36, B_S, E_C, 0.3),
         ("1552,424 1538,458 1518,490 1496,516 1478,530", 42, B_S, E_C, 0.35),
         ("1540,404 1520,432 1498,458 1474,480 1452,494", 40, "#604a5c", E_L, 0.5))
ROW_D = (("1748,274 1760,306 1765,338 1758,366", 34, B_R[6], E_R, 0.25), ("1722,262 1732,300 1737,336 1732,370", 40, B_R[5], E_R, 0.3),
         ("1694,254 1700,298 1702,338 1696,376", 42, B_R[4], E_R, 0.35), ("1666,250 1668,296 1666,340 1660,384", 42, B_R[3], E_R, 0.4),
         ("1640,248 1637,300 1634,345 1630,392", 40, B_R[2], E_R, 0.45), ("1616,248 1610,300 1606,350 1603,398", 36, B_R[1], E_R, 0.5),
         ("1596,250 1590,300 1586,350 1583,400 1578,446 1572,484", 28, B_R[0], "#70667a", 0.55))
ROW_B = (("1590,296 1570,336 1558,384 1553,430 1557,468 1569,497", 22, B_C, E_C, 0.85),
         ("1582,280 1562,312 1550,350 1545,386 1548,412", 20, B_C, E_C, 0.8),
         ("1574,264 1552,288 1536,318 1527,350 1523,380 1524,400", 21, B_C, "#9a8da0", 0.9))
ROW_A = (("1566,262 1510,272 1462,288 1426,308 1396,338", 22, B_L, "#9c8c98", 0.8),          # drawn top-left one first
         ("1560,274 1508,288 1466,306 1436,328 1412,358", 22, B_L, E_L, 0.6),
         ("1556,286 1508,302 1470,324 1444,350 1424,384", 21, "#665163", E_L, 0.55),
         ("1552,298 1508,316 1474,340 1452,370 1438,404", 20, B_L, "#9c8c98", 0.85),
         ("1546,310 1510,330 1484,356 1466,386 1456,416", 20, "#624d5f", E_L, 0.5),
         ("1540,322 1512,344 1494,370 1484,398 1480,422", 20, "#5e4a5c", E_L, 0.45))
ROW_T = (("1466,254 1424,252 1380,258 1340,270 1318,282", 14, "#665062", E_L, 0.6),          # 440 px, top one first
         ("1470,262 1428,262 1384,270 1346,284 1326,296", 15, B_L, "#a08f9a", 0.8),
         ("1474,272 1432,274 1390,284 1352,300 1322,318", 16, B_L, E_L, 0.6),
         ("1478,282 1436,286 1394,298 1358,316 1332,336", 16, "#665163", E_L, 0.55),
         ("1486,300 1444,310 1404,322 1362,334 1318,341", 15, B_L, "#a08f9a", 0.85))
ROW_E = (("1486,284 1480,296 1470,308", 10, "#4a4154", E_R), ("1502,288 1500,302 1494,314", 10, "#463e52", E_R),       # 440 px
         ("1522,290 1522,304 1520,318", 10, "#3f384b", E_R), ("1544,290 1546,304 1548,318", 10, "#383244", E_R),
         ("1566,288 1572,302 1578,314", 10, "#322c3e", E_R), ("1590,288 1600,300 1610,310", 10, "#2b2636", "#4a4458"),
         ("1614,290 1628,300 1640,308", 9, "#25202e", "#403a4e"))


def ryuk4_ruff(c):
    with layer(c, blur=0.8):
        _ruff(c)


def _ruff(c):
    core = P(CORE, FR)
    c.drawPath(core, paint(shader=lin(A(1450, 450, FR), A(1770, 320, FR), ["#664f61", "#5c4e62", "#4a4256", "#352e40"]), blur=2.5))
    pool(c, core, INKM, w=4, a=0.45, blur=1.6)
    fill(c, P(UNDER, F4), "#544252", a=0.96, blur=2.0)
    n = 0
    # the fan seen in the gap between row A and row B (a pink triangle)
    fill(c, P("1498,338 1520,334 1524,392 1508,398 1494,372", FR), "#92646f", a=0.95, blur=1.2)
    pencil(c, "1500,350 1512,362 1518,384", 1.2, "#3a2428", a=0.6, **KR)
    for row, F in ((ROW_S, F4), (ROW_C, FR), (ROW_D, FR), (ROW_T, F4), (ROW_A, FR), (ROW_B, FR)):
        for spec, w, body, edge, ea in row:
            blade(c, spec, w, body, edge, F=F, seed=n, ea=ea * (0.5 if row is ROW_D else 1.0), oa=0.35 if row is ROW_D else 0.62,
                  ew=0.27 if (row is ROW_T or row is ROW_A) else 0.15)
            n += 1
    # the body's ink lines, its lower edge, the pink wedge
    pencils(c, [("1602,403 1660,404 1722,397 1766,377", 1.8, 0.75), ("1650,337 1660,338 1670,337", 1.4, 0.6), ("1700,357 1712,358 1722,357", 1.3, 0.55),
                ("1640,380 1668,392 1700,394", 1.2, 0.5)], 1.4, INKM, **KR)
    w_ = P("1655,396 1668,384 1680,374 1690,367 1691,378 1684,392 1670,399", FR)
    fill(c, w_, "#7c6a72", blur=0.6)
    pencil(c, "1657,394 1669,383 1681,373 1690,367", 1.6, "#a4969c", a=0.8, **KR)
    pencil(c, "1655,396 1670,399 1684,392 1691,378", 1.1, INKM, a=0.7, **KR)
    # row E: the short dark feathers of the collar
    for spec, w, body, edge in ROW_E:
        blade(c, spec, w, body, edge, F=F4, seed=n, ea=0.5, barbs=1, peak=0.4)
        n += 1


# ----------------------------------------------------------------------------- the head (440 px)
SPIKES = (("1398,142 1395,118 1392,96 1390,74", 7, "#34323a", 0.8), ("1410,136 1412,100 1418,62 1425,26", 10, "#44454e", 0.9),
          ("1422,132 1428,100 1434,70 1441,40", 8, "#3a3944", 0.8), ("1438,126 1450,92 1466,60 1484,34 1500,20", 9, "#2c2940", 0.75),
          ("1452,130 1480,100 1512,76 1545,56", 10, "#231f36", 0.7), ("1560,112 1568,70 1584,28", 7, "#1c1930", 0.6),
          ("1614,112 1614,80 1617,48 1621,18", 10, "#2e303c", 0.8), ("1640,100 1636,70 1634,40", 5, "#222330", 0.6),
          ("1660,96 1662,64 1667,30", 8, "#2a2c3a", 0.75), ("1690,104 1694,70 1700,36", 7, "#222332", 0.65),
          ("1468,136 1500,120 1534,112", 6, "#1e1b30", 0.6), ("1716,120 1728,84 1744,52", 7, "#1c1b2c", 0.55))
SKULL = ("1403,154 1408,148 1418,145 1430,145 1444,146 1455,149 1461,158 1461,172 1458,188 1456,200 1460,212 1464,226 1465,242 "
         "1460,254 1450,259 1440,256 1432,248 1428,238 1420,231 1412,227 1406,222 1405,214 1409,204 1405,196 1403,184 1402,170")
EAR = "1464,206 1468,199 1476,195 1484,197 1490,204 1493,214 1492,226 1488,238 1481,247 1474,250 1468,246 1470,236 1468,224 1464,214"
PLATE = "1466,222 1474,222 1479,228 1478,238 1472,246 1464,251 1458,250 1458,243 1462,235 1463,227"
RING = "1456,262 1461,257 1466,258 1469,262 1474,258 1479,263 1478,274 1472,282 1465,286 1458,280 1455,271"
BALL = "1508,263 1514,252 1524,247 1535,248 1543,256 1545,268 1541,280 1531,287 1519,286 1510,277"


def ryuk4_head(c):
    with layer(c, blur=0.9):
        _head(c)


def _head(c):
    # ---- hair spikes over the darkness
    for i, (spec, w, lit, a_) in enumerate(SPIKES):
        spike(c, spec, w, lit, a_, seed=i)
    fill(c, P("1478,150 1482,138 1490,131 1498,133 1500,142 1494,150 1486,154", F4), "#34323f", a=0.7, blur=2.0)
    for s_, w_, a_ in (("1440,146 1458,141 1476,141 1492,147", 5.0, 0.5), ("1458,152 1470,160 1482,172 1490,188", 5.0, 0.45),
                       ("1462,150 1480,155 1494,167 1500,184", 4.0, 0.4), ("1456,166 1462,180 1464,196", 4.0, 0.4)):
        L(c, s_, w_, "#34323f", a=a_, w0=0.5, w1=0.2, blur=1.6, **K4)
    # ---- the raised thin arm and the splayed hand
    L(c, "1502,186 1520,194 1540,206 1560,220 1580,230 1598,238 1614,245", 15.0, "#2e2c40", a=0.9, w0=0.5, w1=0.8, blur=2.2, **K4)
    L(c, "1504,184 1522,192 1542,204 1562,217 1582,227 1600,235", 3.0, "#5c5a6e", a=0.55, w0=0.4, w1=0.4, blur=1.3, **K4)
    fill(c, P("1608,234 1614,223 1626,219 1638,222 1646,232 1642,244 1630,250 1615,248", F4), "#302e40", a=0.75, blur=2.0)
    for s_, w_ in (("1616,230 1613,210 1611,192", 6.0), ("1627,224 1629,204 1630,184", 6.0), ("1637,226 1643,206 1649,188", 5.5),
                   ("1644,234 1653,215 1661,198", 5.0)):
        L(c, s_, w_ * 0.85, "#353246", a=0.7, w0=1.0, w1=0.35, peak=0.15, blur=1.6, **K4)
        pencil(c, s_, 0.7, "#55516a", a=0.3, **K4)
    pencils(c, [("1606,236 1612,247 1628,252 1642,246", 1.1, 0.6), ("1506,192 1530,205 1556,222 1584,236 1606,246", 1.0, 0.45)], 1.0, INKB, **K4)
    # ---- the face: dark skull shape, then the pale planes
    sk = P(SKULL, F4)
    c.drawPath(sk, paint(shader=lin(A(1420, 150, F4), A(1446, 256, F4), ["#3d3b45", "#3a333b", "#2f2830"]), blur=0.8))
    with clip(c, sk):
        # forehead plane, the dark lock, the second band with its hollow
        fill(c, P("1405,158 1409,152 1417,150 1424,151 1428,158 1428,168 1425,176 1418,178 1410,178 1405,172", F4), "#5a5660", blur=1.8)
        fill(c, P("1409,157 1416,154 1422,157 1423,167 1418,173 1411,171", F4), "#6e6a74", a=0.55, blur=1.8)
        fill(c, P("1434,152 1442,149 1452,151 1457,158 1457,170 1453,182 1450,194 1446,199 1440,198 1436,192 1434,180 1433,166", F4),
             "#403d48", a=0.85, blur=2.2)
        fill(c, P("1437,153 1445,151 1452,155 1453,166 1447,172 1439,168", F4), "#4e4b56", a=0.6, blur=2.0)
        L(c, "1430,147 1431,164 1430,180", 4.0, "#15121a", a=0.75, w0=0.7, w1=0.6, blur=1.4, **K4)
        L(c, "1420,149 1421,160 1419,171", 2.8, "#1c1921", a=0.55, w0=1.0, w1=0.1, peak=0.1, blur=1.2, **K4)
        fill(c, ellipse(*A(1445, 183, F4), D(3.4, F4), D(6.6, F4), 8), "#1d1a22", a=0.6, blur=2.0)
        # the grey side of the head between cheek and ear
        fill(c, P("1446,186 1456,184 1462,196 1464,212 1458,222 1448,216 1444,202", F4), "#35323c", a=0.85, blur=2.2)
        # eye socket
        fill(c, P("1406,178 1412,175 1420,175 1427,178 1428,188 1426,198 1418,201 1410,199 1406,192", F4), "#17131a", blur=1.0)
        # cheekbone under the eye, the hollow cheek, the jaw
        fill(c, P("1425,203 1431,199 1439,200 1444,205 1442,211 1435,214 1428,212", F4), "#6a646a", blur=1.5)
        fill(c, P("1429,203 1434,201 1439,204 1437,209 1431,209", F4), "#807b80", a=0.5, blur=1.2)
        # the broad jaw: a rounded grey form with a dark dimple
        fill(c, P("1430,214 1442,210 1454,214 1462,226 1464,242 1458,254 1446,258 1436,252 1430,240 1428,226", F4), "#423c46", a=0.9, blur=2.0)
        fill(c, P("1444,238 1454,236 1460,244 1456,252 1446,254", F4), "#4c4852", a=0.7, blur=1.8)
        fill(c, ellipse(*A(1438, 226, F4), 2.0, 2.6), "#17131a", a=0.75, blur=0.9)
        # nostril / the shadow inside the snout line
        fill(c, P("1415,208 1420,206 1423,211 1423,220 1419,223 1415,219", F4), "#1b161d", a=0.8, blur=1.3)
        # lower jaw under the grin
        fill(c, P("1410,233 1420,240 1432,245 1444,247 1452,251 1448,257 1438,256 1426,251 1414,243 1408,237", F4), "#4a4650", blur=1.0)
        fill(c, P("1422,242 1432,246 1441,249 1438,253 1428,250", F4), "#6a6670", a=0.7, blur=1.0)
    pool(c, sk, "#120f15", w=3.0, a=0.35, blur=1.6)
    for s_, w_ in (("1408,138 1409,148 1408,158", 4.0), ("1419,136 1421,147 1423,156", 3.5), ("1436,138 1437,148 1436,160", 4.0),
                   ("1448,140 1450,150 1453,160", 3.5), ("1427,137 1428,146 1427,152", 3.0)):
        L(c, s_, w_, "#0b0912", a=0.85, w0=1.0, w1=0.0, peak=0.1, blur=0.9, **K4)
    # the eye: a deep red glow, a redder body, a small lighter core
    ex, ey = A(1416.5, 188, F4)
    with glow_layer(c, 4.0, 0.7):
        fill(c, ellipse(ex, ey, D(6.5, F4), D(9.0, F4)), "#8e1828")
    fill(c, ellipse(ex, ey, D(5.2, F4), D(7.8, F4), -4), "#74222f", blur=1.0)
    fill(c, ellipse(ex + 0.9, ey - 0.4, D(3.2, F4), D(5.4, F4), -4), "#9c3040", blur=1.0)
    fill(c, ellipse(ex + 1.3, ey - 1.0, D(1.5, F4), D(2.6, F4), -4), "#cc6270", a=0.7, blur=0.7)
    # the snout line (pale): bridge, tip, the upper lip back to the cheek
    L(c, "1413,203 1410,211 1408,219 1410,224 1416,227 1423,230 1428,233", 3.6, "#6e6168", a=0.95, w0=0.6, w1=0.7, blur=0.5, **K4)
    L(c, "1428,233 1430,238 1429,243", 2.4, "#5e555c", a=0.8, w0=0.8, w1=0.4, blur=0.5, **K4)
    # the grin: a dark gap from the snout back along the jaw, small teeth hanging from its upper edge
    fill(c, P("1408,225 1416,229.5 1426,234 1436,237.5 1446,238 1449,240.5 1440,242 1428,240.5 1416,236 1408,230", F4), "#100b10", a=0.9, blur=0.7)
    for x_, y_ in ((1412.5, 227.5), (1416.5, 229.8), (1420.5, 231.8), (1424.5, 233.6), (1428.5, 235.4), (1432.5, 237.0), (1436.5, 238.2),
                   (1440.5, 238.8), (1444.5, 239.0)):
        fill(c, P("%g,%g %g,%g %g,%g" % (x_ - 1.2, y_ - 0.4, x_ + 1.2, y_ + 0.3, x_ - 0.2, y_ + 2.2), F4), "#6a6670", a=0.36, blur=0.6)
    pencils(c, [("1403,154 1408,148 1418,145 1430,145 1444,146 1455,149 1461,158", 1.3, 0.5),
                ("1402,170 1403,184 1405,196 1409,204 1405,214 1406,222", 1.2, 0.6), ("1461,158 1461,172 1458,188 1456,200", 1.1, 0.4),
                ("1406,177 1413,174 1421,174 1428,178", 1.5, 0.85), ("1408,232 1414,243 1426,251 1440,256 1450,259 1460,254", 1.0, 0.5)], 1.3, INKB, **K4)
    # ---- the ear with its slit, the bright jaw plate
    e_ = P(EAR, F4)
    c.drawPath(e_, paint(shader=lin(A(1466, 205, F4), A(1492, 240, F4), ["#3f3e48", "#4b4a55", "#383742"]), blur=1.2))
    L(c, "1484,199 1490,208 1491,222 1487,236", 3.0, "#6a6772", a=0.5, w0=0.4, w1=0.3, blur=1.2, **K4)
    fill(c, P("1472,202 1477,200 1479,208 1478,218 1475,224 1471,220 1470,210", F4), "#1f1b28", blur=0.7)
    pool(c, e_, "#16131c", w=2.6, a=0.4, blur=1.4)
    pl = P(PLATE, F4)
    fill(c, pl, "#8a8597", blur=1.6)
    fill(c, P("1466,227 1473,227 1475,234 1470,241 1464,243 1463,235", F4), "#a8a3b5", a=0.6, blur=1.4)
    pencils(c, [("1464,214 1464,206 1468,199 1476,195 1484,197 1490,204 1493,214 1492,226 1488,238 1481,247", 1.1, 0.5),
                ("1458,250 1464,251 1472,246 1478,238", 1.0, 0.5)], 1.1, INKB, **K4)
    # ---- the dark mauve of the shoulder between the two ornaments; the earring; the shoulder ornament
    fill(c, P("1476,252 1490,247 1506,250 1510,262 1506,276 1492,280 1480,274", F4), "#40323e", a=0.9, blur=1.6)
    fill(c, P("1486,262 1490,249 1500,242 1513,242 1523,249 1526,260 1518,267 1500,269", F4), "#5e4654", a=0.85, blur=2.0)
    for s_ in ("1548,262 1562,268 1574,280", "1560,256 1578,264 1592,278", "1576,254 1596,262 1612,276", "1596,256 1616,266 1630,280"):
        L(c, s_, 9.0, "#3c374c", a=0.7, w0=0.5, w1=0.1, peak=0.3, blur=1.4, **K4)
        pencil(c, s_, 0.8, INKB, a=0.4, **K4)
    r_ = P(RING, F4)
    c.drawPath(r_, paint(shader=lin(A(1458, 259, F4), A(1476, 284, F4), ["#9d96aa", "#878092", "#645c70"]), blur=1.3))
    fill(c, ellipse(*A(1463, 270, F4), 1.4, 1.6), "#2a2430", a=0.5, blur=0.8)
    pool(c, r_, "#2e2936", w=2.4, a=0.55, blur=0.9)
    pencil(c, RING + " 1456,262", 1.0, INKB, a=0.35, **K4)
    pencil(c, "1466,250 1465,255 1466,259", 0.9, "#8a8494", a=0.7, **K4)                     # its little chain
    b_ = P(BALL, F4)
    c.drawPath(b_, paint(shader=lin(A(1513, 252, F4), A(1542, 282, F4), ["#857c8a", "#645a68", "#3e3644"]), blur=1.5))
    fill(c, P("1512,262 1516,254 1524,250 1530,254 1528,262 1520,268 1514,268", F4), "#9a929e", a=0.4, blur=1.6)
    fill(c, ellipse(*A(1527, 272, F4), 1.6, 1.9), "#2a2430", a=0.5, blur=0.8)
    pool(c, b_, "#2a2630", w=2.8, a=0.55, blur=1.0)
    pencil(c, BALL + " 1508,263", 1.0, INKB, a=0.35, **K4)
