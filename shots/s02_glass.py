"""Shot 2 (frames 114..126): overhead view of Light lying across a glowing gold-and-white stained-glass floor."""
import math

from dn import *
import numpy as np
import skia

from . import s02_glass_fig2 as FIG      # the figure. The first drawing comes back with: from . import s02_glass_fig as FIG

draw_figure, FIG_ALL, WINDOW_L = FIG.draw_figure, FIG.FIG_ALL, FIG.WINDOW_L
FIG_DARK = getattr(FIG, "FIG_DARK", FIG.FIG_ALL)      # the dark masses only (the first drawing has no such shape)


KEY = 114
SHAKE = Track([(114, (0.0, 0.0)), (115, (0.0, 0.0)), (116, (-0.5, -0.4)), (117, (-0.8, -0.65)), (118, (0.3, -0.4)),
               (119, (3.1, 0.45)), (120, (4.5, 0.85)), (121, (2.4, 1.6)), (122, (1.35, 2.0)), (123, (-0.8, 2.6)),
               (124, (-2.9, 3.1)), (125, (-4.0, 3.3)), (126, (-4.0, 3.3))])

# ---------------------------------------------------------------------------------------- lattice
TW, TH = 525.0, 570.0
PIN = skia.Matrix()
PIN.setPolyToPoly([skia.Point(0, 0), skia.Point(3 * TW, 0), skia.Point(0, TH), skia.Point(3 * TW, TH)],
                  [skia.Point(124, 264), skia.Point(1699, 254), skia.Point(120, 829), skia.Point(1701, 830)])
CELLS = [(i, j) for j in (-1, 0, 1, 2) for i in (-1, 0, 1, 2, 3, 4)]

LEAD = "#858252"     # lead of the ring (between the panes, round the oval)
LEAD_B = "#827f6c"
LEAD_F = "#a8a38a"   # the lead square round the ring
LEAD_ARC = "#a4a06c" # the arcs beside the lens
LEAD_D = "#5f5930"   # their darker rims
BAND = "#f3f0ea"
GLASS = "#f6f5d6"    # pale glass
PALE = "#f3f2c6"     # pale pane of the ring
YEL = "#e2dc80"      # yellow pane of the ring
KX, KY = TW / 2.0, 139.0   # star knot, from the oval centre
MY = TH / 2.0              # the point M between two ovals of a column
OW = 3.0


def tint(c, cx, cy, rx, ry, colr, a=1.0):
    """Stain the glass (and the white bands) round a point: multiply by a colour that fades out to white."""
    with xf(c, cx, cy, sx=rx / 100.0, sy=ry / 100.0):
        fill(c, circle(0, 0, 100), shader=rad((0, 0), 100, [colr, colr, "#ffffff"], [0, 0.4, 1.0]), blend="mul", a=a)


def quad(a, b, w0, w1=None):
    """A straight band from a to b as a polygon (width w0 at a, w1 at b)."""
    w1 = w0 if w1 is None else w1
    dx, dy = b[0] - a[0], b[1] - a[1]
    n = math.hypot(dx, dy)
    nx, ny = -dy / n, dx / n
    return poly([(a[0] + nx * w0 / 2, a[1] + ny * w0 / 2), (b[0] + nx * w1 / 2, b[1] + ny * w1 / 2),
                 (b[0] - nx * w1 / 2, b[1] - ny * w1 / 2), (a[0] - nx * w0 / 2, a[1] - ny * w0 / 2)])


def chain(pts_, w):
    """A band along a polyline (constant width), as one path."""
    p = quad(pts_[0], pts_[1], w)
    for a, b in zip(pts_[1:-1], pts_[2:]):
        p = union(p, quad(a, b, w))
        p = union(p, circle(a[0], a[1], w / 2.0))
    return p


def plate(c, shape, colr=BAND, ow=OW, lead=LEAD_B):
    fill(c, shape, colr)
    stroke(c, shape, lead, 2 * ow, closed=True, join="round")


