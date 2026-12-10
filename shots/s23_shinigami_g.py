"""Shot 23, the late pair on the left of the final frames. G: the pale-furred shinigami with the black ringed goggle eye (cyan glow), a grey mouth plate stitched with a red-and-yellow zigzag, a maroon mouth with five small teeth, spiky fur fringes and a long pink beard. I: the black-furred one behind it with the glowing red eye, a riveted face plate, a row of long fangs; a pale green horn of another head shows above it. glow #86d6ee, plate #d2caca / #8e8486, zigzag #b23a1e + #e9b244, mouth #5a1428 / #3a0c1a, beard #c4b0b6 / #9c868c; I: fur #1c1c1e with #4e4e54 / #6a6a70 strokes, rivets #9a9838, eye #ff4a78, fangs #e6e2d4."""
import math

from dn import *
import skia

KEY = 2950
INK = "#141012"

# ------------------------------------------------------------------------------------------------------ G
TOPFUR = path("-40,-40! 470,-40 478,20 470,70 490,110 482,150 505,185! 480,178 462,200! 445,180 425,205! 405,182 "
              "385,206! 362,184 342,208! 320,186 298,210! 275,188 252,212! 230,190 208,214! 185,192 162,216! 140,194 "
              "118,218! 95,196 72,220! 50,198 28,222! 10,200 -40,215!")
DARKBAND = path("-40,185 505,178 530,215 545,250 562,286 520,268 300,262 200,266 100,272 20,284 -40,300")
LOWBAND = path("250,262 300,256 380,258 450,262 520,266 572,288! 545,296 560,318! 525,310 500,332! 470,318 440,322 "
               "380,316 320,308 270,300 240,285")
FACEFUR = path("-40,280 20,275 100,265 200,260 250,262 240,285 270,300 300,310 298,430 330,470! 300,468 292,515! "
               "268,490 250,540! 228,505 205,560! 185,520 160,575! 140,535 115,590! 95,548 70,600! 50,560 20,610! "
               "0,580 -40,600!")
# spikes of the upper fringe hanging into the dark band, and of the face fur standing up into it
FRINGE_DN = ["30,205! 44,250! 58,208!", "78,206! 90,256! 104,204!", "128,204! 142,252! 154,202!", "176,202! 188,256! 202,200!",
             "226,200! 238,250! 250,198!", "272,198! 286,252! 298,196!", "320,196! 332,246! 346,194!", "366,194! 380,248! 392,192!",
             "412,192! 426,244! 438,190!", "456,190! 470,240! 484,186!"]
FRINGE_UP = ["10,286! 22,240! 36,282!", "60,280! 74,236! 86,278!", "112,276! 124,232! 138,274!", "160,272! 174,230! 186,270!",
             "208,268! 220,228! 234,268!", "262,266! 276,226! 288,264!", "330,262! 342,224! 356,262!", "400,262! 414,226! 426,264!",
             "466,266! 480,230! 492,268!"]
FUR_SHADE = ["60,40 140,30 200,60 180,110 110,120 60,90", "330,120 400,110 440,140 410,170 350,165",
             "-20,300 60,290 100,340 80,420 30,440 -20,410"]
GOGGLE = (185, 345)
PLATE = path("296,300! 478,318! 470,440! 300,425!")
PLATE_SHADE = path("296,300! 478,318! 476,340! 297,324!")
ZIG = "300,318! 322,425! 352,330! 385,430! 418,335! 448,432! 470,330!"
G_MOUTH = path("300,432 470,444 478,520 472,600 455,650 420,660 380,662 340,658 310,648 296,600 292,520")
G_MOUTH_LT = ["330,470 380,460 430,480 440,540 400,560 350,550 325,510", "400,580 440,570 460,600 440,630 405,620"]
G_TEETH = ["311,630 329,630 331,650 320,663 310,650", "334,634 352,634 354,654 343,667 333,654",
           "357,637 375,637 377,657 366,670 356,657", "380,637 398,637 400,656 389,669 379,656",
           "403,634 421,634 423,652 412,665 402,652"]
