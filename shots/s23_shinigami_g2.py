"""Shot 23, G2: the dark-furred head with the big teal eye and the pale slotted jaw (top left, in view about 2892..2940), plus the mottled olive creature and the grey forms left of it. The pass-2 drawing (a white box with four maroon fingers on a pale slab) read as a bright shape entering the top a light-grey jaw with three maroon slots and an outlined tooth arch, three glowing green beads under it. Flat layer, PURE PAN SHIFT. Nothing is"""
from dn import *
import skia

KEY = 2920
BBOX = (-60, -120, 480, 580)

# ---- the creature behind, left: dark olive with tan patches (40,60 / 180,120), grey forms under it (120,260)
BACK = path("-60,-120 215,-120 205,0 200,100 215,200 222,240 222,335 -60,335")
TAN = ["30,0 110,0 105,25 60,30 28,22", "62,48 157,48 150,70 100,78 60,68",
       "81,76 200,76 205,138 160,140 140,120 100,115 80,100", "143,138 200,138 200,162 150,160", "0,30 28,30 28,76 0,76",
       "20,-60 90,-70 150,-50 140,-25 70,-20 25,-30"]
GREY = ["25,215 70,205 120,210 160,205 185,222 180,250 150,262 110,255 70,262 35,250",
        "60,268 110,262 150,270 172,262 168,292 120,300 75,296"]
GAPS = [(70, 232), (105, 228), (140, 236), (95, 280), (135, 282), (160, 246)]

# ---- the head: black fur (250,150), teal eye (300,55 / 330,90 / 270,60)
FUR = path("200,-30 240,-50 300,-55 350,-45 381,-10 378,95 372,157 381,224 370,240 350,232 330,246 310,236 290,250 "
           "275,238 262,246 240,236 224,222 205,200 195,140 196,60")
DRIPS = ["240,205,8 241,232,6 243,246,1", "262,205,8 264,235,7 266,252,1", "279,205,9 282,240,8 284,262,1",
         "300,205,9 302,245,8 304,268,1", "320,205,9 322,246,8 325,270,1", "343,205,9 346,240,7 348,262,1",
         "363,205,8 366,232,6 368,250,1"]
EYE = (305, 71, 57)

# ---- the jaw: light grey (330,330), shaded on the left (230,300), maroon slots (345,345)
JAW = path("224,219 262,240 300,244 340,240 381,224 390,267 393,305 388,343 381,381 376,410 364,432 331,440 286,432 "
           "271,414 248,390 229,352 224,314 221,267")
SLOTS = ["243,238 260,243 257,281 250,305 240,310 238,271", "264,295 279,286 281,324 276,362 262,376 255,352 257,319",
         "340,281 355,276 357,305 355,352 345,376 338,362 339,314"]
ARCH = ["320,276 329,270 339,274 343,295 340,333 333,371 329,381", "320,276 318,305 314,343 310,371"]
MARKS = [(300, 274, 5, 8, 20), (374, 281, 7, 14, 10), (236, 345, 7, 16, 12), (317, 366, 11, 14, 30), (277, 388, 5, 11, 15),
         (336, 386, 7, 9, 30)]
BEADS = [(286, 421), (331, 429), (364, 419)]


def draw_G2(c):
    with layer(c, blur=1.3):
        fill(c, BACK, "#1c170d", blur=2)
        with clip(c, BACK):
            for t in TAN:
                fill(c, t, "#55482f", blur=4)
            for g in GREY:
                fill(c, g, "#444240", blur=2.5)
            for x, y in GAPS:
                fill(c, ellipse(x, y, 6, 12, 15), "#15140f", blur=1.5)
        fill(c, JAW, shader=lin((225, 300), (390, 300), ["#696768", "#8e8b8e", "#8e8d90"], [0, 0.45, 1.0]))
        with clip(c, JAW):
            fill(c, "224,219 300,244 381,224 385,250 300,262 222,250", "#4f4e51", a=0.6, blur=6)   # shade under the fur
            for x, y, rx, ry, rot in MARKS:
                fill(c, ellipse(x, y, rx, ry, rot), "#4f4e51", blur=1.2)
        for s in SLOTS:
            sp = path(s)
            fill(c, sp, "#3b1d28", blur=0.8)
            stroke(c, sp, "#1a1a1c", 2.0, a=0.8, closed=True, blur=0.6)
        for a in ARCH:
            stroke(c, path(a, closed=False), "#26262a", 3.0, blur=0.7)
        stroke(c, JAW, "#1a1a1c", 2.6, closed=True, blur=0.7)
        fill(c, FUR, "#191b18", blur=2.5)
        for d in DRIPS:
            taper(c, d, color="#191b18")
        for x, y in BEADS:                                    # glowing green beads (325,428)
            fill(c, circle(x, y, 15), "#0f2a1c", blur=1.5)
            fill(c, circle(x, y, 11), "#4c7258", blur=1.5)
            fill(c, ellipse(x, y - 1, 6, 8, 20), "#c8ffd8", a=0.95, blur=3)
    ex, ey, r = EYE
    eye = circle(ex, ey, r)
    fill(c, circle(ex, ey, r + 3), "#0b1114", blur=5)
    fill(c, eye, shader=rad((ex + 4, ey - 24), r * 1.5, ["#5f97a4", "#3e7e8f", "#1b4049", "#0c1c22"], [0, 0.25, 0.6, 1.0]),
         blur=4)
    with clip(c, eye):
        fill(c, ellipse(ex + 2, ey - 28, 26, 18, 10), "#a8d4dc", a=0.8, blur=12)
