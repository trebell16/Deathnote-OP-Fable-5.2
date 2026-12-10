"""Shot 12: the distance (sky, the yellow horizon band, the far city, the pale plateau, the dark valley, the right ground), in frame-1600 screen coordinates. The far city is generated: rows of blocks along the street direction (rows are near horizontal this far away), block size and row pitch growing towards the viewer, tone thinning into the haze; each block is a pale ragged roof with a dark shade mark (mosaic), the tree lines / far blocks under the horizon are ragged strips (bands on a screen-space Face)."""
import math

from dn import *
import skia

from .s12_overlook_bg import Face, bands, blot, P

__all__ = ["draw_sky", "draw_far_city", "draw_valley", "draw_right_ground", "draw_horizon_haze", "draw_valley_smoke"]


ROOF_BAND = "#e0d9db"


def box(x0, y0, x1, y1, dy=0.0):
    """screen-space Face over a rectangle (right end dy lower): rows of marks along the far streets"""
    return Face((x0, y0), (x1, y0 + dy), (x1, y1 + dy), (x0, y1))


# ------------------------------------------------------------------------------------------- sky
def draw_sky(c):
    # pale sky, yellow band on the horizon (y ~68 at the left, sinking to ~110 at the right edge), pale ground
    c.drawRect(skia.Rect.MakeXYWH(0, 150, 1920, 930), paint(shader=lin((0, 150), (0, 560), ["#e2dab8", "#dcd4bc", "#d8ceb8",
                                                                                            "#cfc4ae", "#c0b29c"],
                                                                     [0, 0.2, 0.5, 0.8, 1])))
    c.drawRect(skia.Rect.MakeXYWH(0, 0, 1920, 151), paint(shader=lin((0, 0), (0, 150), ["#f3f3d8", "#f4f7c2", "#f7fea2",
                                                                                       "#e9e2a8", "#e2dab8"],
                                                                   [0, 0.22, 0.44, 0.6, 1])))
    # the sky is whiter over the centre
    fill(c, P("620,0 1320,0 1320,46 620,46"), "#f8f2ea", a=0.95, blur=16)
    # right third: the sky is greyer white and the band sits lower and paler
    fill(c, P("1180,0 1920,0 1920,100 1180,84"), shader=lin((1180, 0), (1500, 0), ["#f1efea00", "#f1efea"]), blur=10)
    stroke(c, path("1150,80 1400,90 1650,102 1920,114", closed=False), "#f8f7c0", 40, a=0.95, cap="butt", blur=11)
    fill(c, ellipse(1090, 78, 190, 13), "#fafc94", a=0.75, blur=9)
    fill(c, ellipse(330, 66, 330, 12), "#f6fe9a", a=0.5, blur=9)


# ------------------------------------------------------------------------------------------- horizon haze
HORIZON = "-40,68 300,70 700,75 1050,87 1300,101 1500,114 1700,124 1960,134"
HORIZON_LOW = "-40,100 300,102 700,108 1050,122 1300,138 1500,152 1700,162 1960,172"    # the same line, lower


def draw_horizon_haze(c, k=1.0, bleed=1.0):
    stroke(c, path(HORIZON_LOW, closed=False), "#ead862", 96, a=0.09 * k * bleed, cap="butt", blur=30)
    stroke(c, path(HORIZON, closed=False), "#f9fcac", 46, a=0.6 * k, cap="butt", blur=13)


# ------------------------------------------------------------------------------------------- generated town
def mosaic(c, region, y0, y1, seed, s0, s1, dens, roof, shade, ar=0.8, ash=0.75, slope=0.0, pitch=1.25, blur=0.6, p_roof=1.0,
           mark=0.5):
    """rows of blocks inside `region` between y0 (far) and y1 (near): each block a pale ragged roof with a dark
    shade mark under it or beside it.  s0 -> s1: block length; dens(x, y): chance that a block stands."""
    r = rng_for("s12mosaic", seed)
    b = region.getBounds()
    R, S = skia.Path(), skia.Path()
    y = float(y0)
    while y < y1:
        t = (y - y0) / float(y1 - y0)
        s = s0 + (s1 - s0) * t
        h = s * 0.5
        x = b.left() - r.random() * s
        while x < b.right():
            w = s * (0.6 + 1.4 * r.random())
            yy = y + slope * (x - 960) + (r.random() - 0.5) * h * 0.5
            d = dens(x, yy) if callable(dens) else dens
            if r.random() < d and region.contains(x + w / 2, yy):
                hh = h * (0.7 + 0.6 * r.random())
                j = lambda: (r.random() - 0.5) * 0.3 * h
                if r.random() < p_roof:
                    R.moveTo(x + j(), yy - hh / 2 + j())
                    R.lineTo(x + w + j(), yy - hh / 2 + j())
                    R.lineTo(x + w + j(), yy + hh / 2 + j())
                    R.lineTo(x + j(), yy + hh / 2 + j())
                    R.close()
                if r.random() < 0.75:
                    blot(S, x + w * (0.3 + 0.5 * r.random()), yy + hh * 0.55, w * mark * (0.6 + 0.8 * r.random()),
                         hh * (0.6 + 0.7 * r.random()), r, n=6, rough=0.55, rot=(r.random() - 0.5) * 40)
                if r.random() < 0.3:
                    blot(S, x + w + 1, yy, hh * 0.55, hh * 0.95, r, n=5, rough=0.5)
            x += w + s * 0.15 * (1 + 3 * r.random() ** 2)
        y += h * (pitch + 0.4 * r.random())
    fill(c, R, roof, a=ar, blur=blur)
    fill(c, S, shade, a=ash, blur=blur)


