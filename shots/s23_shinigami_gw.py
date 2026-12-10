"""Shot 23, creature G (pass 6): the white-furred shinigami with the black goggle eye. A hood of pinkish-white fur: a tall cap, a dark band of brown fur under its ragged hem, a white brow roll whose tufts stand up into that band and fan out at its right end; under the roll a grey face with the big black goggle (concentric rings, a cyan-white glow left of centre); right of the goggle the pale mouth plate with the red zigzag; under the goggle a cluster of white cheek fur with long spikes; a dark maroon mouth with four uneven teeth on its upper lip and two below; the beard hangs in two long columns. G is a flat layer that follows the pan table with a pure shift (checked: goggle glow predicted (110,414) at 2956, seen there). Fur is drawn as overlapping pointed tufts: the big ones typed, the small ones grown by tufts() on typed edges with seeded length and lean, each over its own shadow blade. #827d82 (shaded top) / #897870, goggle #0f0f0f, glow #9fbbc9, mouth #220b13 / #0e0005."""
import math

from dn import *
import skia

KEY = 2938
BBOX = (-90, -310, 800, 1320)
F_HI, F_LT, F_MID, F_SH, F_DSH = "#f0e6e8", "#dccfd1", "#c9b9bb", "#9a878a", "#6a5a5c"
INK = "#1a1214"


def _sh(spec, dx, dy):
    out = []
    for tok in spec.split():
        v = tok.rstrip("!").split(",")
        out.append("%.1f,%.1f" % (float(v[0]) + dx, float(v[1]) + dy) + ("," + v[2] if len(v) > 2 else "")
                   + ("!" if tok.endswith("!") else ""))
    return " ".join(out)


def _k56(spec):       # typed on frame 2956
    return _sh(spec, 212.4, -239.2)


def _k20(spec):       # typed on frame 2920
    return _sh(spec, -215.8, 238.6)


# ------------------------------------------------------------------------------------------------------
# masses
# ------------------------------------------------------------------------------------------------------
CAP = path("-90,36! -90,-310! 529,-310! " + _k56("333,33 355,72 339,111 350,150 361,183 378,222 386,246") +
           " 570,14 500,8 420,6 330,8 240,10 150,16 60,24")
CAP_EDGE_R = _k56("317,-40 333,33 355,72 339,111 350,150 361,183 378,222 386,246")       # ragged right edge
CAP_HEM = "-80,34 60,24 150,16 240,10 330,8 420,6 500,8 570,14 598,8"
CAP_BLOTS = [_k56(s) for s in ["30,60 60,40 85,70 100,120 120,170 110,200 80,180 55,140 35,100",
                              "150,195 185,185 215,205 230,240 200,255 165,240",
                              "15,180 40,170 60,200 50,230 25,225", "200,330 240,320 270,340 250,360 215,355"]]
BAND = path("-90,30 60,20 240,8 420,4 570,10 604,20 622,50 600,70 482,74 394,72 306,66 218,64 135,78 -90,110")
SIDE_FUR = path("-90,30 60,22 135,74 160,100 172,170 176,253 190,300 176,360 186,440 182,560 190,700 198,864 205,1010! "
                "-90,1010!")
EYE_DARK = "-20,215 60,200 130,215 175,260 178,340 170,430 120,455 40,450 -20,430"
SIDE_GAPS = ["70,60 110,48 150,62 160,90 120,84 80,78", "130,150 170,135 196,170 190,200 150,190", "60,190 100,180 120,220 90,250 55,230"]
ROLL = path("135,76 176,66 218,60 262,62 306,63 350,66 394,69 438,71 482,72 526,69 570,66 600,56 620,60 630,90 632,118 "
            "629,134 600,128 570,122 541,118 512,116 482,114 453,113 424,106 394,100 363,93 332,88 290,90 247,94 "
            "210,96 176,98 140,102")
