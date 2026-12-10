from dn import *
import skia

from .s24_eyes_iris import epath, fibres

EO = (835.0, 583.0, 478.0, 672.0, -13.0)
EP = (878.0, 542.0, 122.0, 252.0, -12.0)
IRIS = epath(EO)
RED, DEEP, MIDDLE, RIM, PUPIL = "#9b0021", "#5c1224", "#70222f", "#611b2f", "#343030"
R_A = (863.0, 536.0, 168.0, 277.0, -12.0)    # thin bright ring | deep ring
R_B = (855.0, 541.0, 208.0, 333.0, -12.0)    # deep ring | inner bright ring
R_C = (830.0, 588.0, 304.0, 410.0, -15.0)    # inner bright ring | middle band
R_D = (836.0, 585.0, 372.0, 520.0, -16.0)    # middle band | outer bright ring
R_E = (838.0, 584.0, 428.0, 600.0, -15.0)    # outer bright ring | rim
BANDS = [(EO, RIM), (R_E, RED), (R_D, MIDDLE), (R_C, RED), (R_B, DEEP), (R_A, RED), (EP, PUPIL)]   # outside in

SHADOW = path("250,-60! 1070,-60! 1040,115 910,150 790,212 685,300 625,392 606,440! 606,500! 250,500!")

SHADOW_IN = path("250,-60! 700,-60! 690,140! 650,200! 640,430! 606,500! 250,500!")

LASHLINE = "329,-10,30 314,0,30 286,95,32 252,190,34 229,305,36 214,429,38 205,533,40 205,667,40 214,810,38 " \
           "229,952,36 238,1086,34"
# grey lid rim between the lash line and the iris, white crescent from y ~530 down
SCL_GREY = path("329,-10 286,95 252,190 229,305 214,429 205,533 205,667 214,810 229,952 238,1086! 448,1086! "
                "381,667 343,381 362,190 400,-10!")
SCL_WHITE = path("314,533 286,667 276,810 286,952 305,1086! 448,1086! 400,533 362,429!")
LASHES = [
    "57,10,1 143,29,5 238,29,8 314,19,10", "76,205,1 152,162,5 238,124,8 314,95,10",
    "67,324,1 162,276,5 238,238,8 286,219,10", "86,419,1 152,343,5 229,286,8 267,257,10",
    "76,495,1 152,429,5 219,381,8 248,352,10", "48,571,1 143,514,5 219,448,8 238,429,10",
    "57,629,1 143,581,5 210,533,8 229,514,10", "38,714,1 133,667,5 205,610,8 224,590,10",
    "57,800,1 133,743,5 205,686,8 224,667,10", "67,876,1 143,838,5 210,790,8 229,771,10",
    "95,962,1 152,914,5 214,857,8 233,838,10", "114,1029,1 162,990,5 224,933,8 238,914,10",
]
HAIR = ["67,552,2 81,667,10 90,810,14 95,952,14 95,1086,12", "29,0,2 43,143,8 48,286,10 52,429,8"]
FARDARK = path("-10,-10! 38,-10 43,286 38,571 33,857 38,1086! -10,1086!")
LIGHT_WIN = path("133,76 190,76 171,238 143,429 105,533 76,533 95,286")

# lower lid (lower right): shadow edge, lid line
LSHADE = "1400,1085 1515,1000 1700,850 1920,685 1960,655"
LLINE = "1712,1080 1800,1000 1920,872 1960,835"


def draw_bg(c):
    c.drawPaint(paint("#eceaee"))
    c.drawPaint(paint(shader=rad((1500, 400), 900, ["#f1eef2", "#e9e6ea", "#d8d5d9"], [0, 0.6, 1.0])))
    # the sclera greys towards the right edge (ref 2971: ~#c8 at x 1700..1920)
    c.drawPaint(paint(shader=lin((1450, 450), (1950, 250), ["#b4b1b500", "#b4b1b560"])))
    c.drawPaint(paint(shader=lin((1250, 650), (1650, 1100), ["#00000000", "#00000050"])))
    fill(c, path(LSHADE + "! 1960,1100! 1400,1100!"), shader=lin((1500, 1050), (1900, 650), ["#9a979a", "#8a878a"]),
         blur=1.5)
    fill(c, path(LLINE + "! 1960,1100! 1580,1100!"), "#6e6a6c")
    taper(c, LLINE, 7, "#3e3a3c", w0=0.4, w1=1.0)
    for s in ("1790,1080,0.5 1800,1030,3 1815,990,0.5", "1850,1080,0.5 1858,1020,3 1875,975,0.5",
              "1900,1060,0.5 1905,1000,3 1915,950,0.5"):
        taper(c, s, color="#3a3537")
    # left: hair and lashes
    fill(c, path("-10,-10! 560,-10! 300,300 230,700 300,1100! -10,1100!"), "#4a4647")
    fill(c, LIGHT_WIN, "#a8a4a7", blur=1.5)
    fill(c, FARDARK, "#2e2a2b", blur=6)
    c.drawPaint(paint(shader=lin((300, 300), (150, 0), ["#00000000", "#00000060"])))
    for h in HAIR:
        taper(c, h, color="#353132", blur=2)
    fill(c, SCL_GREY, "#7d797d", blur=2)
    fill(c, SCL_WHITE, shader=lin((300, 550), (330, 1080), ["#c8c5c9", "#a6a2a6"]), blur=6)
    # grey ring round the iris (eyeball shading)
    stroke(c, epath((EO[0], EO[1], EO[2] + 25, EO[3] + 25, EO[4])), "#bdb9bd", 40, a=0.8, closed=True, blur=6)


def draw_iris(c):
    with clip(c, IRIS):
        for E_, colr in BANDS:
            fill(c, epath(E_), colr, blur=3.0)
        fibres(c, R_D, R_C, 0.0, 1.0, 300, "#e8889a", 4.0, a=0.35, seed="p2mid", lmin=0.3, lmax=0.7, blur=2.0)
        fibres(c, R_E, R_D, 0.1, 1.05, 150, "#6a0a1e", 3.5, a=0.25, seed="p2out", lmin=0.3, lmax=0.7, blur=2.0)
        fibres(c, R_B, R_A, -0.1, 1.1, 110, "#d0607a", 3.0, a=0.25, seed="p2in", lmin=0.4, lmax=0.9, blur=2.0)
        with clip(c, diff(SHADOW, epath(R_D))):       # the lid's shadow lies outside the middle band
            fill(c, SHADOW, "#300512", a=0.7, blur=3)
            fibres(c, EO, EP, 0.70, 0.96, 120, "#c86a7c", 4.0, a=0.4, seed="p2sh", lmin=0.3, lmax=0.6,
                   ang0=150, ang1=300, blur=1.5)
        with clip(c, SHADOW_IN):
            fill(c, SHADOW_IN, "#300512", a=0.62, blur=6)
            fibres(c, EO, EP, 0.3, 0.75, 160, "#c86a7c", 3.5, a=0.35, seed="p2shi", lmin=0.3, lmax=0.6,
                   ang0=150, ang1=290, blur=1.5)
    stroke(c, IRIS, "#4a2a33", 8, a=0.9)
    with glow_layer(c, 30, 0.9):
        fill(c, ellipse(735, 425, 105, 190, -6), "#ff5a80")
    fill(c, ellipse(735, 425, 78, 160, -6), "#fbf4f8", blur=16)


def draw_lashes(c):
    taper(c, LASHLINE, color="#2e2a2b")
    for s_ in LASHES:
        taper(c, s_, color="#2c2829")


def draw(c):
    draw_bg(c)
    draw_iris(c)
    draw_lashes(c)