def cluster(c, bx, n, size, color, a, seed, blur=1.5, asp=0.6):
    """a typed mass (trees, a district) built from n ragged blots scattered in bx = (x0, y0, x1, y1)"""
    r = rng_for("s12cluster", seed)
    p = skia.Path()
    x0, y0, x1, y1 = bx
    for k in range(n):
        s_ = size[0] + (size[1] - size[0]) * r.random()
        blot(p, x0 + (x1 - x0) * r.random(), y0 + (y1 - y0) * r.random(), s_, s_ * asp * (0.7 + 0.6 * r.random()), r, n=6, rough=0.45,
             rot=(r.random() - 0.5) * 20)
    fill(c, p, color, a=a, blur=blur)


def _wave(k, lo=0.3):
    """districts: a slow seeded wave that thins the rows out into clumps with open ground between them"""
    return lambda x, y: lo + (1 - lo) * (0.5 + 0.5 * math.sin(x * 0.013 + y * 0.041 + k) * math.cos(x * 0.0047 - y * 0.027 + 2.3 * k)) ** 0.7


def _uwave(F, w):
    """the same wave for a Face: dens(u, v) from the screen position"""
    return lambda u, v: w(*F.pt(u, v))


PLATEAU = P("0,272 60,263 130,248 190,236 300,216 500,205 500,273 372,285 371,291 325,297 322,305 267,318 200,333 "
            "115,340 62,338 30,310 0,300")
VALLEY_TOP = "0,300 30,310 62,338 115,340 200,333 267,318 322,305 325,297 371,291 372,285 500,273"
FAR_LEFT = P("0,136 560,136 560,210 500,205 300,216 190,236 130,248 60,263 0,272")