ROLL_TOP = "135,78 176,68 218,62 262,64 306,65 350,68 394,71 438,73 482,74 526,71 570,68 604,58"
ROLL_FAN = ["596,58! 612,22! 606,64!", "604,62! 636,32! 618,72!", "612,72! 654,78! 618,94!", "616,92! 660,120! 614,110!",
            "612,108! 645,144! 600,126!", "588,60! 594,30! 600,60!"]
ROLL_SHADE = "150,96,3 250,91,6 332,86,7 424,103,6 512,114,6 600,126,4"         # shadow under the roll
FACE = path("150,96 247,92 332,86 394,98 440,110 448,247 420,232 370,258 300,256 240,250 176,254 160,200")
FACE_LIGHT = "160,100 250,95 300,96 262,128 200,134 164,130"
FACE_DARK = "176,254 172,200 180,170 215,200 240,250"
GOGGLE = (332, 174, 85)
GLOW = (322, 175)
PLATE = path("438,118! 620,138! 615,259! 447,247!")
PLATE_FOOT = "447,236! 615,248! 615,259! 447,247!"
ZIG = [(447, 124), (465, 232), (515, 124), (532, 241), (574, 138), (591, 247), (618, 147)]
# everything under the fur is in the dark
UNDER = path("176,250 448,240 630,250 640,700 420,720 390,560 300,470 200,440")
MOUTH = path("440,250 615,259 630,300 632,400 624,468 600,480 562,470 520,466 470,468 444,452 428,400 430,320")
MOUTH_LT = ["440,270 470,262 492,300 496,380 480,440 452,450 432,400 432,320", "580,268 612,264 626,320 622,420 600,440 590,360"]
MOUTH_BLACK = "500,262 560,262 578,330 574,420 548,460 512,456 500,400 494,320"
MOUTH_STREAKS = ["470,280,2 474,340,5 470,420,2", "596,280,2 600,350,5 598,430,2", "540,270,2 544,340,6 540,430,2",
                 "452,300,2 456,360,4 452,430,2", "488,270,2 492,330,4 488,400,2", "516,300,2 520,380,5 516,450,2",
                 "566,280,2 570,360,5 566,440,2", "612,300,2 616,370,4 612,440,2"]
MOUTH_NOTCH = ["446,452! 456,470! 466,456!", "474,462! 480,476! 490,460!", "568,462! 580,482! 596,470!", "604,474! 614,486! 624,466!"]
LIP = "452,462,2 480,458,5 520,456,6 560,456,5 600,470,2"
TEETH = ["458,468 465,464 471,469 470,484 464,493 459,485", "481,464 488,461 494,466 493,481 487,490 482,482",
         "505,462 512,459 518,464 518,482 511,492 506,483", "527,460 534,457 540,462 540,480 534,489 528,481",
         "546,457 555,453 563,459 562,484 554,499 547,488"]
TEETH_LOW = ["425,620 433,617 439,624 437,640 430,646 425,636", "448,634 458,631 466,638 463,651 454,656 448,646"]
# cheek fur under the goggle: body + typed spikes (base, tip, base)
CHEEK = path("258,238 300,256 332,263 370,256 400,241 420,229 440,246 452,272 448,300 430,326 408,346 392,362 372,366 "
             "352,372 330,364 310,366 290,354 268,336 250,306 246,268")
CHEEK_SPIKES = ["438,256! 472,300! 440,290!", "446,286! 464,314! 430,318!", "432,308! 444,340! 414,334!",
                "414,330! 416,366! 396,350!", "398,348! 406,396! 380,362!", "382,358! 378,386! 364,366!",
                "368,364! 360,404! 346,370!", "348,366! 334,380! 330,362!", "330,360! 312,396! 308,362!",
                "308,358! 290,380! 290,348!", "290,344! 266,364! 274,326!", "276,320! 254,330! 268,296!",
                "424,232! 462,268! 444,270!"]
