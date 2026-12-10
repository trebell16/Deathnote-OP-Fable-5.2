"""Shot 25 (frames 2985..3016): white paper; a pen draws a thick ink line, a close-up of the paper's edge, a red-tinted flash of the nib, then the black nib point touching the paper with red ink. close-up), 3005 (red picture), 3012 (nib)."""
import math

from dn import *
import skia


LINE_K = 0.6235
PAPER_EDGE = ("0,272,6 45,350,8 91,432,9 136,509,10 182,591,11 227,673,11 273,755,12 318,836,12 364,918,13 "
              "409,991,13 445,1064,13 458,1090,13")


def line_y(x):
    return LINE_Y150 + LINE_K * (x - 150)


LINE_Y150 = 87.0
LINE_DY = {2990: 3.8, 2991: 3.8, 2992: 4.8, 2993: 5.2, 2994: 3.0, 2995: 0.8, 2996: -1.0, 2997: -3.5, 2998: -5.5, 2999: -5.5}


def line_w(x):
    """full width across the line at x (the column thickness, less the soft edge, over the slope's stretch)"""
    return max(6.0, (36.0 + 0.093 * (x - 150.0)) / math.sqrt(1.0 + LINE_K * LINE_K))


def grain(c, seed, a=0.10, scale=0.9):
    c.drawPaint(paint(shader=noise(scale, scale, 2, seed, kind="turb"), a=a, blend="overlay"))


PAPER_COL = "#e7e5e6"
FRAME = rect(-10, -10, 1940, 1100)
# penumbra towards the top right corner: axis from the bright paper at (1250,700) up to (1619,-119)
TR_SHADE = lin((1250, 700), (1619, -119),
               ["#00000000", "#00000008", "#00000021", "#000000ab", "#000000d1"],
               [0.0, 0.2, 0.4, 0.78, 1.0])
TR_EDGE = path("700,-10! 900,28 1100,60 1300,93 1500,128 1700,160 1960,192! 1960,-10!")
# the band above that edge is darkest around x 1000..1300 (further right the corner penumbra already is dark)
TR_BAND = lin((700, 0), (1960, 0), ["#00000000", "#00000033", "#00000047", "#0000001f", "#00000000"],
              [0.0, 0.2, 0.36, 0.52, 0.66])
# shadow towards the bottom left corner: axis square to the paper edge, from (900,560) to (21,1037)
BL_SHADE = lin((900, 560), (21, 1037),
               ["#00000000", "#0000000a", "#00000040", "#000000ad", "#000000d1"],
               [0.0, 0.3, 0.47, 0.85, 1.0])
# ... which weakens up the paper edge (full at y 1000, about half at the top)
BL_FADE = lin((0, 150), (0, 1000), ["#00000073", "#00000099", "#000000bf", "#000000ff"], [0.0, 0.3, 0.6, 1.0])
EDGE_SIDE = path("-10,262! 0,272 45,350 91,432 136,509 182,591 227,673 273,755 318,836 364,918 409,991 445,1064 "
                 "458,1090! -10,1090!")


def paper_ab(c):
    fill(c, FRAME, PAPER_COL)
    fill(c, FRAME, "#000000", shader=TR_SHADE)
    fill(c, TR_EDGE, "#000000", shader=TR_BAND, blur=16)
    fill(c, TR_EDGE, "#000000", a=0.10, blur=16)
    with layer(c):
        fill(c, FRAME, "#000000", shader=BL_SHADE)
        fill(c, FRAME, "#000000", shader=BL_FADE, blend="dstin")
    # the surface left of the paper edge is a step darker + the edge line
    fill(c, EDGE_SIDE, "#000000", a=0.09, blur=30)
    taper(c, PAPER_EDGE, color="#58565a", a=0.6, blur=3)
    grain(c, 7.0, 0.05)


# drawings land on 2990 (held 2991, 2992 = smear), 2993 (held 2994 = smear), 2995 / 2996; gone from 2997
TIP_X = Track([(2989, 300.0), (2990, 488.0), (2992.45, 495.0), (2992.55, 915.0), (2994.45, 925.0),
               (2994.55, 1570.0), (2996, 1625.0), (2996.9, 1700.0), (2997, 2300.0)])