def inset(P, d):
    """Polygon P pulled in by about d px (towards its centroid)."""
    cx = sum(p[0] for p in P) / len(P)
    cy = sum(p[1] for p in P) / len(P)
    r = sum(math.hypot(p[0] - cx, p[1] - cy) for p in P) / len(P)
    k = max(0.2, 1.0 - d / r)
    return [(cx + (p[0] - cx) * k, cy + (p[1] - cy) * k) for p in P]


def rot180(P):
    return [(-x, -y) for x, y in P]


PANES = [
    ([(-50, -111.5), (-31, -116.5), (-20, -82.5), (-36, -75.5)], 1.0),                                   # P1  left V
    ([(-18, -120.5), (12, -120.5), (-4, -90.5)], 0.9),                                                   # P2  top triangle
    ([(24, -118), (50, -111), (38, -80.5), (9, -89)], 0.05),                                             # P3  right V
    ([(61, -99.5), (90, -69.5), (68, -51.5), (46, -73.5)], 0.45),                                        # P4
    ([(72, -36.5), (102, -51.5), (112.5, -32), (76.5, -11)], 0.4),                                       # P5  band, upper right
    ([(93, -6.5), (118, -9.5), (118, 17), (96, 12.5), (89, 3)], 0.1),                                    # P6  right triangle
    ([(73, 15.5), (118, 40.5), (110, 64.5), (71, 35.5)], 0.3),                                           # P7  band, lower right
    ([(52, 61.5), (71, 54.5), (96, 72.5), (96, 86.5), (76.5, 107.5), (59, 100.5), (50, 72.5)], 0.95),    # P8
    ([(11, 84.5), (33.5, 81), (52, 117), (38, 126.5), (26.5, 125)], 0.05),                               # P9  right V (bottom)
    ([(-1.5, 98.5), (15, 128.5), (-13, 128.5)], 0.1),                                                    # P10 bottom triangle
    ([(-34, 83.5), (-13, 88), (-23.5, 124), (-49, 117), (-44.5, 96)], 0.35),                             # P11 left V (bottom)
    ([(-87.5, 65.5), (-59.6, 58.5), (-50, 72.5), (-53, 90.5), (-67, 100.5), (-91, 78.5)], 0.0),          # P12
    ([(-108.4, 35.5), (-76, 18), (-70, 31), (-71, 49.5), (-105, 56.5), (-112, 43.5)], 0.05),             # P13 band, lower left
    ([(-115.4, -21.5), (-71, 0.5), (-116.6, 17)], 0.1),                                                  # P14 left triangle
    ([(-112, -41.5), (-101.4, -58.5), (-63, -38.8), (-71, -15.5)], 0.05),                                # P15 band, upper left
    ([(-95.6, -73.5), (-68, -101.5), (-51.4, -66.5), (-54, -54), (-67, -49.5)], 0.0),                    # P16
    ([(-120, -122.5), (-84, -119), (-82, -104), (-104, -86.5), (-119, -92.5)], 0.1),                     # corner, top left
    ([(76.5, -116.7), (116, -115.5), (118, -82), (101, -80.5), (76.5, -111)], 0.05),                     # corner, top right
    ([(96, 93.5), (120, 93.5), (120, 126.5), (82, 126.5)], -0.3),                                        # corner, bottom right
    ([(-121, 88), (-104, 86.5), (-71, 117), (-78, 128.5), (-121, 128.5)], -0.3),                         # corner, bottom left
]
_PANES = [(poly(P), y) for P, y in PANES]
CREAM = "#f2ead6"                        # the two lower corner panes (#f1e8d5, #f3ecd6)
FRAME = rect(-126, -133, 252, 266, 8)

N1, N2, N3, N4 = (-135.0, -242.0), (128.0, -238.0), (-128.0, 238.0), (135.0, 242.0)
NODE = {(-1, -1): N1, (1, -1): N2, (-1, 1): N3, (1, 1): N4}
RING_END = {(-1, -1): (-98, -30), (1, 1): (98, 30), (-1, 1): (-100, 40), (1, -1): (100, -40)}
BW, VBW, MW = 27.0, 28.0, 20.0


def c2(P):
    """The same polygon after the tile's half turn."""
    return [(-x, -y) for x, y in P]


