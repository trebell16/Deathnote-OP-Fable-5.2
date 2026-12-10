"""Shot 6, the floor (frame 243 coordinates): pale greenish-cream stone slabs seen from above, out of focus: soft joints between the slabs, a few weathered cracks, mottled surface, mossy grey-green towards the bottom left."""
from dn import *
import skia

# joints between the slabs: (points with widths, opacity, blur)
JOINTS = [
    ("0,465,8 180,405,10 360,342,10 480,302,11 600,265,10 720,226,8 860,181,7 1000,140,6 1130,106,5 1210,84,4", 0.8, 3.0),
    ("0,418,7 40,455,10 100,517,10 160,580,10 220,640,10 300,702,10 380,772,8 425,815,4", 0.75, 3.4),
    ("410,240,4 455,268,8 500,300,10 560,340,10 620,380,8 662,402,3", 0.8, 3.0),
    ("0,752,9 100,722,14 200,692,14 290,668,12 330,700,11 400,770,8", 0.85, 4.0),
    ("600,62,2 700,105,4 800,148,4 900,186,3", 0.35, 3.0),
]
# weathered cracks and stains: (points with widths, colour, opacity, blur)
CRACKS = [
    ("55,215,4 82,238,12 110,255,16 135,268,16 159,279,14 207,269,13 276,255,15 331,234,14 386,207,12 428,179,9 "
     "469,148,2", "#a3b5a4", 0.85, 3.5),
    ("0,95,10 100,97,18 200,92,18 240,75,14 290,40,12 320,10,6", "#b9c4b0", 0.6, 8.0),
    ("276,95,1 310,100,7 345,103,8 375,97,5 400,86,1", "#aebbab", 0.6, 3.5),
    ("469,221,1 500,212,7 535,200,8 572,186,1", "#aab8a8", 0.65, 3.5),
    ("324,221,1 355,222,5 386,221,1", "#b2bfb1", 0.5, 3.5),
    ("76,361,1 160,365,6 243,368,1", "#b7c2b3", 0.5, 4.5),
    ("365,421,1 410,414,8 448,407,9 500,400,6 538,393,1", "#afbbab", 0.6, 3.5),
    ("230,160,2 300,140,5 380,122,3", "#b9c4b5", 0.5, 4.5),
    ("120,560,2 190,548,7 260,552,6 320,540,2", "#bcc5b6", 0.45, 5.0),
]
# dark weathered wedge where two joints cross
WEDGE = path("386,345! 440,330 503,302 560,335 620,376! 560,366 500,360 440,356")
# mossy zone at the bottom left
MOSS = path("0,820! 120,830 260,820 380,830 480,860! 480,1090! 0,1090!")
# zones where the stone is more weathered (speckled): centre x, y, radius x, radius y
SPECKLE = [(410, 500, 150, 75), (260, 600, 170, 60), (90, 640, 120, 70), (620, 150, 200, 60), (200, 320, 160, 50)]


def draw_floor(c):
    c.drawPaint(paint(shader=lin((0, 0), (0, 1080), ["#e2e6ca", "#d7dac6", "#cdd0c2", "#acb5a6", "#879a8c"],
                                 [0, 0.33, 0.57, 0.75, 1.0])))
    # the right part is a shade greyer (#d6dcc4 at 1100,30)
    c.drawPaint(paint(shader=lin((700, 0), (1150, 0), ["#d6dcc400", "#d5dbc488"])))
    fill(c, MOSS, shader=lin((0, 800), (0, 1080), ["#93a79400", "#869e8aaa", "#7d9786cc"], [0, 0.5, 1.0]), blur=22)
    fill(c, "0,760! 100,730 200,700 290,676 330,708 400,778 440,830! 440,1090! 0,1090!", "#a3b09f", a=0.45, blur=14)
    # mottled, out-of-focus stone surface: big soft blotches, then finer speckle in the weathered zones
    tex_fill(c, rect(-40, -40, 1400, 1200), noise(0.005, 0.008, 3, 7.0, gain=1.8), a=0.34, blend="overlay")
    tex_fill(c, rect(-40, -40, 1400, 1200), noise(0.016, 0.024, 2, 3.0, gain=1.5), a=0.12, blend="overlay")
    with layer(c, a=0.7, blur=2.2):
        for (cx, cy, rx, ry) in SPECKLE:
            with layer(c):
                fill(c, rect(cx - rx, cy - ry, 2 * rx, 2 * ry),
                     shader=noise(0.022, 0.03, 3, 11.0 + cx, kind="turb", color="#98a896", gain=1.4, bias=-0.26))
                fill(c, rect(cx - rx - 2, cy - ry - 2, 2 * rx + 4, 2 * ry + 4), blend="dstin",
                     shader=rad((cx, cy), 1.0, ["#000000cc", "#00000000"]).makeWithLocalMatrix(
                         skia.Matrix.Translate(cx, cy).preScale(rx, ry).preTranslate(-cx, -cy)))
    fill(c, WEDGE, "#b4bfb2", a=0.8, blur=6)
    for spec, a, bl in JOINTS:
        taper(c, spec, color="#aab5a6", a=a, blur=bl)
    for spec, colr, a, bl in CRACKS:
        taper(c, spec, color=colr, a=a, blur=bl)