CHEEK_STREAKS = ["300,270,2 306,300,6 300,336,2", "342,276,2 350,310,7 346,348,2", "384,268,2 394,300,6 392,336,2",
                 "420,256,2 432,282,5 436,306,2", "272,280,2 276,306,5 284,330,2"]
CHEEK_SHADE = ["300,300 330,290 352,320 340,350 312,346", "380,290 410,280 428,300 410,326 386,320"]
DARKFUR = path("176,254 240,250 280,262 276,326 292,350 300,400 280,440 240,430 200,400 180,340")
DARK_SPIKES = ["252,262! 176,290! 246,282!", "262,300! 186,340! 258,322!", "270,340! 210,392! 276,362!", "240,256! 200,262! 236,270!"]
# beard: the left column and the main one (their right / left edges read on 2920), the notch between them
BEARD_L = path(_k20("386,156 399,250 396,375 405,500 414,625 420,760 470,760 482,620 486,480 480,360 476,270 468,200 440,170"))
BEARD_M = path(_k20("486,262 500,232 530,214 560,208 592,206 606,236 617,262 630,312 621,350 611,400 599,475 605,537 "
                    "592,600 586,650 580,760 470,760 480,620 486,480 484,360"))
BEARD_EDGE_R = _k20("592,206 617,262 630,312 621,350 611,400 599,475 605,537 592,600 586,650 582,740")
BEARD_STREAKS_SH = [_k20(s) for s in [
    "410,200,2 416,320,9 412,460,10 420,600,8 428,740,3", "450,230,2 456,350,7 452,480,8 458,620,7 462,740,2",
    "520,300,2 530,420,10 524,540,11 532,650,8 538,750,3", "570,260,2 578,360,7 572,470,8 566,560,3",
    "600,330,2 600,420,6 592,500,6 584,580,2", "500,250,2 496,330,6 492,420,3"]]
BEARD_STREAKS_HI = [_k20(s) for s in [
    "474,210,2 478,330,6 474,470,7 480,620,6 484,740,2", "540,230,2 552,330,9 546,440,10 552,560,8 556,700,3",
    "586,240,2 596,320,7 592,400,6 584,470,2", "430,260,2 436,380,5 432,520,6 440,680,2",
    "508,440,2 512,540,7 508,650,7 514,750,2", "566,520,2 572,600,6 566,700,5 568,755,2"]]
BEARD_LOCKS = [_k20(s) for s in [
    "400,170,1 410,260,4 404,360,5 412,450,1", "424,300,1 430,400,4 424,500,5 432,600,1", "404,470,1 412,570,4 408,680,4 416,750,1",
    "446,200,1 452,290,3 448,380,4 454,460,1", "462,420,1 466,520,4 460,620,4 468,720,1", "498,270,1 506,350,4 500,440,5 508,520,1",
    "516,470,1 524,560,5 518,660,5 526,750,1", "544,250,1 552,330,4 546,420,5 554,500,1", "560,470,1 566,560,4 560,650,5 566,740,1",
    "580,280,1 588,360,4 582,440,4 586,510,1", "596,440,1 598,520,3 590,600,4 590,680,1", "530,620,1 536,690,4 532,755,1"]]
BEARD_NOTCH = _k20("476,206 492,232 488,262 480,300 474,262 470,226")


def blade(x, y, ang, L, w, bend=0.18):
    """one pointed tuft: base centred on (x, y), tip L away along `ang` (degrees, 90 = down), curved a little"""
    a = math.radians(ang)
    dx, dy = math.cos(a), math.sin(a)
    px, py = -dy, dx
    tx, ty = x + dx * L + px * L * bend, y + dy * L + py * L * bend
    return ("%.1f,%.1f! %.1f,%.1f %.1f,%.1f! %.1f,%.1f %.1f,%.1f!" % (
        x - px * w / 2, y - py * w / 2, x + dx * L * 0.5 - px * w * 0.28 + px * L * bend * 0.3,
        y + dy * L * 0.5 - py * w * 0.28 + py * L * bend * 0.3, tx, ty,
        x + dx * L * 0.5 + px * w * 0.3 + px * L * bend * 0.3, y + dy * L * 0.5 + py * w * 0.3 + py * L * bend * 0.3,
        x + px * w / 2, y + py * w / 2))