TOP_P = [(-114, -175), (60, -175), (KX - 12, -KY - 9), (KX - 12, -KY + 7), (60, -142), (-114, -142), (-120, -148), (-120, -169)]
LEFT_P = [(-163, 126), (-163, -196), (-143, -238), (-131, -238), (-133, -196), (-133, 126), (-139, 132), (-157, 132)]
TOP, BOT, LEFT, RIGHT = poly(TOP_P), poly(c2(TOP_P)), poly(LEFT_P), poly(c2(LEFT_P))
V_LT, V_RT = quad(N1, (-42, -104), VBW), quad(N2, (42, -104), VBW)
V_LB, V_RB = quad(N3, (-42, 104), VBW), quad(N4, (42, 104), VBW)
ARCH_T = ellipse(-4, -207, 58, 22)
ARCH_B = ellipse(4, 207, 58, 22)


def kband(sx, sy):
    """Band from the star knot to the ring (the pane it turns into)."""
    return quad((sx * KX, sy * KY), RING_END[(sx, sy)], BW)


def glass(c):
    """Glass of one tile: pale, yellow in the lens, round the knots and above / below the pinwheel."""
    c.drawRect(skia.Rect.MakeLTRB(-TW / 2 - 1, -TH / 2 - 1, TW / 2 + 1, TH / 2 + 1), paint(GLASS))
    for sx in (-1, 1):
        fill(c, ellipse(sx * (KX - 6), 0, 22, 104), "#f2f59c", a=0.55, blur=10)       # the lens, beside the spindles
        for sy in (-1, 1):
            fill(c, circle(sx * KX, sy * KY, 46), "#eded84", a=0.5, blur=18)          # round the knots
            fill(c, ellipse(sx * 70, sy * 262, 46, 16, sx * sy * 18), "#eaea6a", a=0.5, blur=10)   # between the node bands
            fill(c, ellipse(sx * 205, sy * 205, 34, 22, sx * sy * 38), "#f0ee8c", a=0.45, blur=10)
    for sx, sy in ((-1, -1), (1, 1)):                                                 # the wedge beside a pinwheel node
        fill(c, ellipse(sx * 172, sy * 196, 14, 36, sx * sy * -22), "#fbf8ee", a=0.8, blur=6)


ARC_BAND = diff(circle(0, 0, 216.0), circle(0, 0, 194.0))      # read: a white band, 22 px, lead on both sides


def arcs(c):
    """Bands concentric with the oval, seen between the vertical pinwheel band and the lens."""
    for sx in (-1, 1):
        wedge = poly([(sx * 150, -78), (sx * KX, -KY + 6), (sx * KX, KY - 6), (sx * 150, 78)])
        plate(c, inter(ARC_BAND, wedge), "#f7f5e2", lead=LEAD_ARC)


def under(c):
    for (sx, sy), n in NODE.items():
        plate(c, quad(n, (0, sy * MY), MW))                 # node to the point M between two ovals of a column
        plate(c, quad((sx * KX, sy * KY), n, MW))           # star knot to node
    arcs(c)
    plate(c, ARCH_T, "#f8f5e0")
    plate(c, ARCH_B, "#f8f5e0")
    # single lead lines from the nodes: the edge of the wedge pane beside the vertical band, the frame's corner line
    for a, b in ((N1, (-198, -142)), (N4, (198, 142)), (N2, (130, -172)), (N3, (-130, 172))):
        stroke(c, line(a[0], a[1], b[0], b[1]), LEAD_B, 2 * OW)
    plate(c, kband(-1, 1))
    plate(c, kband(1, -1))
    plate(c, V_LT)
    plate(c, V_RB)


def pinwheel(c):
    for p in (LEFT, RIGHT, TOP, BOT):
        plate(c, p)


def over(c):
    plate(c, kband(-1, -1))
    plate(c, kband(1, 1))
    plate(c, V_RT)
    plate(c, V_LB)


RING_BED = ellipse(0, 0, 121, 127)
RING_LEAD = "#7c7948"            # the ring's own lead reads darker than the bands' (single picks #838454, #9b9467)