def draw_far_city(c):
    w1, w2, w3 = _wave(1.0, 0.6), _wave(2.3, 0.3), _wave(4.1, 0.2)
    # the haze under the band is yellow-olive
    c.drawRect(skia.Rect.MakeXYWH(0, 84, 1920, 176), paint(shader=lin((0, 84), (0, 260), ["#e4dba6b0", "#e4dba600"])))
    # ... but the right half lies in pale grey-white haze
    fill(c, P("1230,116 1920,126 1920,290 1230,300"), "#eee9d8", a=0.62, blur=45)
    fill(c, P("1660,150 1920,150 1920,250 1660,250"), "#d6ccc4", a=0.45, blur=40)
    fill(c, P("1600,380 1920,360 1920,560 1600,560"), "#b4a892", a=0.5, blur=40)
    # ---- under the horizon: lines of trees and far blocks as ragged olive strips (left and centre), fainter right
    F = box(0, 92, 640, 142)
    fill(c, bands(F, 5, 201, th=0.8, run=(0.03, 0.14), gap=0.02, dens=lambda u, v: 0.85 * w1(*F.pt(u, v)), rag=0.5, sj=0.7, step=8),
         "#8f8444", a=0.4, blur=1.8)
    fill(c, bands(F, 8, 2011, th=0.5, run=(0.008, 0.03), gap=0.03, dens=0.4, rag=0.5, sj=1.0, step=6), "#6e6638", a=0.45, blur=1.0)
    cluster(c, (24, 132, 230, 166), 44, (22, 50), "#7e7438", 0.78, 11, blur=1.2)
    cluster(c, (230, 118, 420, 142), 16, (20, 40), "#8a7e40", 0.42, 16, blur=1.4)
    cluster(c, (90, 160, 160, 198), 8, (18, 34), "#877c40", 0.55, 12, blur=1.8)
    cluster(c, (236, 92, 350, 118), 8, (18, 34), "#968a4a", 0.3, 13, blur=2.2)
    F = box(640, 94, 1300, 236, 4)
    fill(c, bands(F, 10, 202, th=0.72, run=(0.02, 0.07), gap=0.03, dens=lambda u, v: 0.95 * w2(*F.pt(u, v)), rag=0.5, sj=0.9, step=8),
         "#a4984c", a=0.62, blur=2.0)
    cluster(c, (600, 96, 1300, 172), 70, (26, 60), "#958a46", 0.36, 18, blur=2.6, asp=0.5)
    cluster(c, (1170, 150, 1900, 330), 44, (20, 46), "#a09868", 0.26, 19, blur=3.0, asp=0.5)
    fill(c, bands(F, 14, 203, th=0.5, run=(0.008, 0.03), gap=0.04, dens=lambda u, v: 0.4 * w3(*F.pt(u, v)), rag=0.5, sj=1.0, step=6),
         "#857c4c", a=0.5, blur=1.2)
    F = box(1170, 240, 1330, 470)
    fill(c, bands(F, 13, 204, th=0.6, run=(0.08, 0.3), gap=0.08, dens=lambda u, v: 0.5 * w2(*F.pt(u, v)), rag=0.5, sj=0.8, step=8),
         "#9c9460", a=0.5, blur=1.5)
    F = box(1300, 126, 1920, 470, 10)
    fill(c, bands(F, 17, 205, th=0.6, run=(0.01, 0.05), gap=0.05, dens=lambda u, v: 0.5 * w3(*F.pt(u, v)), rag=0.5, sj=1.0, step=7),
         "#9c9678", a=0.36, blur=1.8)
    fill(c, bands(F, 26, 2051, th=0.5, run=(0.004, 0.014), gap=0.03, dens=lambda u, v: 0.35 * w2(*F.pt(u, v)), rag=0.5, sj=1.0, step=5),
         "#857f62", a=0.4, blur=1.0)
    fill(c, ellipse(1180, 130, 200, 50), "#eef08e", a=0.35, blur=40)
    # ---- far left: a mosaic of pale blocks with dark shade marks on a greyer ground
    fill(c, FAR_LEFT, "#d6cebe", a=0.8, blur=5)
    cluster(c, (0, 150, 540, 250), 34, (24, 50), "#a8a088", 0.4, 17, blur=2.0)
    mosaic(c, FAR_LEFT, 140, 264, 2, 11, 21, lambda x, y: w1(x, y), "#f1ece2", "#5a5842", ar=0.8, ash=0.8, slope=-0.04, p_roof=0.45, mark=1.0, pitch=1.45)
    # two far towers in the centre, a mass right of them, dashes of streets behind the big roof
    fill(c, path("888,202! 886,150 889,120 898,106! 915,105! 922,120 926,160 925,202!"), "#8a7c44", a=0.75, blur=2.2)
    fill(c, path("1243,150! 1242,100 1249,86! 1262,86! 1268,100 1268,150!"), "#9a8c50", a=0.65, blur=2.2)
    cluster(c, (972, 124, 1012, 160), 5, (16, 26), "#a0944e", 0.5, 15, blur=2.0)
    for spec in ("1200,409 1319,412 1318,422 1202,420", "1256,476 1300,478 1298,494 1258,492", "1250,310 1290,306 1292,322 1252,326"):
        fill(c, P(spec), "#7c7650", a=0.55, blur=1.6)
    # ---- right: hazy; clusters of small towers read at (1419..1537, 331..381) and (1556..1644, 350..419); pale
    # water / open ground
    fill(c, P("1340,120 1920,124 1920,330 1500,330 1400,240"), "#f4f0e2", a=0.3, blur=40)
    cluster(c, (1190, 326, 1660, 424), 64, (10, 26), "#7c7658", 0.5, 20, blur=1.2, asp=0.85)
    cluster(c, (1640, 380, 1900, 520), 26, (10, 24), "#857c64", 0.4, 21, blur=1.4, asp=0.7)
    tw = skia.Path()
    r = rng_for("s12towers")
    for (x, y, w, h) in ((1425, 350, 14, 30), (1444, 360, 16, 34), (1481, 362, 34, 40), (1512, 356, 14, 30), (1530, 366, 12, 26),
                         (1562, 384, 12, 40), (1577, 386, 11, 44), (1592, 388, 12, 42), (1609, 384, 19, 46), (1634, 388, 19, 62)):
        blot(tw, x, y, w * 1.15, h * 1.1, r, n=8, rough=0.3)
    fill(c, tw, "#7e7860", a=0.6, blur=1.3)
    for spec in ("1650,394 1700,424 1694,431 1648,402", "1725,430 1781,436 1770,446 1730,442", "1837,384 1900,381 1898,400 1840,398",
                 "1604,190 1616,190 1616,226 1604,226", "1740,480 1762,478 1760,512 1742,510", "1340,594 1372,590 1374,602"):
        fill(c, P(spec), "#8a846a", a=0.55, blur=1.6)
    for spec in ("1440,244 1480,241 1520,239 1553,239 1556,247 1520,250 1480,249 1440,249",
                 "1585,239 1620,237 1660,236 1692,239 1702,246 1698,258 1680,262 1640,262 1605,258 1588,250",
                 "1716,247 1740,248 1758,254 1754,268 1738,272 1722,266 1714,256",
                 "1772,252 1800,250 1832,252 1862,258 1858,270 1850,280 1815,284 1785,282 1770,272 1768,260",
                 "1878,292 1920,286 1920,302 1884,304"):
        fill(c, P(spec), ROOF_BAND, a=0.9, blur=2.0)
    fill(c, P("1170,150 1400,150 1400,420 1170,420"), "#ece6c0", a=0.45, blur=30)
    # ---- the pale plateau: a row of blocks along its upper edge, a town on its left end, marks at its lower edge
    fill(c, PLATEAU, shader=lin((0, 205), (0, 340), ["#dcd2c2", "#d6ccbc", "#c8bca8"]), blur=1.2)
    with clip(c, PLATEAU):
        fill(c, P("0,250 205,232 212,340 0,340"), "#bcb29c", a=0.6, blur=6)
        mosaic(c, P("0,250 210,232 215,340 0,340"), 254, 338, 6, 11, 19, 0.85, "#ece6da", "#5a5842", slope=-0.02, p_roof=0.4, mark=0.75,
               pitch=1.5)
        F = Face((190, 230), (500, 200), (500, 212), (190, 244))
        fill(c, bands(F, 2, 206, th=0.7, run=(0.02, 0.06), gap=0.02, dens=0.7, rag=0.5, sj=0.6, step=6), "#66624a", a=0.7, blur=0.8)
        F = Face((186, 310), (290, 296), (286, 318), (192, 336))
        fill(c, bands(F, 2, 207, th=0.7, run=(0.06, 0.14), gap=0.06, dens=0.7, rag=0.5, sj=0.6, step=6), "#56523c", a=0.75, blur=0.8)
    stroke(c, path(VALLEY_TOP, closed=False), "#b8ac94", 3, a=0.6, blur=1.5)