def tufts(c, edge, seed, n, L, ang, spread=30.0, w=12.0, color=F_LT, shadow=F_DSH, sa=0.75, tip=None):
    """fur along a typed edge: n pointed tufts of seeded length (L * 0.5..1.3), lean (ang +- spread / 2) and
    bend, each drawn over its own shadow blade so that neighbours overlap with dark between them"""
    xy, _u = sample_spline(edge, False, 3.0)
    rg = rng_for("s23", "G6", seed)
    for k in range(n):
        t = (k + 0.2 + 0.6 * rg.random()) / n
        x, y = xy[min(int(t * (len(xy) - 1)), len(xy) - 1)]
        ll = L * (0.5 + 0.8 * rg.random())
        aa = ang + (rg.random() - 0.5) * spread
        ww = w * (0.7 + 0.6 * rg.random())
        bd = (rg.random() - 0.5) * 0.4
        if shadow:
            fill(c, path(blade(float(x) + 2.5, float(y) + 2.5, aa + 4, ll * 0.96, ww * 1.1, bd)), shadow, a=sa, blur=0.8)
        b = path(blade(float(x), float(y), aa, ll, ww, bd))
        fill(c, b, color, blur=0.5)
        if tip:
            with clip(c, b):
                fill(c, circle(float(x), float(y), ww * 0.9), tip, a=0.5, blur=ww * 0.5)


def spikes(c, table, color=F_HI, shadow=F_DSH):
    for s in table:
        with xf(c, 2.0, 2.5):
            fill(c, path(s), shadow, a=0.7, blur=0.8)
    for s in table:
        fill(c, path(s), color, blur=0.5)


def draw_goggle(c):
    x, y, r = GOGGLE
    fill(c, circle(x + 3, y + 4, r + 5), "#050506", a=0.6, blur=6)            # it sits on the face: cast shadow
    fill(c, circle(x, y, r), "#0d0e10")
    # rings: each a darker groove with a grey lit arc on its upper left and a fainter one lower right
    for rr, wd, a_ in ((76, 7.0, 0.85), (60, 5.0, 0.7), (46, 4.5, 0.6), (33, 3.5, 0.5)):
        stroke(c, circle(x, y, rr), "#1f2428", wd, closed=True, blur=0.8)
        with clip(c, path("%d,%d %d,%d %d,%d %d,%d" % (x - r, y - r, x + 20, y - r, x - 10, y, x - r, y + 30))):
            stroke(c, circle(x, y, rr + 1), "#59636b", wd * 0.55, a=a_, closed=True, blur=1.0)
        with clip(c, path("%d,%d %d,%d %d,%d %d,%d" % (x + r, y - 40, x + r, y + r, x + 10, y + r, x + 30, y + 10))):
            stroke(c, circle(x, y, rr - 1), "#3c454c", wd * 0.5, a=a_ * 0.8, closed=True, blur=1.0)
    stroke(c, circle(x, y, r - 1.5), "#2c3136", 3.0, a=0.9, closed=True, blur=0.8)        # rim
    with clip(c, path("%d,%d %d,%d %d,%d" % (x - r, y - r, x + r, y - r, x - r, y + 20))):
        stroke(c, circle(x, y, r - 2.5), "#7a858c", 2.0, a=0.7, closed=True, blur=0.8)
    stroke(c, circle(x, y, r), "#050505", 2.2, closed=True)
    gx, gy = GLOW
    fill(c, circle(x, y, 22), "#06080a")
    fill(c, circle(gx, gy, 34), "#1d5870", a=0.5, blur=12)
    fill(c, ellipse(gx, gy, 15, 18, -15), "#8fd0e8", a=0.95, blur=5)
    fill(c, ellipse(gx - 1, gy - 1, 8, 10, -15), "#eefcff", blur=2.5)


