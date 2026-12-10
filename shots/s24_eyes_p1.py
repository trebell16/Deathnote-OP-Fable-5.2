"""s24_eyes piece 1 (frames 2957..2966): the whole eye. coordinates."""
import math

from dn import *
import skia

E_OUT = (770.0, 572.0, 296.0, 412.0, -13.0)
E_PUP = (789.0, 546.0, 80.0, 154.0, -14.0)
TILT = -13.0
# the rings are not concentric: each boundary is its own ellipse, read at its right / bottom / left / top
# extremes (they crowd together at the upper left and open out to the lower right). From outside in:
# (cx, cy, rx, ry), colour of the band INSIDE that boundary
RINGS = [
    ((772, 572, 290, 400), "#a32245"),      # outer bright band
    ((812, 566, 240, 372), "#7b283d"),      # dark (only a sliver on the left)
    ((808, 560, 230, 325), "#ad153c"),      # bright
    ((806, 560, 176, 270), "#76283a"),      # dark
    ((811, 560, 143, 222), "#a7022b"),      # bright (a crescent: thick at the lower right)
    ((796, 543, 118, 192), "#6c1a2e"),      # dark
    ((795, 546, 95, 160), "#aa0b33"),       # thin bright ring round the pupil
]
IRIS = ellipse(*E_OUT)
PUPIL = ellipse(*E_PUP)
# shadow of the upper lid and lashes over the top of the iris: everything above this curve is dark maroon
IRIS_SHADOW = path("380,80! 1120,80! 1120,400 1037,382 968,327 844,320 692,348 589,410 471,506 380,560!")
HL = (647.0, 496.0, 46.0, 98.0, -4.0)          # highlight (white core)

# ---------------------------------------------------------------------------------------- sclera, lids
# top of the white under the upper lid, the diagonal edge of the lid's shadow on the eyeball, and the three
# lines of the lower lid (eyeball edge L1, lower edge of its white rim L2, lower edge of the grey band L3)
LID_EDGE = "850,150 1000,92 1100,55 1340,60 1500,88 1660,112 1716,120"
SHADE_EDGE = "1716,120 1660,240 1612,320 1548,400 1484,480 1420,560 1340,656 1260,736 1180,816 1100,888 1020,948 940,1000"
L1 = "905,1030 1000,985 1100,936 1252,852 1348,800 1500,704 1660,576 1780,480 1920,352 1960,318"
L2 = "1100,968 1260,880 1364,824 1500,740 1660,624 1780,532 1920,416 1960,385"
L3 = "1180,984 1340,928 1500,864 1660,792 1780,720 1920,632 1960,605"
WHITE_LEFT = "905,1030 700,1062 520,1050 470,1010 440,920 430,800 435,660 455,540 500,430 570,330 660,250 760,190"


def _rev(spec):
    return " ".join(reversed(spec.split()))