# body top (x, y) and width; 2990 (280,0)..tip, 2993 (560,0)..tip, 2995/96 vertical rod x 1530..1700
BODY_TOP = Track([(2990, (295.0, -10.0, 50.0)), (2992.45, (305.0, -10.0, 52.0)), (2992.55, (681.0, -10.0, 86.0)),
                  (2994.45, (690.0, -10.0, 90.0)), (2994.55, (1610.0, -10.0, 180.0)),
                  (2996, (1640.0, -10.0, 200.0))])


def ink_line(c, f):
    tx = TIP_X(f)
    x0 = -60.0
    x1 = min(tx, 2050.0)
    p0 = (x0, line_y(x0))
    p1 = (x1, line_y(x1))
    # colour along the line: dry grey-brown far behind, red-brown near the tip (fresh)
    if f < 2992.5:
        k = max(0.0, 1.0 - 170.0 / max(x1 - x0, 1.0))
        sh = lin(p0, p1, ["#8a8486", "#7a6a70", "#a01535"], [0, k, 1.0])
    elif f < 2994.5:    # 2993/2994: the whole visible line is fresh red
        sh = lin(p0, p1, ["#8a2a40", "#9a1535", "#a01535"], [0, 0.5, 1.0])
    elif f < 2997:
        sh = lin(p0, p1, ["#8e8a8c", "#5e5a5c", "#544a4e", "#5a2232", "#4d1626"], [0, 0.35, 0.6, 0.8, 1.0])
    else:
        sh = lin((0, line_y(0)), (1920, line_y(1920)), ["#908e8f", "#655c5f", "#504548", "#3d262e", "#4a1b2a"],
                 [0, 0.2, 0.45, 0.75, 1.0])
    # width grows towards the camera (lower right): ~40 px at x 300 (2990), ~70 at x 900, ~75 near the tip at 1600
    spec = "%.1f,%.1f,%.1f %.1f,%.1f,%.1f" % (p0[0], p0[1], line_w(x0), p1[0], p1[1], line_w(x1))
    fill(c, taper_path(spec), shader=sh, blur=1.5)
    with clip(c, taper_path(spec)):
        c.drawPaint(paint(shader=noise(0.35, 0.35, 2, 3.0, kind="turb"), a=0.35, blend="overlay"))


def pen(c, f):
    """dark rounded pen body (2995: vertical rod x 1530..1700, rounded end at y ~1060), dull red bands,
    a pale highlight down its right side; motion-blurred while it travels."""
    if not (2990 <= f < 2997):
        return
    tx = TIP_X(f)
    bx, by, bw = BODY_TOP(f)
    dark0 = f >= 2994.5
    tip = (tx + 20, line_y(tx) + 70) if dark0 else (tx + 5, line_y(tx) + 8)
    body = taper_path("%.1f,%.1f,%.1f %.1f,%.1f,%.1f" % (bx, by, bw, tip[0], tip[1], bw * 0.8))
    dark = f >= 2994.5          # 2990..2994 the body is pale and translucent, 2995/96 dark and in focus
    with layer(c, a=0.92 if dark else 0.55, blur=4 if dark else 8):
        fill(c, body, "#2e2a2c" if dark else ("#7a7276" if f < 2992.5 else "#d24a6a"))
        if not dark:
            stroke(c, body, "#8a2440", 8, a=0.7, closed=True)
        with clip(c, body):
            dx, dy = tip[0] - bx, tip[1] - by
            L = math.hypot(dx, dy)
            ang = math.degrees(math.atan2(dy, dx)) + 90
            for k in range(60, int(L) - 60, 120):
                t = k / L
                fill(c, ellipse(bx + dx * t, by + dy * t, bw, 26, ang), "#9a3550", a=0.6, blur=6)
            nx, ny = -dy / L, dx / L
            hl = "%.1f,%.1f,%.1f %.1f,%.1f,%.1f" % (bx - nx * bw * 0.3, by - ny * bw * 0.3, bw * 0.18,
                                                      tip[0] - nx * bw * 0.28, tip[1] - ny * bw * 0.28, bw * 0.1)
            taper(c, hl, color="#d8d0d4", a=0.6, blur=6)
    if not dark:
        fill(c, circle(tx + 4, line_y(tx) + 4, 32), "#4a2a35", a=0.85, blur=5)


