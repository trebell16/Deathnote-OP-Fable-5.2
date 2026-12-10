"""gaunt face as planes with the glowing red eye and the grin line, the pale jaw lobes and the shoulder ball, the arm band with the splayed hand, and the ruff as typed INKED feathers (each feather a tapered shape with a pale edge on one side and an ink line), in four rows that fan out from under the chin. formula divided out (hair #0a0818 / #171325 / #292537, face #433f4c / #35323a, lobes #837b8b, ball #867a85, ruff #69596c / #55475a / #3c3447)."""
import math

from dn import *
import numpy as np
import skia

from .s08_adam_base import *
from .s08_adam_wc import pencil, pencils, pool, scumble, bloom

F4 = 440
K4 = dict(F=F4)
INKB = "#0c0a14"

HAIR = ("1392,150 1396,100 1400,40 1412,-30 1960,-30 1960,120 1880,135 1800,150 1740,180 1700,228 1668,262 1640,268 1600,262 "
        "1560,250 1530,240 1500,236 1490,200 1500,160 1484,134 1450,128 1420,130")
# hair spikes: (spine root -> tip, width, colour, alpha)
SPIKES = (
    ("1397,139 1400,101 1402,74 1405,47", 6.5, "#8a889e", 0.85), ("1416,136 1419,101 1424,69 1432,42", 6.5, "#8a889e", 0.85),
    ("1432,133 1440,101 1451,71 1465,47", 5.5, "#6e6c84", 0.7), ("1450,128 1462,90 1478,58 1497,31", 5.0, "#55536a", 0.6),
    ("1390,150 1386,120 1384,90 1386,60", 5.0, "#6e6c84", 0.6), ("1408,138 1408,104 1411,76 1416,50", 3.5, "#a09eb2", 0.6),
    ("1470,130 1490,100 1514,74 1540,52", 5.0, "#3e3c52", 0.6), ("1484,134 1512,112 1544,96 1576,84", 4.5, "#33324a", 0.55),
    ("1619,109 1613,74 1608,36", 6.0, "#3e3c54", 0.6), ("1624,109 1627,74 1629,31", 5.0, "#3e3c54", 0.55),
    ("1654,84 1656,60 1656,36", 5.0, "#33324a", 0.55), ("1665,64 1668,44 1670,25", 4.0, "#33324a", 0.5),
    ("1575,110 1570,70 1560,30", 5.0, "#2e2c42", 0.6), ("1672,110 1690,70 1700,30", 5.0, "#33324a", 0.5),
    ("1700,130 1722,90 1740,40", 5.5, "#33324a", 0.5), ("1735,140 1765,100 1790,60", 5.0, "#2e2c42", 0.5),
    ("1775,150 1810,115 1840,80", 5.0, "#2e2c42", 0.45), ("1530,140 1548,112 1572,92", 4.0, "#2e2c42", 0.5),
)
SKULL = ("1402,150 1410,141 1424,137 1440,138 1452,146 1456,160 1452,178 1446,196 1444,212 1438,226 1428,236 1418,232 1410,222 "
         "1407,208 1404,196 1400,180 1399,164")
BALL = "1505,262 1510,250 1522,246 1536,250 1543,262 1540,274 1528,280 1514,278"
RUFF = ("1380,306 1410,286 1440,280 1470,282 1500,290 1530,284 1560,280 1600,286 1630,300 1650,330 1655,370 1648,410 1630,440 "
        "1600,462 1570,480 1540,496 1500,506 1460,510 1420,506 1385,492 1356,470 1340,440 1338,400 1348,360 1362,326")
# feathers: (spine root -> tip, width, body colour, pale edge colour)
PALE_A, BODY_A = "#9088a6", "#5a5068"
PALE_B, BODY_B = "#7e7496", "#52465e"
PALE_C, BODY_C = "#5e5474", "#3e3450"
FEATHERS = (
    # row D: short feathers under the chin and the ball
    ("1450,284 1436,296 1420,312", 9, BODY_B, PALE_B), ("1475,286 1466,302 1455,320", 9, BODY_B, PALE_B),
    ("1500,290 1496,308 1490,326", 9, BODY_B, PALE_B), ("1528,288 1528,306 1526,326", 9, BODY_C, PALE_B),
    ("1556,284 1560,302 1562,322", 9, BODY_C, PALE_C), ("1585,286 1594,302 1600,320", 9, BODY_C, PALE_C),
    ("1612,292 1624,306 1634,322", 8, BODY_C, PALE_C),
    # row C: the centre and right, pointing down
    ("1610,298 1626,322 1640,350 1650,380", 11, BODY_C, PALE_C), ("1585,300 1594,335 1606,370 1620,400 1632,424", 12, BODY_C, PALE_C),
    ("1560,306 1562,345 1568,385 1578,425 1590,455", 13, BODY_C, PALE_C),
    ("1535,312 1530,350 1530,395 1536,440 1546,478", 14, BODY_C, PALE_B),
    ("1510,318 1500,350 1496,390 1500,430 1508,470", 14, BODY_B, PALE_B),
    ("1555,400 1560,440 1570,474", 11, BODY_C, PALE_C), ("1520,400 1518,440 1524,480", 11, BODY_C, PALE_B),
    # row B: the middle, fanning down to the left
    ("1470,400 1462,435 1466,470 1476,498", 12, BODY_B, PALE_B), ("1432,410 1420,440 1418,470 1424,492", 11, BODY_B, PALE_A),
    ("1445,380 1425,405 1410,432 1404,455", 12, BODY_B, PALE_A),
    ("1490,320 1470,347 1460,380 1457,420 1458,460 1463,493", 14, BODY_B, PALE_A),
    ("1477,313 1457,337 1440,367 1430,400 1427,413", 14, BODY_B, PALE_A),
    # row A: the long pale feathers at the upper left, over the fan
    ("1400,370 1377,387 1363,403 1360,417", 10, BODY_A, PALE_A), ("1410,345 1380,360 1352,380 1330,404", 11, BODY_A, PALE_A),
    ("1377,330 1340,343 1310,370", 10, BODY_A, PALE_A), ("1463,310 1437,327 1417,350 1400,377", 13, BODY_A, PALE_A),
    ("1420,300 1385,300 1350,310 1318,326", 11, BODY_A, PALE_A), ("1437,317 1400,323 1367,337 1337,357", 12, BODY_A, PALE_A),
)