WHITE = path(LID_EDGE + "! " + " ".join(SHADE_EDGE.split()[1:]) + "! " + WHITE_LEFT)
SHADE = path(SHADE_EDGE + "! " + L1 + "! 1960,120!")
TOPLID = path("700,-10! 1960,-10! 1960,330! 1850,250 1716,120! " + _rev(LID_EDGE) + "! 760,190 720,120")
STRIP = path(L1 + "! " + _rev(L2) + "! 1000,1000")
LBAND = path(L2 + "! " + _rev(L3) + "!")
SKIN_LOW = path("905,1030! " + L3 + "! 1960,1100! 880,1100!")
# lower lashes: root on L2, hanging down across the grey band (x, y, width)
LOW_LASHES = [
    "1110,963,0.5 1095,1011,3 1085,1068,0.5", "1133,965,0.5 1128,995,3 1125,1018,0.5",
    "1172,940,0.5 1168,965,3 1168,988,0.5", "1275,897,0.5 1268,918,3 1264,934,0.5",
    "1298,880,0.5 1295,895,3 1295,911,0.5", "1345,849,0.5 1337,880,3.5 1335,918,0.5",
    "1395,817,0.5 1383,842,3.5 1379,872,0.5", "1441,788,0.5 1425,834,4 1422,892,0.5",
    "1491,761,0.5 1483,795,4 1482,826,0.5", "1520,742,0.5 1533,795,4 1552,849,0.5",
    "1552,730,0.5 1568,742,3.5 1579,761,0.5", "1575,707,0.5 1610,718,4 1637,742,0.5",
    "1652,665,0.5 1679,676,4 1698,695,0.5", "1675,645,0.5 1702,653,4 1725,672,0.5",
    "1737,611,0.5 1791,611,4 1837,626,0.5", "1768,586,0.5 1798,580,3.5 1829,582,0.5",
    "1806,545,0.5 1860,538,4 1920,542,0.5", "1875,511,0.5 1898,503,3 1920,499,0.5",
    "1437,872,0.5 1443,895,2.5 1448,918,0.5", "1360,918,0.5 1362,938,2.5 1364,957,0.5",
    "1568,842,0.5 1578,857,2.5 1587,876,0.5", "991,1026,0.5 987,1042,2.5 983,1057,0.5",
    "1022,1018,0.5 1010,1042,3 1002,1072,0.5",
]

# ---------------------------------------------------------------------------------------- left: lash line, lashes, hair
# thick dark lid edge on the left (centre line with its width)
LASHLINE = ("735,0,40 688,62,38 618,122,34 558,182,32 508,242,30 462,290,34 425,365,36 398,450,36 383,520,32 "
            "378,606,28 371,700,26 371,790,22 379,909,18 398,975,12 428,1012,6 468,1036,2")
# grey lid rim between the lash line and the white
RIM = path("520,250 488,300 450,360 425,420 410,500 398,600 395,700 398,800 408,900 430,990 470,1035! "
           "520,1048 460,1000 440,920 432,820 432,700 437,600 448,500 462,430 480,370 505,310 540,260!")
# light slats between the lashes at the top and the two light wedges of skin between the hair strands
WINDOWS = [
    "338,0 430,0 445,35 432,55 410,80 395,95 378,100 362,72 345,38",
    "505,8 560,5 590,28 578,35 545,52 500,45",
    "467,55 530,60 548,70 515,93 463,93 458,80",
    "427,110 505,110 513,123 497,147 425,148 415,140",
    "425,157 460,160 455,178 430,178",
    "375,213 430,220 425,240 410,265 400,280 385,320 370,350 357,400 350,450 337,500 323,540 312,560 307,540 "
    "307,500 310,450 313,400 323,350 335,320 347,290 360,250",
    "238,140 300,166 308,190 285,240 262,290 245,360 228,425 222,380 225,290 230,200",
]
STRAND_DARK = ("150,0! 270,0 300,38 350,108 400,128 450,175 500,215 540,232 520,262 480,250 440,230 400,215 350,248 "
               "300,165 250,140 200,120 150,100!")