GLOW = {2991: (0.17, 1.0, 0.07, 0.0), 2992: (0.55, 1.0, 0.24, 0.0), 2993: (0.80, 1.0, 0.35, 0.0),
        2994: (0.51, 1.0, 0.17, 0.3), 2995: (0.18, 0.45, 0.0, 1.0), 2996: (0.13, 0.45, 0.0, 0.75), 2997: (0.0, 1.0, 0.0, 0.1)}
FLARE_C, FLARE_RY, FLARE_RX = (1170.0, -40.0), 400.0, (380.0, 820.0)      # centre, reach down, reach left / right
FLARE_COL = "#e0405e"            # 2993 at the flare's heart: (198, 72, 101) over paper (94, 93, 92) = 0.8 of this


def glow(c, f):
    g = GLOW.get(int(round(f)))
    if g is None:
        return
    fl, size, band, streak = g
    if band > 0:
        # the weak band across the top: stronger at the left, a dip at x ~800
        fill(c, path("-200,-200! 760,-200! 760,300! 400,410! -200,440!"), "#ff96aa", a=band, blur=70)
        fill(c, path("900,-200! 2100,-200! 2100,400! 900,360!"), "#ff96aa", a=band * 0.5, blur=70)
    if fl > 0:
        sh = rad(FLARE_C, FLARE_RY * size, [col(FLARE_COL, fl), col(FLARE_COL, fl * 0.6), col(FLARE_COL, fl * 0.24),
                                            col(FLARE_COL, 0.0)], [0.0, 0.47, 0.77, 1.0])
        for x0, x1, rx in ((-200.0, FLARE_C[0], FLARE_RX[0]), (FLARE_C[0], 2200.0, FLARE_RX[1])):
            with clip(c, rect(x0, -200.0, x1 - x0, 1400.0)):
                with xf(c, sx=rx / FLARE_RY, about=FLARE_C):
                    c.drawPaint(paint(shader=sh))
    if streak > 0:
        # pink glare streak crossing towards the pen (2995: (1000,0) .. (1720,260))
        taper(c, "1000,10,10 1350,120,40 1720,260,30", color="#f07090", a=0.6 * streak, blur=18)


ARC = "1446,0! 1480,28 1560,108 1640,196 1720,279 1800,368 1880,468 1920,518 1940,545"
CORNER = path(ARC + "! 1960,-20! 1446,-20!")
CURL = "1673,244,2 1683,278,7 1694,320,10 1704,360,12 1713,400,14 1722,460,16 1729,520,17 1733,600,18 1733,665,17 1731,705,14"
WEDGE_A, WEDGE_B = (1000, 1011), (1750, 686)
BAND_A, BAND_B = (1250, 998), (1750, 808)


def _on(a, b, x):
    """y at x on the straight line through the points a and b"""
    return a[1] + (b[1] - a[1]) * (x - a[0]) / float(b[0] - a[0])


WEDGE_L, WEDGE_R = (800.0, _on(WEDGE_A, WEDGE_B, 800)), (1960.0, _on(WEDGE_A, WEDGE_B, 1960))
WEDGE = poly("%.1f,%.1f %.1f,%.1f 1960,1100 800,1100" % (WEDGE_L + WEDGE_R))
WEDGE_BAND = poly("%.1f,%.1f %.1f,%.1f 1960,%.1f 800,%.1f"
                  % (WEDGE_L + WEDGE_R + (_on(BAND_A, BAND_B, 1960), _on(BAND_A, BAND_B, 800))))
CONE_LB = (660 + (660 - 800) / (1056 - 922.0) * (1110 - 1056), 1110.0)
CONE_RB = (1120 + (1120 - 1180) / (1049 - 930.0) * (1110 - 1049), 1110.0)
CONE = poly("1503,219 1450,271 800,922 660,1056 %.1f,%.1f %.1f,%.1f 1120,1049 1180,930 1510,272 1532,233"
            % (CONE_LB + CONE_RB))