# ------------------------------------------------------------------------------------------- the dark valley
VALLEY = P(VALLEY_TOP + " 560,268 640,330 660,470 640,1080 0,1080")


def draw_valley_smoke(c):
    """the shadow spills softly over the plateau's lower edge at the left (the edge is hard only towards the right)"""
    fill(c, ellipse(70, 318, 130, 22, rot=4), "#3c2b12", a=0.6, blur=13)
    fill(c, ellipse(250, 322, 90, 12, rot=-12), "#4a3c22", a=0.35, blur=10)


def draw_valley(c):
    """the shadowed low town under the plateau: dark brown at the left, greyer in the haze at the centre, warm brown
    round Light's head where the light comes past the back towers; a few faint roofs"""
    fill(c, VALLEY, shader=lin((0, 290), (0, 1000), ["#544626", "#463618", "#44341c", "#3e3020", "#362c22"],
                               [0, 0.16, 0.4, 0.7, 1]), blur=1.5)
    with clip(c, VALLEY):
        fill(c, ellipse(40, 370, 90, 70), "#33260f", a=0.5, blur=30)
        fill(c, ellipse(350, 380, 160, 66), "#7c765c", a=0.9, blur=45)
        fill(c, ellipse(470, 332, 90, 36), "#8a8266", a=0.55, blur=28)
        fill(c, ellipse(330, 470, 160, 50), "#5c5642", a=0.5, blur=40)
        fill(c, ellipse(585, 345, 90, 95), "#86682e", a=0.85, blur=40)
        fill(c, ellipse(450, 500, 170, 85), "#4a3410", a=0.8, blur=45)
        F = box(0, 345, 520, 560, -30)
        fill(c, bands(F, 9, 208, th=0.5, run=(0.03, 0.1), gap=0.08, dens=0.22, rag=0.5, sj=0.9, step=9), "#2a200e", a=0.2, blur=3.5)
        fill(c, ellipse(20, 372, 120, 78), "#261a08", a=0.62, blur=34)
        for spec in ("86,408 138,404 138,412 88,417", "157,466 200,462 201,471 158,475", "428,392 505,377 506,384 430,399",
                     "436,404 520,394 521,401 438,411", "452,424 476,438 472,444 449,430", "333,492 390,490 388,514 336,516",
                     "281,426 295,424 296,434 282,436"):
            fill(c, P(spec), "#a49a7c", a=0.55, blur=2.2)
        for (x, y) in ((242, 446), (250, 470), (256, 476), (278, 490), (252, 515), (222, 300), (300, 312)):
            fill(c, ellipse(x, y, 3, 2.4), "#d8d0bc", a=0.7, blur=0.8)