BEARD = path("-40,620 20,600 60,640 100,700 140,650! 170,690 200,640 250,630 268,700 288,780 285,860 272,950 258,1090! "
             "-40,1090!")
BEARD_DARK = path("20,600 60,560 110,585 150,575 200,600 250,630 200,640 170,690 140,650 100,700 60,640")
BEARD_STRANDS = ["30,660,1 40,760,7 30,880,8 45,1000,1", "80,720,1 95,820,7 85,940,8 100,1060,1",
                 "130,700,1 145,800,6 138,920,8 150,1040,1", "180,720,1 196,820,7 190,930,7 200,1050,1",
                 "225,680,1 240,790,6 236,900,7 245,1020,1", "258,740,1 270,840,5 262,940,6 262,1040,1",
                 "0,640,1 8,760,6 0,900,7 10,1040,1", "110,760,1 118,860,5 112,980,1", "210,760,1 218,880,5 214,1000,1"]

# ------------------------------------------------------------------------------------------------------ I
I_BODY = path("470,-40 760,-40 900,100 980,400 1000,700 960,820 760,830 560,800 500,700 480,500 500,330 520,270 505,185 "
              "480,100")
HORN = path("745,-30 800,-30 808,40 800,90 790,130! 770,95 752,50")
HORN_LINE = "770,-20,1 778,40,4 786,100,3 790,128,1"
I_PLATE = ["480,330 600,322 720,332", "500,400 610,392 730,398", "505,490 600,484 700,492", "520,550 590,546 640,552",
           "562,300 568,380 572,470 574,560", "640,330 648,400", "720,332 728,398"]
SLATS = ["478,300! 730,296! 734,326! 480,332!", "486,345! 736,338! 740,372! 490,380!", "492,395! 742,386! 744,420! 496,430!",
         "500,445! 600,440! 602,470! 504,476!", "505,492! 600,488! 604,522! 510,528!", "515,540! 640,534! 644,566! 520,572!"]
RIVETS = [(555, 300), (570, 380), (575, 470), (575, 540)]
I_EYE = (655, 515)
I_MOUTH = path("590,565 640,555 700,560 735,575 730,610 700,620 650,618 610,612 588,595")
I_FANGS = ["586,600! 604,604! 598,662!", "606,606! 624,608! 617,648!", "626,610! 648,612! 640,682!", "650,612! 674,614! 665,700!",
           "676,612! 700,612! 692,694!", "702,608! 724,606! 718,684!", "724,600! 742,596! 738,656!", "632,744! 642,696! 652,746!"]
I_STREAKS = ["720,260,1 800,300,6 880,360,7 950,430,1", "730,420,1 820,440,6 910,480,7 980,520,1",
             "740,560,1 820,600,6 900,660,7 960,720,1", "700,640,1 760,700,6 820,760,6 870,810,1",
             "690,200,1 740,150,5 800,110,6 850,90,1", "600,180,1 640,120,5 690,60,5 720,10,1",
             "520,300,1 540,240,4 560,180,5 580,130,1", "780,180,1 840,220,5 900,280,6 940,340,1"]