def draw_G(c):
    with layer(c, blur=1.5):                  # soft: an upscaled SD master, and this creature is a little out of focus
        # ------------------------------------------------ fur behind: side fur and the cap
        fill(c, SIDE_FUR, shader=lin((0, 0), (200, 0), ["#cfc1c4", "#e2d7da", "#d2c5c8"], [0, 0.6, 1.0]))
        with clip(c, SIDE_FUR):
            fill(c, path(EYE_DARK), "#1d1a1c", blur=5)                      # dark fur round the eye of the one in front
            tufts(c, "-20,215 60,200 130,215 175,262", "eyedark", 14, 40, 262, 60, 9, "#2a2527", None)
            for s in SIDE_GAPS:
                fill(c, path(s), "#3a3032", a=0.8, blur=3)
            tufts(c, "10,30 80,60 140,110 168,190", "side1", 9, 96, 122, 40, 24, "#efe6e8", "#8a787c", 0.5)
            tufts(c, "-20,90 40,120 100,150 150,200", "side1b", 8, 80, 112, 40, 20, "#e6dcdf", "#8a787c", 0.5)
            for s in ("30,470,2 40,600,10 34,740,12 46,900,4", "110,470,2 120,620,9 112,770,10 124,940,3",
                      "70,540,2 76,690,7 70,860,3"):
                taper(c, s, color=F_SH, a=0.5, blur=2.5)
            for s in ("150,440,2 158,590,8 152,750,9 162,920,3", "80,480,2 90,600,6 84,740,3"):
                taper(c, s, color=F_HI, a=0.7, blur=2.0)
        fill(c, BAND, "#211c1a", blur=1.0)
        fill(c, CAP, shader=lin((200, -300), (560, 0), ["#d5c7ca", "#dfd3d6", "#d2c4c7"]))
        with clip(c, CAP):
            for s in CAP_BLOTS:
                fill(c, path(s), "#b3a1a6", a=0.75, blur=5)
        tufts(c, CAP_HEM, "hem", 44, 30, 104, 50, 9, "#e6dcdf", "#3a302f", 0.6)             # ragged hem of the cap
        tufts(c, CAP_EDGE_R, "capr", 30, 34, 20, 60, 10, "#dccfd2", None)                   # ragged right edge
        with clip(c, CAP, diff_=True):
            tufts(c, CAP_EDGE_R, "capr2", 22, 28, 150, 50, 6, "#2a2422", None)              # dark hairs over it
        # ------------------------------------------------ the dark under the fur, mouth
        fill(c, UNDER, "#0b0507", blur=2)
        fill(c, MOUTH, shader=lin((430, 0), (632, 0), ["#541630", "#2a0c18", "#3a0f20"]), blur=2.5)
        with clip(c, MOUTH):
            for s in MOUTH_LT:
                fill(c, path(s), "#6c1e3a", a=0.5, blur=10)
            fill(c, path(MOUTH_BLACK), "#0c0206", a=0.9, blur=12)
            for s in MOUTH_STREAKS:
                taper(c, s, color="#14040a", a=0.7, blur=2.5)
        for s in MOUTH_NOTCH:                 # ragged lower edge of the lip
            fill(c, path(s), "#3a0f20", blur=1.5)
        taper(c, LIP, color="#5c2034", a=0.8, blur=2.0)
        for i, t in enumerate(TEETH):
            pp = path(t)
            fill(c, pp, shader=lin((0, 458), (0, 498), ["#8e8c88", "#c9c7c1", "#dddbd5"]), blur=1.2)
        for t in TEETH_LOW:
            fill(c, path(t), "#a9a7a2", blur=1.4)
        # ------------------------------------------------ face, plate
        fill(c, FACE, shader=lin((0, 92), (0, 252), ["#aaa4a8", "#8a8589", "#6d6c6f", "#5c5a5e"], [0, 0.25, 0.6, 1.0]))
        with clip(c, FACE):
            fill(c, path(FACE_LIGHT), "#c6c0c4", a=0.8, blur=5)
            fill(c, path(FACE_DARK), "#3a373a", a=0.7, blur=10)
            taper(c, ROLL_SHADE, color="#2c282a", a=0.6, blur=4)
        stroke(c, line(166, 98, 176, 252), INK, 3.0, a=0.7, blur=1.0)
        fill(c, PLATE, shader=lin((440, 0), (620, 0), ["#c6bec1", "#b4aaac", "#8f827c"]))
        with clip(c, PLATE):
            fill(c, path("430,108! 630,130! 630,160! 430,140!"), "#4c4648", a=0.75, blur=7)     # shaded by the roll
            fill(c, path(PLATE_FOOT), "#d9d2d3", a=0.8, blur=1.5)
            zz = " ".join("%d,%d!" % p for p in ZIG)
            stroke(c, path(zz, closed=False), "#3c1206", 13.0, a=0.6, join="miter", cap="butt", blur=1.0)
            stroke(c, path(zz, closed=False), "#8a2a12", 9.5, join="miter", cap="butt")
            for i in (2, 3, 4, 5):          # the right-hand strokes carry a yellow line
                (x0, y0), (x1, y1) = ZIG[i], ZIG[i + 1]
                stroke(c, line(x0 + 1.5, y0, x1 + 1.5, y1), "#dcae48", 2.6, a=0.9)
        stroke(c, PLATE, INK, 2.0, a=0.7, closed=True, blur=0.6)
        # ------------------------------------------------ brow roll: soft white, tufts standing up into the band,
        # the band's dark hairs falling over its top
        tufts(c, ROLL_TOP, "rollback", 26, 52, 244, 40, 11, "#d9cdd0", "#2a2220", 0.5)
        fill(c, ROLL, shader=lin((0, 60), (0, 132), ["#efe6e8", "#e4d9dc", "#bfaeb3"]), blur=1.2)
        tufts(c, _sh(ROLL_TOP, 0, 6), "rollfront", 22, 40, 250, 44, 9, F_HI, None)
        with clip(c, ROLL):
            taper(c, _sh(ROLL_SHADE, 0, -8), color="#9c8a90", a=0.55, blur=4)
        tufts(c, _sh(CAP_HEM, 0, 14), "band1", 40, 58, 108, 36, 8, "#3a302e", None)
        tufts(c, _sh(CAP_HEM, 0, 30), "band2", 34, 44, 100, 40, 7, "#231d1b", None)
        tufts(c, _sh(CAP_HEM, 0, 10), "band3", 20, 40, 112, 40, 6, "#6a5c5a", None)
        spikes(c, ROLL_FAN, F_HI, "#5a4c4e")
        draw_goggle(c)
        # ------------------------------------------------ fur over the face: dark fur left, cheek cluster
        fill(c, DARKFUR, "#2c2526", blur=2.5)
        with clip(c, DARKFUR):
            tufts(c, "190,262 230,270 270,290 290,340", "darkfur", 16, 54, 135, 50, 8, "#5c5052", "#141011", 0.7)
            tufts(c, "186,300 220,330 250,370 280,420", "darkfur2", 12, 46, 120, 50, 7, "#857679", None)
        for s in DARK_SPIKES:
            fill(c, path(s), "#b9abae", a=0.8, blur=1.2)
        spikes(c, CHEEK_SPIKES, "#ece2e4", "#4a3c3e")
        fill(c, CHEEK, shader=lin((0, 232), (0, 372), ["#efe6e8", "#e0d4d7", "#cdbfc2"]), blur=1.4)
        with clip(c, CHEEK):
            for s in CHEEK_SHADE:
                fill(c, path(s), "#b3a2a7", a=0.5, blur=8)
            for s in CHEEK_STREAKS:
                taper(c, s, color="#b9a9ad", a=0.5, blur=2.5)
        # ------------------------------------------------ beard: two columns, streaked, ragged edges
        tufts(c, BEARD_EDGE_R, "beardr", 30, 40, 68, 44, 9, "#bdaeb0", None)
        tufts(c, _k20("486,262 500,232 530,214 560,208 592,206"), "beardtop", 14, 34, 268, 60, 10, "#c2b3b5", None)
        tufts(c, _k20("386,156 399,250 396,375 405,500"), "beardl", 14, 30, 150, 50, 9, "#b0a2a4", None)
        fill(c, BEARD_L, shader=lin((170, 0), (270, 0), ["#a99a9c", "#b6a8a9", "#c0b1b2"]), blur=1.5)     # pass 7: dimmer
        fill(c, BEARD_M, shader=lin((270, 0), (410, 0), ["#bfb0b1", "#c5b5b6", "#ab9c9e"]), blur=1.5)
        fill(c, path(BEARD_NOTCH), "#1a1214", blur=2.0)
        for pp in (BEARD_L, BEARD_M):
            with clip(c, pp):
                for s in BEARD_STREAKS_SH:
                    taper(c, _wd(s, 1.8), color="#7c6969", a=0.7, blur=5.0)
                for s in BEARD_STREAKS_HI:
                    taper(c, _wd(s, 1.6), color="#d6c8ca", a=0.5, blur=4.0)
                # locks: long thin strands lying down the beard (typed lines, seeded small offsets)
                rg = rng_for("s23", "G6", "locks")
                for s in BEARD_LOCKS:
                    dx = (rg.random() - 0.5) * 6
                    with xf(c, dx, 0):
                        taper(c, s, color="#766a6a", a=0.6, blur=1.6)
                    with xf(c, dx + 5, 4):
                        taper(c, _wd(s, 0.8), color="#cfc1c3", a=0.5, blur=1.6)
        tufts(c, _k20("440,170 468,200 476,270 480,360"), "beardgap", 10, 30, 60, 50, 8, "#c2b3b5", "#1a1214", 0.4)