# ------------------------------------------------------------------------------------------- right ground
def draw_right_ground(c):
    fill(c, P("1560,520 1920,520 1920,1080 1560,1080"),
         shader=lin((0, 520), (0, 1080), ["#bcae98", "#c2ab91", "#ab8d70", "#84654f", "#473427"], [0, 0.32, 0.6, 0.78, 0.95]), blur=14)
    F = box(1640, 650, 1920, 1080)
    with clip(c, P("1640,600 1920,600 1920,1080 1640,1080")):
        fill(c, bands(F, 9, 209, th=0.6, run=(0.1, 0.3), gap=0.1, dens=0.4, rag=0.5, sj=1.0, step=14), "#7a5c44", a=0.32, blur=5)
    # low dark roof right of the big roof, with five pale dots
    fill(c, path("1618,488! 1630,484! 1647,505! 1700,512 1757,522! 1750,532 1700,557 1662,575 1657,600! 1620,600!"), "#665c44", a=0.92, blur=1.5)
    for (x, y) in ((1650, 540), (1664, 543), (1682, 545), (1663, 558), (1679, 559)):
        fill(c, ellipse(x, y, 3.4, 3), "#cfc6ae", a=0.8, blur=0.6)
    for spec in ("1654,490 1662,474 1668,490", "1688,498 1696,486 1700,500"):
        fill(c, P(spec), "#5e563e", a=0.8, blur=0.8)
    # white scribbled patch (rail yard / pale roofs)
    r = rng_for("s12scribble")
    sc = skia.Path()
    for k in range(46):
        x = 1736 + 184 * r.random()
        y = 590 + 70 * r.random() - 0.1 * (x - 1736) * (r.random() - 0.2)
        blot(sc, x, y, 10 + 22 * r.random(), 5 + 9 * r.random(), r, n=6, rot=-14 + 20 * r.random())
    fill(c, sc, "#f4efe6", a=0.62, blur=1.6)
    for spec in ("1768,610 1800,622 1796,628 1766,616", "1820,590 1850,600 1846,606", "1840,640 1852,636 1856,646 1844,650"):
        fill(c, P(spec), "#6e5e4a", a=0.6, blur=1.0)
    # pale slab, dark dots, the cluster of pale boxes, their shadows
    fill(c, P("1756,722 1829,722 1820,742 1770,736"), "#dccbb0", a=0.9, blur=1.2)
    for (x, y) in ((1686, 730), (1702, 733), (1716, 744), (1736, 736), (1772, 724)):
        fill(c, ellipse(x, y, 4, 5), "#6a5440", a=0.7, blur=0.9)
    fill(c, P("1711,915 1856,930 1850,972 1716,960"), "#6e5038", a=0.6, blur=6)
    fill(c, P("1724,832 1770,838 1772,880 1728,878"), "#7a5e46", a=0.6, blur=4)
    fill(c, P("1670,782 1702,786 1702,806 1672,804"), "#e0d4c2", a=0.6, blur=1.8)
    fill(c, P("1697,824 1734,828 1734,915 1700,912"), "#dccfbe", a=0.6, blur=2.0)
    fill(c, P("1650,896 1806,910 1790,942 1694,920 1652,918"), "#d6c8b6", a=0.6, blur=2.4)
    fill(c, P("1622,960 1688,962 1680,1080 1622,1080"), "#d0c6ba", a=0.8, blur=3)
    for spec in ("1640,952 1680,958 1678,964 1640,960", "1640,985 1678,992 1676,998 1640,992"):
        fill(c, P(spec), "#7a6a5a", a=0.5, blur=1.2)
    fill(c, ellipse(1842, 874, 5, 14, rot=10), "#6e543c", a=0.6, blur=1.5)
    fill(c, P("1760,960 1920,940 1920,1080 1740,1080"), "#3e2a1e", a=0.22, blur=30)