FAR_DARK = "0,0! 240,0 200,50 140,110 95,200 70,320 55,480 45,650 30,800 0,860!"
FAR_STROKES = [
    ("150,140,6 165,250,22 175,400,26 180,560,20 170,700,10", "#5c5657"),
    ("0,720,10 100,770,30 220,850,30 330,930,24 400,990,10", "#666061"),
    ("0,860,8 120,900,26 240,960,26 360,1040,20 420,1080,8", "#5f595a"),
    ("60,1000,6 160,1030,20 260,1080,14", "#625c5d"),
    ("110,560,4 150,640,14 190,720,16 240,790,10 300,840,4", "#6d6768"),
]
# broad dark ribbon of hair crossing the top left (typed off the whole-frame view)
RIBBON_A = "90,0,30 200,45,44 300,90,46 400,170,40 455,225,30 520,262,10"
# the dark lock of hair that comes down from the top left corner and ends in a point by the top of the iris
LOCK_TOP = path("0,0! 178,0 289,67 378,133 467,200 511,239! 467,241 378,213 267,180 133,170 0,192!")
STRAND_MID = "262,290 300,280 307,450 307,560 290,600 270,560 262,450"
# upper lashes: tip (left) to root (lash line), per-point widths
UP_LASHES = [
    "360,57,0.5 400,80,3 430,90,4 463,97,5 497,100,5 530,100,6 563,97,6 597,90,6 630,80,7 655,74,7",
    "433,7,0.5 457,30,3 480,40,4 503,50,5 530,60,5 563,67,6 597,65,6 630,58,7 655,54,7",
    "530,0,0.5 563,20,3 597,30,4 650,33,6",
    "413,140,0.5 440,150,3 480,157,4 517,157,5 563,147,6 597,137,6 650,127,7",
    "380,230,0.5 410,232,3 440,232,3.5 463,228,4 497,222,4",
    "350,270,0.5 397,263,3 447,253,4 497,240,5 547,227,5 597,213,6 650,200,6",
    "470,203,0.5 517,187,4 563,173,5 613,157,6", "490,187,0.5 537,170,4 583,157,5 620,147,6",
    "213,323,0.5 250,340,2.5 290,347,3.5 330,343,4 360,335,4.5 400,330,5 433,313,5 470,295,6",
    "343,316,0.5 370,318,3 400,315,4 433,305,5 470,290,6",
    "302,418,0.5 330,408,3 360,395,4 390,380,4.5 420,360,5 450,340,6",
    "305,480,0.5 330,465,3 355,450,4 380,435,5 420,410,6",
    "300,548,0.5 320,535,3 345,515,4 370,495,5 400,470,6",
    "300,577,0.5 330,560,3 360,540,4 385,515,5 410,490,6",
    "235,625,0.5 280,598,3 325,570,4 380,540,5", "265,660,0.5 300,640,3 335,620,4 385,585,5",
    "265,725,0.5 300,710,3 325,690,4 380,630,5", "220,745,0.5 280,730,3 325,715,4 380,680,5",
    "310,860,0.5 330,840,3 350,820,4 380,775,5", "325,870,0.5 335,860,3 345,845,4 380,815,5",
    "340,905,0.5 350,898,3 360,890,4 380,865,5", "355,960,0.5 362,957,3 370,955,4 380,940,5",
]

HAIR_GUIDES = [pts(s)[0] for s in ("0,60 60,330 120,600 190,850 250,1080", "150,0 200,260 235,520 290,800 360,1080",
                                    "330,0 330,200 300,420 300,650 340,900")]


def _guide_point(u, t):
    """point on the hair flow: u across the guides (0..2), t along them (0..1)"""
    i = min(int(u), len(HAIR_GUIDES) - 2)
    k = u - i
    A, B = HAIR_GUIDES[i], HAIR_GUIDES[i + 1]
    n = len(A) - 1
    s = clamp(t) * n
    j = min(int(s), n - 1)
    q = s - j
    ax, ay = A[j][0] + (A[j + 1][0] - A[j][0]) * q, A[j][1] + (A[j + 1][1] - A[j][1]) * q
    bx, by = B[j][0] + (B[j + 1][0] - B[j][0]) * q, B[j][1] + (B[j + 1][1] - B[j][1]) * q
    return ax + (bx - ax) * k, ay + (by - ay) * k


def hatch_hair(c):
    rg = rng_for("s24 hair hatch")
    for i in range(150):
        u = rg.uniform(0.0, 2.0)
        t0 = rg.uniform(-0.05, 0.8)
        ln = rg.uniform(0.12, 0.34)
        off = rg.uniform(-6, 6)
        P = []
        for k in range(5):
            x, y = _guide_point(u, t0 + ln * k / 4.0)
            P.append((x + off, y))
        dark = rg.uniform(0, 1) < 0.72
        w = rg.uniform(2.0, 9.0)          # soft strands of different weight, not ruled lines
        taper(c, P, w, "#2c2829" if dark else "#a39da0", a=rg.uniform(0.10, 0.26) if dark else rg.uniform(0.07, 0.16),
              w0=0.2, w1=0.1, peak=rg.uniform(0.3, 0.6), blur=1.0 + w * 0.25)