NIB_LINES = ["1530,236,6 1580,170,14 1640,90,20 1700,10,24 1712,-10,24", "1560,180,2 1620,110,10 1700,30,16 1760,-10,18"]


def paper_ce(c, seed):
    c.drawPaint(paint("#e9e8e9"))
    c.drawPaint(paint(shader=noise(0.012, 0.012, 3, seed), a=0.06, blend="mul"))
    grain(c, seed + 1, 0.10)


def pic_c(c):
    paper_ce(c, 11.0)
    taper(c, CURL, color="#a2a2a0", blur=3)
    fill(c, CORNER, "#0f0c10")
    fill(c, WEDGE, "#141613")
    # grey band along the wedge's edge (two palette greys, left to right), then the thin dark line of the edge itself
    fill(c, WEDGE_BAND, shader=lin((1200, 0), (1900, 0), ["#4a4a47", "#434542"]), blur=1.5)
    stroke(c, line(*(WEDGE_L + WEDGE_R)), "#2e2e2c", 4.0, a=0.9)


# the red cone of 3005: its left edge read where it crosses the grid lines x 700 and x 1000, its right edge where it
# crosses y 920 and y 1040; the corner where it turns into the rod (1055,667) and the corner under the pale strip
# (1217,865); both edges run on at their slope to y 1090 below the frame.
D_CONE = poly("%.1f,1090 700,1020 1000,720 1055,667 1217,865 1190,920 1132,1040 %.1f,1090"
              % (700 + (700 - 1000) / (1020 - 720.0) * (1090 - 1020),
                 1132 + (1132 - 1190) / (1040 - 920.0) * (1090 - 1040)))


def pic_d(c):
    c.drawPaint(paint("#ece4e8"))
    c.drawPaint(paint(shader=noise(0.012, 0.012, 3, 11.0), a=0.05, blend="mul"))
    grain(c, 12.0, 0.08)
    c.drawPaint(paint(shader=rad((1450, 420), 760, ["#f4c4d0", "#f2c8d260", "#f0d0d800"], [0, 0.55, 1.0])))
    taper(c, "1731,612,12 1731,640,20 1730,710,24 1727,785,28 1720,860,34 1712,935,42 1702,1010,50 1694,1085,56",
          color="#d88ea6", a=0.68, blur=7)
    # a paler veil beside its lower half, on the left
    taper(c, "1702,850,4 1694,910,22 1684,970,32 1674,1030,38 1666,1085,42", color="#e0a4b6", a=0.32, blur=9)
    fill(c, CORNER, shader=lin((1500, 0), (1900, 300), ["#a0284a", "#b8506a"]), blur=4)
    fill(c, D_CONE, shader=lin((800, 1080), (1100, 700), ["#5a0414", "#6d051a", "#8a0c26"]), blur=1.5)
    rod = path("1062,664! 1650,272! 1800,217! 1960,128! 1960,394! 1900,433! 1800,489! 1650,610! 1500,689! 1350,795! 1160,920!")
    fill(c, rod, shader=lin((1500, 420), (1560, 640), ["#8a0a28", "#9a0f30", "#b01c40"]), blur=1.5)
    fill(c, path("1350,797! 1500,691! 1650,612! 1800,491! 1960,400! 1960,424! 1800,514! 1650,632! 1500,702! 1350,808!"),
         "#e6a6b6", a=0.85, blur=2)
    stroke(c, path("1350,818! 1500,713! 1650,641! 1800,525! 1960,440!"), "#9a0f30", 20, a=0.9, blur=2)
    fill(c, path("1560,262! 1650,193! 1800,175! 1900,99! 1960,62! 1960,128! 1800,217! 1650,272!"), "#e6a6b6", a=0.9, blur=2)
    taper(c, "1690,250,3 1800,185,10 1920,118,12", color="#e0a0b0", a=0.6, blur=3)


NIB_TIP = Track([(3007, (1500.0, 285.0)), (3008, (1505.0, 276.0)), (3009, (1517.0, 250.0)), (3010, (1523.0, 242.0)),
                 (3011, (1525.0, 240.0)), (3012, (1527.0, 242.0)), (3014, (1529.0, 238.0)), (3016, (1531.0, 234.0))])