def feather(c, spec, w, body, pale, seed):
    """One inked feather: a tapered pale shape (root narrow, widest at a third, pointed tip); the darker body laid
    over it a little to one side so a pale edge shows; an ink line down the dark side and a thin rachis."""
    q = K(spec, F4)
    c.drawPath(stroke_path(q, w, 0.3, 0.0, 0.34), paint(pale, 0.72, None, None, 1.2))
    P_, C, E = q
    rg = rng_for("s08feather", seed)
    off = np.array([1.5, 1.9]) * (w / 20.0) * (1.0 if rg.rand() < 0.75 else -1.0)
    c.drawPath(stroke_path((P_ + off, C, E), w * 0.8, 0.3, 0.0, 0.36), paint(body, 0.95, None, None, 0.9))
    pencil(c, (P_ + off * 3.4, C, E), 1.2, INKB, a=0.6, w0=0.3, w1=0.2, seed=("fe", seed))
    pencil(c, (P_ + off * 0.6, C, E), 0.7, INKB, a=0.3, w0=0.3, w1=0.2, seed=("fr", seed))


def ryuk3(c):
    # ---- the dark body between head, arm band and ruff
    fill(c, P("1440,230 1500,236 1560,250 1640,268 1668,262 1672,300 1640,312 1560,302 1500,302 1450,294 1436,262", F4), "#14121e",
         a=0.95, blur=3.0)
    # ---- the ruff: a dark mauve mass, darker to the right, then the feathers row by row
    r_ = P(RUFF, F4)
    c.drawPath(r_, paint(shader=lin(A(1500, 288, F4), A(1525, 495, F4), ["#5e5068", "#4e4258", "#42364a", "#3a2e3c"]), blur=5.0))
    with clip(c, r_):
        wash(c, "1580,286 1640,300 1658,370 1645,430 1600,450 1585,370", "#3c3447", a=0.65, blur=8, **K4)
        wash(c, "1440,440 1480,430 1540,450 1560,492 1470,500", "#4a3840", a=0.5, blur=8, **K4)
    with clip(c, r_):
        wash(c, "1340,400 1380,330 1420,320 1410,400 1390,470 1350,470", "#7c5c6a", a=0.5, blur=8, **K4)
    # the olive roots under the ruff (no paper shows between ruff and trunk)
    wash(c, "1520,470 1600,450 1650,420 1690,470 1680,545 1560,550 1515,512", "#221f16", a=0.92, blur=5, **K4)
    for s_ in ("1497,476 1543,450 1590,430 1623,420", "1523,496 1570,470 1610,450 1643,443", "1590,496 1617,476 1650,463",
               "1540,530 1580,505 1630,490 1670,486"):
        L(c, s_, 8.0, "#4a4434", a=0.6, w0=0.5, w1=0.3, blur=1.2, **K4)
        pencil(c, s_, 1.2, INKB, a=0.6, **K4)
    for i, (spec, w, body, pale) in enumerate(FEATHERS):
        feather(c, spec, D(w * 2.1, F4), body, pale, i)
    pencils(c, [("1520,327 1523,360 1520,400", 1.6, 0.6),
                ], 1.6, INKB, **K4)
    # ---- the hair: night-black mass over the old blue one, typed spikes with pale edges
    h_ = P(HAIR, F4)
    c.drawPath(h_, paint(a=0.95, shader=lin(A(1420, 40, F4), A(1800, 140, F4), ["#1e1a2a", "#07060f", "#100e1c", "#14141f"]),
                         blur=9.0))
    for i, (spec, w, col_, a_) in enumerate(SPIKES):
        q = K(spec, F4)
        c.drawPath(stroke_path(q, D(w, F4) * 1.9, 0.9, 0.0, 0.2), paint(col_, a_ * 0.8, None, None, 1.6))
        P_, C, E = q
        c.drawPath(stroke_path((P_ + np.array([2.0, 0.8]), C, E), D(w, F4) * 1.25, 0.9, 0.0, 0.2), paint("#100e1c", a_, None, None, 1.2))
    # ---- arm band and the splayed hand behind the shoulder
    L(c, "1516,182 1538,196 1559,215 1581,225 1602,236 1613,250", 10.0, "#34324a", a=0.7, w0=0.5, w1=0.6, blur=1.5, **K4)
    L(c, "1518,180 1540,193 1561,212 1583,222 1603,233", 3.5, "#5a586e", a=0.4, w0=0.4, w1=0.4, blur=1.2, **K4)
    fill(c, P("1611,228 1624,222 1640,228 1642,244 1630,254 1616,250", F4), "#44435a", a=0.8, blur=1.6)
    for s_ in ("1621,228 1613,209 1605,193", "1629,232 1631,209 1629,188", "1636,234 1643,215 1654,193"):
        L(c, s_, 7.0, "#4c4a62", a=0.6, w0=1.0, w1=0.3, peak=0.1, blur=1.3, **K4)
    # ---- the face: dark planes, the socket, the red eye, the grin, the pale lobes
    fill(c, P("1440,226 1456,214 1464,226 1462,246 1458,262 1448,256 1440,244", F4), "#1c1a24", blur=1.0)
    sk = P(SKULL, F4)
    c.drawPath(sk, paint(shader=lin(A(1404, 150, F4), A(1450, 225, F4), ["#3a3642", "#302c38", "#26232b"]), blur=0.8))
    with clip(c, sk):
        fill(c, P("1408,150 1416,146 1424,150 1426,162 1420,172 1411,170 1407,160", F4), "#6c6a7c", a=0.85, blur=1.4)
        fill(c, P("1432,155 1440,152 1446,160 1446,180 1444,200 1438,210 1433,200 1434,178", F4), "#5a5868", a=0.85, blur=1.2)
        fill(c, P("1405,176 1414,172 1428,176 1436,186 1436,198 1426,204 1412,202 1405,194", F4), "#16141c", blur=1.0)
        fill(c, P("1421,202 1432,200 1442,206 1440,218 1430,222 1422,214", F4), "#55525f", a=0.85, blur=1.2)
        fill(c, P("1408,206 1416,204 1420,214 1426,226 1420,230 1411,222", F4), "#5e5c6a", a=0.8, blur=1.0)
    pool(c, sk, "#141218", w=3.5, a=0.6, blur=1.2)
    ex, ey = A(1418, 189, F4)
    with glow_layer(c, 5.0, 0.8):
        fill(c, ellipse(ex, ey, 7.0, 9.0), "#e0283c")
    fill(c, ellipse(ex, ey, 4.6, 6.6, -8), "#d23848", blur=0.6)
    fill(c, ellipse(ex + 0.6, ey - 0.8, 2.2, 3.4, -8), "#ff7078", blur=0.6)
    pencils(c, [("1410,209 1409,220 1421,229 1427,236", 2.2, 0.9)], 2.0, "#b8b4c0", **K4)          # the grin
    for s_ in ("1412,218 1414,223", "1417,222 1418,227", "1422,226 1423,231"):                    # teeth
        pencil(c, s_, 1.0, "#1a1820", a=0.8, **K4)
    pencils(c, [("1402,150 1410,141 1424,137 1440,138 1452,146 1456,160", 1.6, 0.85), ("1399,164 1400,180 1404,196 1407,208", 1.4, 0.8),
                ("1456,160 1452,178 1446,196 1444,212 1438,226", 1.4, 0.75), ("1428,176 1432,166 1432,156", 1.0, 0.6)], 1.4, INKB, **K4)
    for spec, col_ in (("1462,244 1464,226 1470,212 1478,206 1480,216 1476,232 1470,244", "#9a94a4"),
                       ("1456,262 1464,258 1474,262 1478,272 1474,282 1464,282 1458,274", "#8f8898"),
                       ("1481,140 1490,136 1498,142 1500,152 1494,160 1484,156", "#4a4858")):
        p = P(spec, F4)
        fill(c, p, col_, a=0.95, blur=0.8)
        pool(c, p, "#2a2832", w=3.0, a=0.5, blur=1.2)
    # ---- the shoulder ball
    fill(c, P("1497,250 1506,243 1518,244 1522,254 1512,262 1500,260", F4), "#8a5c62", a=0.75, blur=1.2)
    b_ = P(BALL, F4)
    c.drawPath(b_, paint(shader=lin(A(1512, 250, F4), A(1538, 278, F4), ["#a79aa6", "#867a85", "#5c5260"]), blur=0.8))
    pool(c, b_, "#2a2630", w=3.0, a=0.55, blur=1.2)
    pencil(c, "1505,262 1510,250 1522,246 1536,250 1543,262 1540,274 1528,280 1514,278 1505,262", 1.3, INKB, a=0.8, **K4)