def _wd(spec, k):
    out = []
    for tok in spec.split():
        v = tok.rstrip("!").split(",")
        if len(v) > 2:
            v[2] = "%.2f" % (float(v[2]) * k)
        out.append(",".join(v) + ("!" if tok.endswith("!") else ""))
    return " ".join(out)


# ------------------------------------------------------------------------------------------------------
# the creature in front of the fur (teal eye, pale jaw with maroon slots, green beads): the pass-2 drawing of
# s23_shinigami_heads.G2 WITHOUT its pink fur slab (that slab was this creature's beard, now drawn above)
# ------------------------------------------------------------------------------------------------------
def draw_G2_front(c):
    from . import s23_shinigami_heads as H
    with layer(c, blur=1.2):
        fill(c, H.G2_JAW, shader=lin((200, 200), (390, 430), ["#d8d4d6", "#b8b4b8", "#8a868c"]))
        stroke(c, H.G2_JAW, "#1a1418", 2.5)
        for sl in H.G2_SLOTS:
            fill(c, path(sl), "#5a1428")
            stroke(c, path(sl), "#1a1418", 2, closed=True)
        for x, y in ((283, 425), (333, 429), (363, 421)):
            fill(c, circle(x, y, 14), "#0c2a1a")
            fill(c, circle(x, y, 10), shader=rad((x - 2, y - 3), 12, ["#d0ffe0", "#30d080", "#0a5028"]))
        fill(c, circle(312, 55, 70), "#101214", a=0.8, blur=8)
        fill(c, circle(312, 55, 62), shader=rad((300, 45), 66, ["#a0f0ff", "#3090b0", "#0c3040", "#04101800"],
                                                [0, 0.35, 0.8, 1.0]))