def _hatch_band(c, key, n, region, ang, lmin, lmax, x0, x1, y0, y1, dark, light, a0, a1):
    """short pencil strokes at angle `ang` (degrees) scattered in a box, clipped to `region`"""
    rg = rng_for(key)
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    with clip(c, region):
        for i in range(n):
            x, y = rg.uniform(x0, x1), rg.uniform(y0, y1)
            L = rg.uniform(lmin, lmax)
            bend = rg.uniform(-0.06, 0.06) * L
            P = [(x, y), (x + ca * L * 0.5 - sa * bend, y + sa * L * 0.5 + ca * bend), (x + ca * L, y + sa * L)]
            taper(c, P, rg.uniform(1.0, 2.0), dark if rg.uniform(0, 1) < 0.55 else light, a=rg.uniform(a0, a1),
                  w0=0.2, w1=0.2, blur=0.6)


def hatch_skin(c):
    # cheek under the lower lid: strokes along the lid (it rises about 25 degrees to the right)
    _hatch_band(c, "s24 cheek", 230, SKIN_LOW, -25, 40, 120, 900, 1960, 620, 1090, "#77706f", "#f4f0f3", 0.10, 0.22)
    # grey band of the lower lid: shorter, denser
    _hatch_band(c, "s24 lidband", 120, LBAND, -28, 24, 70, 1100, 1960, 400, 1000, "#5f595b", "#c9c4c6", 0.12, 0.26)
    # shadow on the eyeball: strokes along its diagonal edge
    _hatch_band(c, "s24 shade", 200, SHADE, 128, 40, 130, 1000, 1960, 100, 960, "#6a6669", "#b9b5b9", 0.07, 0.16)
    # upper lid: along the lid
    _hatch_band(c, "s24 toplid", 150, TOPLID, 14, 50, 150, 760, 1960, -10, 320, "#39363a", "#8b878b", 0.10, 0.22)


# ---------------------------------------------------------------------------------------- drawing
def draw_skin(c):
    c.drawPaint(paint("#7d7778"))
    fill(c, SKIN_LOW, shader=lin((1250, 900), (1900, 1080), ["#d8d2d7", "#bdb8bb", "#8a8587"]))


def draw_left(c):
    fill(c, path("0,0! 760,0! 560,200 470,330 400,500 380,700 395,900 470,1080! 0,1080!"), "#5f5a5b")
    fill(c, path(FAR_DARK), "#3e393a", blur=18)
    for s_, colr in FAR_STROKES:
        taper(c, s_, color=colr, blur=8)
    fill(c, path(STRAND_DARK), "#686264", blur=2)
    fill(c, path("150,0! 250,0 255,60 250,140 200,120 150,100!"), "#2c2829", blur=6)
    fill(c, path(STRAND_MID), "#787273", blur=1.5)
    taper(c, RIBBON_A, color="#3a3536", blur=3)
    fill(c, LOCK_TOP, "#2e2a2b", blur=3)
    for i, s in enumerate(WINDOWS):
        fill(c, poly(s) if i < 5 else path(s), "#d6d2d5", blur=1.0)
    hatch_hair(c)