def ring(c):
    # the pinwheel bands are the square round the ring (one thin lead line closes it where no band lies); inside it
    # pale glass; the 16 panes sit on a round bed of lead and are grown until 4..8 px of lead is left between them
    # (they showed as thick dark spokes); the four corner panes lie outside the bed with a thin lead round them
    fill(c, FRAME, "#f3f2cc")
    stroke(c, FRAME, LEAD_B, 2 * OW, closed=True)
    with clip(c, FRAME):
        for p, y in _PANES[16:]:
            stroke(c, p, LEAD, 9.0, closed=True, join="round")
            fill(c, p, mix(PALE, YEL, y) if y >= 0 else CREAM)
        fill(c, RING_BED, RING_LEAD)
        with clip(c, ellipse(0, 0, 115, 121)):
            for p, y in _PANES[:16]:
                colr = mix(PALE, YEL, y)
                fill(c, p, colr)
                stroke(c, p, colr, 5.0, closed=True, join="round")   # grown, with rounded corners
        # the glass is whiter near the oval (its light)
        fill(c, ellipse(0, 0, 92, 100), "#fdfbe6", a=0.12, blur=12)
    # lead ring round the oval (a faint lighter line in it), the oval
    fill(c, ellipse(0, 0, 70, 80), "#757244")
    stroke(c, ellipse(0, 0, 64.5, 74.5), "#a8a272", 1.6, a=0.6, closed=True, blur=0.6)
    fill(c, ellipse(0, 0, 60, 70), "#fcfafb", blur=0.8)


# star knot, drawn with the knot at the origin; d = +1: the lens (and the spindle) lies below the knot
# (wide just below the knot, drawn out into a thin neck that reaches the middle of the lens, where it meets the
#  spindle of the knot on the other side)
SPINDLE = path("0,2! 14,10 24,30 20,56 10,84 4.5,112 3,140! -3,140! -4.5,112 -10,84 -20,56 -24,30 -14,10")


SPIN = {(0, 0, -1): (1.15, 1.15), (0, 0, 1): (1.1, 1.0), (2, 0, -1): (0.8, 0.8), (2, 1, 1): (0.35, 0.85),
        (2, 1, -1): (0.4, 0.9), (1, 1, 1): (1.1, 0.95)}


def knot(c, d, k=(1.0, 1.0)):
    with xf(c, sy=d, sx=1.0):
        with xf(c, sx=k[0], sy=k[1]):
            fill(c, SPINDLE, shader=lin((0, 20), (0, 140), ["#5a5430", "#665f36", "#7c7644"]), a=0.92, blur=1.2)
    # the X of the knot: the band that rises to the right lies on top and is yellow near the knot
    lo, hi = ((-162.5, 99.0), (127.5, -103.0)) if d > 0 else ((-127.5, 103.0), (162.5, -99.0))
    for e, w in ((lo, BW if d > 0 else MW), (hi, MW if d > 0 else BW)):
        n = math.hypot(*e)
        q = quad((0, 0), (e[0] * 70.0 / n, e[1] * 70.0 / n), w)
        fill(c, q, BAND)
        fill(c, q, shader=rad((0, 0), 80, ["#e6e24a", "#e6e24a", "#e6e24a00"], [0, 0.5, 1.0]))
        stroke(c, q, LEAD_B, 2 * OW, closed=True, join="round")
    fill(c, circle(0, 0, 6.0), "#6c6935", blur=1.5)


def floor(c):
    with xf(c, m=PIN):
        for fn in (glass, under, pinwheel, over, ring):
            for i, j in CELLS:
                with xf(c, i * TW, j * TH):
                    fn(c)
        for i, j in CELLS:
            for sy in (-1, 1):
                with xf(c, i * TW + KX, j * TH + sy * KY):
                    knot(c, -sy, SPIN.get((i, j, sy), (0.5 + 0.6 * rnd("s02k", i, j, sy), 0.8 + 0.3 * rnd("s02l", i, j, sy))))
        # yellow stain: strongest in the columns of knots and lenses between the ovals, lighter over the rings and
        # between the rows; multiplied, so the white bands turn yellow there and the lead stays olive
        for i, j in CELLS:
            tint(c, i * TW + KX, j * TH, 34, 250, "#fbfbb4", 0.3)
            tint(c, i * TW, j * TH + MY, 190, 80, "#fbfab4", 0.25)
            for sy in (-1, 1):
                tint(c, i * TW + KX, j * TH + sy * KY, 100, 90, "#f8f7a0", 0.4)