RED_END = Track([(3007, 1150.0), (3008, 509.0), (3009, 497.0), (3010, 483.0), (3011, 427.0), (3013, 425.0),
                 (3014, 385.0), (3015, 365.0), (3016, 301.0)])


def pic_e(c, f):
    paper_ce(c, 11.0)
    taper(c, "1672,252,3 1679,273,6 1691,315,7.5 1698,357,8 1708,398,10 1715,440,11 1719,482,11 1725,523,11 "
             "1729,565,10 1732,607,8 1734,651,5 1733,700,1", color="#8a8a8c", a=0.7, blur=3)
    taper(c, "1719,482,4 1725,523,10 1729,565,15 1732,607,19 1734,651,23 1732,701,27 1727,755,31 1722,805,35 "
             "1716,855,40 1708,905,46 1700,955,52 1691,1005,58 1681,1085,64", color="#9c9c9e", a=0.6, blur=6)
    fill(c, CORNER, "#100a11")
    tx, ty = NIB_TIP(f)
    with xf(c, tx - 1527.0, ty - 242.0):
        taper(c, NIB_LINES[0], color="#18171a")
        taper(c, NIB_LINES[1], color="#6a696c", a=0.8)
        fill(c, CONE, shader=lin((900, 1000), (1450, 350), ["#121211", "#181817", "#201e1f", "#2a2224"]), blur=1.5)
        with clip(c, CONE):
            c.drawPaint(paint(shader=noise(0.05, 0.05, 3, 5.0, kind="turb"), a=0.45, blend="screen"))
            y_end = RED_END(f)
            red = path("1560,180! 1560,%.0f! 1300,%.0f! 1300,180!" % (y_end - 30, y_end + 40))
            fill(c, red, shader=lin((1520, 250), (1380, y_end), ["#6c001e", "#6d021b", "#6d021b00"]), blur=10)


MIXES = {2992: (2991, 2993, 0.39), 2994: (2993, 2995, 0.29), 2997: (2996, 2998, 0.75),
         3006: (3005, 3008, 0.22), 3007: (3005, 3008, 0.68)}


BLOOM25 = {3005: 1.0, 3006: 0.97, 3007: 0.78}
SPARKLE25 = {3007: 0.55, 3008: 0.75, 3009: 0.22, 3010: 0.05}


def bloom25(c, f):
    k = BLOOM25.get(int(round(f)), 0.0)
    if k > 0:
        g = lambda v: col("#%02x%02x%02x" % ((int(round(26 * v * k)),) * 3))
        c.drawPaint(paint(shader=rad((1420, 230), 650, [g(1.0), g(0.98), g(0.67), g(0.3), g(0.0)],
                                     [0.0, 0.23, 0.615, 0.8, 1.0]), blend="add"))
    s = SPARKLE25.get(int(round(f)), 0.0)
    if s > 0:
        c.drawPaint(paint(shader=rad((1840, 36), 230, [col("#ffffff", s), col("#ffd0e0", s * 0.9), col("#ff90b0", s * 0.45),
                                                     col("#ff90b0", 0.0)], [0.0, 0.3, 0.6, 1.0])))


def draw(c, f, ctx):
    m = MIXES.get(int(f)) if f == int(f) else None
    if m is None:
        _draw1(c, f, ctx)
        glow(c, f)
        bloom25(c, f)
        return
    _draw1(c, float(m[0]), ctx)
    with layer(c, a=m[2]):
        _draw1(c, float(m[1]), ctx)
    glow(c, f)
    bloom25(c, f)


def _draw1(c, f, ctx):
    if f < 3000:
        paper_ab(c)
        if f >= 2990:
            with xf(c, ty=LINE_DY.get(int(round(f)), -5.5)):
                ink_line(c, f)
                pen(c, f)
    elif f < 3003.5:
        pic_c(c)
    elif f < 3004.5:
        pic_c(c)
        with layer(c, a=0.52):
            pic_d(c)
        c.drawPaint(paint("#ffffff", 0.29))
    elif f < 3007:
        pic_d(c)
    else:
        pic_e(c, f)