def _fur_edge(c, edge, n, length, spread, color, seed, w=3.0, base_ang=90.0):
    """short fur strokes hung along a typed edge (texture; the edge itself is typed)"""
    xy, _ = sample_spline(edge, False, 3.0)
    rg = rng_for("s23", seed)
    step = max(1, len(xy) // n)
    for x, y in xy[::step]:
        L = length * (0.6 + 0.8 * rg.random())
        a = math.radians(base_ang + (rg.random() - 0.5) * spread)
        dx, dy = math.cos(a) * L, math.sin(a) * L
        taper(c, "%.1f,%.1f,0.5 %.1f,%.1f,%.1f %.1f,%.1f,0.4" % (x, y, x + dx * 0.45, y + dy * 0.45, w, x + dx, y + dy),
              color=color, a=0.9)


def draw_I(c):
    with layer(c, blur=1.0):
        fill(c, I_BODY, shader=rad((655, 515), 520, ["#262628", "#1c1c1e", "#121214"]), blur=10)
        # fur: strokes radiating from around the eye (texture), then the typed long streaks
        rg = rng_for("s23", "Ifur3")
        with clip(c, I_BODY):
            for k in range(420):
                r0 = 70 + rg.random() * 420
                th = -2.7 + rg.random() * 3.6
                x = 655 + math.cos(th) * r0
                y = 515 + math.sin(th) * r0 * 0.9
                L = 40 + rg.random() * 90
                a_ = th + (rg.random() - 0.5) * 0.5
                dx, dy = math.cos(a_) * L, math.sin(a_) * L
                g = 46 + int(rg.random() * 60)
                taper(c, "%.0f,%.0f,0.5 %.0f,%.0f,5 %.0f,%.0f,0.4" % (x, y, x + dx * 0.4, y + dy * 0.4, x + dx, y + dy),
                      color=(g, g, g + 3), a=0.55, blur=1.2)
            for s in I_STREAKS:
                taper(c, s, color="#6a6a70", a=0.6, blur=1.5)
        fill(c, HORN, shader=lin((750, 0), (805, 120), ["#7c8458", "#a8b07c", "#c4c894"]))
        taper(c, HORN_LINE, color="#2a2c1c")
        stroke(c, HORN, "#1a1c12", 2.2, closed=True)
        # face plate: dark bars and seams, rivets
        fill(c, path("478,300 730,300 740,560 640,570 520,565 490,470"), "#17171a", a=0.85, blur=6)
        for sl in SLATS:                       # armour slats over the face
            pp = poly(sl)
            fill(c, pp, shader=lin((0, 300), (0, 570), ["#2c2e38", "#22242c", "#1a1b22"]))
            stroke(c, pp, "#0c0c10", 2.2, closed=True)
        for sl in SLATS:
            v = sl.replace("!", "").split()
            stroke(c, line(*[float(t) for t in (v[0] + "," + v[1]).split(",")]), "#565a68", 2.0, a=0.9)
        for ln in I_PLATE[4:]:
            stroke(c, path(ln, closed=False), "#0c0c10", 3)
        for x, y in RIVETS:
            fill(c, circle(x, y, 9), "#1a1a10")
            fill(c, circle(x, y, 6.5), "#8c8a34")
            fill(c, circle(x - 1.5, y - 1.5, 2.6), "#d2d070")
        fill(c, I_MOUTH, "#3a0e18", blur=3)
        for t in I_FANGS:
            fill(c, path(t), shader=lin((0, 600), (0, 680), ["#f0ece0", "#cfcabc"]))
            stroke(c, path(t), "#1a1614", 1.5, closed=True)
    ex, ey = I_EYE
    fill(c, circle(ex, ey, 80), "#e02a5a", a=0.3, blur=26)
    fill(c, circle(ex, ey, 46), shader=rad((ex - 2, ey - 4), 48, ["#ffe0e8", "#ff6a90", "#f03868", "#b0204400"],
                                           [0, 0.3, 0.7, 1.0]), blur=5)


def draw_G(c):
    with layer(c, blur=1.0):
        fill(c, path("280,440 520,440 530,1000 260,1000"), "#070506", blur=8)          # dark under the mouth
        # beard
        fill(c, BEARD_DARK, "#36222a", blur=3)
        fill(c, BEARD, shader=lin((0, 620), (260, 1060), ["#cbb9be", "#c0acb2", "#b09aa0"]))
        with clip(c, BEARD):
            for s in BEARD_STRANDS:
                taper(c, s, color="#9c868c", a=0.75, blur=2)
                with xf(c, 12, 0):
                    taper(c, s, color="#dfd2d5", a=0.6, blur=2)
        _fur_edge(c, "258,640 268,700 288,780 285,860 272,950 258,1080", 26, 26, 60, "#c6b4b9", "Gbeard", 4, 20)
        # mouth and teeth
        fill(c, G_MOUTH, shader=lin((380, 440), (380, 660), ["#34091a", "#5a1428", "#4a1022"]))
        with clip(c, G_MOUTH):
            for s in G_MOUTH_LT:
                fill(c, s, "#7c2242", a=0.7, blur=10)
        for t in G_TEETH:
            fill(c, t, "#ece6e4")
            stroke(c, path(t), "#2a1218", 1.6, closed=True)
        # fur masses
        fill(c, DARKBAND, "#3c3234")
        fill(c, FACEFUR, shader=lin((0, 280), (250, 560), ["#c2b4b8", "#cdc1c4", "#d6cccf"]))
        fill(c, TOPFUR, shader=lin((0, 0), (460, 200), ["#c4b6ba", "#cfc3c6", "#bfb1b5"]))
        with clip(c, TOPFUR):
            for s in FUR_SHADE[:2]:
                fill(c, s, "#a8989e", a=0.6, blur=12)
        with clip(c, FACEFUR):
            fill(c, FUR_SHADE[2], "#a8989e", a=0.6, blur=12)
        for t in FRINGE_DN:
            fill(c, t, "#d2c6c9")
        for t in FRINGE_UP:
            fill(c, t, "#cdc1c4")
        fill(c, LOWBAND, "#d0c4c7")
        _fur_edge(c, "28,222 118,218 208,214 298,210 385,206 462,200", 60, 30, 50, "#d6cacd", "Gtop", 3.5, 90)
        _fur_edge(c, "20,284 100,272 200,266 300,262", 40, 26, 50, "#d0c4c7", "Gface", 3.5, -90)
        _fur_edge(c, "20,610 70,600 115,590 160,575 205,560 250,540 292,515 330,470", 46, 34, 50, "#e0d6d9", "Gtuft", 4, 95)
        _fur_edge(c, "470,-20 478,60 490,110 482,150 505,185", 26, 24, 60, "#cdc1c4", "Gside", 3.5, 10)
        # plate with the stitched zigzag
        fill(c, PLATE, shader=lin((300, 310), (470, 430), ["#d8d0d0", "#c6bcbc", "#a39899"]))
        fill(c, PLATE_SHADE, "#857a7c", a=0.85, blur=3)
        stroke(c, PLATE, INK, 2.6, closed=True)
        with clip(c, PLATE):
            stroke(c, poly(ZIG, closed=False), "#7a2010", 13, join="miter")
            stroke(c, poly(ZIG, closed=False), "#b43a1e", 9.5, join="miter")
            stroke(c, poly(ZIG, closed=False), "#ecb646", 3.0, join="miter")
        # goggle: black barrel, concentric rings, cyan glow off-centre
        gx, gy = GOGGLE
        fill(c, circle(gx + 4, gy + 6, 92), "#2a2024", a=0.6, blur=8)
        fill(c, circle(gx, gy, 86), "#0a0c10")
        for r, cc, w in ((76, "#232b33", 6), (62, "#0e1217", 7), (50, "#27313a", 6), (37, "#0c1015", 6), (26, "#1e2830", 5)):
            stroke(c, circle(gx, gy, r), cc, w, closed=True)
        stroke(c, path("120,300 150,282 185,276 220,282", closed=False), "#4a5864", 3, a=0.8, blur=1)   # rim light
    fill(c, circle(gx + 3, gy - 4, 26), "#56b8d8", a=0.8, blur=9)
    fill(c, ellipse(gx + 4, gy - 6, 9, 13, 20), "#e6fbff", blur=3)


G_BBOX = (-40, -40, 640, 1140)
I_BBOX = (440, -60, 580, 920)