# ---------------------------------------------------------------------------------------- frame
M = 12  # margin (art px) round the cached picture so the shake never shows an edge


def light(c):
    """Light of the picture: the dark round the legs and at the frame's edges, the white glow of the ovals."""
    R = skia.Rect.MakeLTRB(-M, -M, 1920 + M, 1080 + M)
    c.drawRect(R, paint(shader=lin((0, 0), (0, 210), ["#26271ae0", "#28291ca8", "#2c2d1e40", "#2c2d1e00"], [0, 0.3, 0.62, 1.0])))
    c.drawRect(R, paint(shader=lin((0, 890), (0, 1085), ["#34352800", "#3435283a", "#3435287a", "#343528c0"], [0, 0.4, 0.7, 1.0])))
    c.drawRect(R, paint(shader=lin((0, 0), (190, 0), ["#1c1d1470", "#1c1d1400"])))
    for cx, cy in ((0, 0), (0, 1080)):
        c.drawRect(R, paint(shader=rad((cx, cy), 330, ["#1c1d1460", "#1c1d1400"])))
    # the ovals are the light: they stay white inside the dark and glow
    for i in range(-1, 5):
        for j in range(-1, 3):
            p = PIN.mapXY(i * TW, j * TH)
            fill(c, ellipse(p.x(), p.y(), 52, 61), "#fffefa", a=0.6, blur=7)
            fill(c, ellipse(p.x(), p.y(), 84, 94), "#fffbd0", a=0.14, blur=26, blend="screen")     # warm bloom
            fill(c, ellipse(p.x(), p.y(), 150, 160), "#f4ee70", a=0.05, blur=50, blend="screen")


BLOOM_S = 19.0        # sigma of the narrow shadow and of the wrap (art px)
SHADOW_A = 0.62
SHADOW2_S, SHADOW2_A = 50.0, 0.5
WRAP_A = 0.72


def ground(c):
    with layer(c, blur=0.45):
        floor(c)
    light(c)


def picture(c):
    # the floor with its light is needed twice (as the ground and as the light that wraps round the figure):
    # drawn once into an image
    m = c.getTotalMatrix()
    k = m.getScaleX()
    W2, H2 = 1920 + 2 * M, 1080 + 2 * M
    s = new_surface(int(math.ceil(W2 * k)), int(math.ceil(H2 * k)))
    cv = s.getCanvas()
    cv.scale(k, k)
    cv.translate(M, M)
    ground(cv)
    img = s.makeImageSnapshot()
    c.translate(M, M)
    draw_image(c, img, -M, -M, W2, H2)
    tint(c, 1772, 458, 215, 185, "#f1ec8e", 0.75)                 # halo
    fill(c, FIG_DARK, "#1a1b10", a=SHADOW2_A, blur=SHADOW2_S)
    fill(c, FIG_DARK, "#14150c", a=SHADOW_A, blur=BLOOM_S)
    draw_figure(c)
    with clip(c, FIG_ALL):
        with layer(c, a=WRAP_A, blend="screen", blur=BLOOM_S):
            draw_image(c, img, -M, -M, W2, H2)
            fill(c, FIG_ALL, "#000")


def draw(c, f, ctx):
    tx, ty = SHAKE(f)
    img, ppa = ctx.cache(("s02_glass", "picture"), 1920 + 2 * M, 1080 + 2 * M, picture)
    c.drawImageRect(img, skia.Rect.MakeWH(img.width(), img.height()),
                    skia.Rect.MakeXYWH(float(tx) - M, float(ty) - M, 1920 + 2 * M, 1080 + 2 * M),
                    skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint())


def post(rgb, f, ctx):
    rgb = fx.bloom(rgb, ctx, 243, 12, 0.3)
    return fx.soften(rgb, ctx, 0.9)