def draw_sclera(c):
    fill(c, TOPLID, shader=lin((1000, 0), (1900, 250), ["#5e5b5d", "#555254", "#474546"]))
    # the lighter fold running along the upper lid
    taper(c, "1250,0,10 1340,30,26 1440,70,30 1520,108,16 1560,124,0", color="#7c797c", a=0.8, blur=6)
    fill(c, WHITE, shader=rad((950, 560), 820, ["#f4f0f5", "#efebf0", "#dcd8dd", "#c4c0c5"], [0, 0.4, 0.75, 1.0]),
         blur=1.5)
    fill(c, SHADE, shader=lin((1100, 900), (1850, 250), ["#9c999d", "#918e92", "#6c696c", "#4c4a4b"],
                              [0, 0.45, 0.8, 1.0]), blur=2.5)
    # darker band of shadow lying on the eyeball just above the lower lid
    taper(c, "1380,768,0 1500,690,22 1660,562,26 1780,466,22 1900,360,12", color="#66636a", a=0.7, blur=5)
    fill(c, STRIP, "#e1dee3", blur=1.0)
    fill(c, LBAND, shader=lin((1200, 980), (1900, 560), ["#a9a4a4", "#979193", "#8c8689"]), blur=1.0)
    hatch_skin(c)
    stroke(c, path(L3, closed=False), "#6f696b", 2.0, a=0.8, blur=0.8)
    taper(c, L1, 7, "#4c484a", w0=0.3, w1=1.0, blur=0.8)
    taper(c, L2, 4, "#6b6567", w0=0.2, w1=1.0, blur=0.8)
    for s in LOW_LASHES:
        P = [p.split(",") for p in s.split()]
        taper(c, " ".join("%s,%s,%.1f" % (x, y, float(w) * 1.8) for x, y, w in P), color="#3b3638", blur=0.7)


def draw_iris(c):
    # grey limbus ring just outside the red
    stroke(c, ellipse(E_OUT[0], E_OUT[1], E_OUT[2] + 7, E_OUT[3] + 7, E_OUT[4]), "#8f8a8e", 14, a=0.9, closed=True,
           blur=2.5)
    with clip(c, IRIS):
        fill(c, IRIS, "#5c2434")
        for (cx, cy, rx, ry), colr in RINGS:
            fill(c, ellipse(cx, cy, rx, ry, TILT), colr, blur=3.0)
        fill(c, PUPIL, "#3c3b3e", blur=2.5)
        fill(c, IRIS_SHADOW, "#2a0510", a=0.66, blur=24)
        # grey haze of the lashes' shadow at the very top
        fill(c, path("560,120! 1000,120! 980,250 860,235 720,250 600,300!"), "#6a5058", a=0.35, blur=30)
        # the two thin rings round the pupil stay visible through the shadow
        stroke(c, ellipse(795, 546, 89, 157, TILT), "#b80d38", 6, a=0.75, closed=True, blur=1.2)
        stroke(c, ellipse(803, 551, 128, 205, TILT), "#b80d38", 4, a=0.6, closed=True, blur=1.5)
        rg = rng_for("p1streak")
        for k in range(26):
            x = 480 + rg.uniform(0, 600)
            fill(c, rect(x, 140, rg.uniform(6, 16), 860), "#ff7090" if k % 2 else "#200008",
                 a=rg.uniform(0.04, 0.09), blur=4)
    stroke(c, IRIS, "#4a3a40", 5, a=0.8, closed=True, blur=1.0)
    with glow_layer(c, 22, 0.8):
        fill(c, ellipse(HL[0], HL[1], HL[2] + 10, HL[3] + 8, HL[4]), "#ff8fb0")
    fill(c, ellipse(*HL), "#faf2f9", blur=8)


def draw_lashline(c):
    fill(c, RIM, "#858183")
    taper(c, LASHLINE, color="#353031", blur=0.8)
    for s in UP_LASHES:
        P = [p.split(",") for p in s.split()]
        taper(c, " ".join("%s,%s,%.1f" % (x, y, float(w) * 1.5) for x, y, w in P), color="#2f2a2b", blur=0.6)


def draw(c):
    draw_skin(c)
    draw_left(c)
    draw_sclera(c)
    draw_iris(c)
    draw_lashline(c)
