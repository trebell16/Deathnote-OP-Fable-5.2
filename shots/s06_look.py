"""Shot 6 (frames 232..254): Light in close-up at the right, leaning in and looking down-left (hair tinted blue-teal, grey face in shadow, red eye), white shirt filling the lower left, pale out-of-focus stone floor behind."""
from dn import *
import skia

from .s06_look_floor import draw_floor
from .s06_look_shirt import draw_shirt
from .s06_look_face import draw_face
from .s06_look_hair import draw_hair


CAM = Cam([
    (232, 0.9998, -0.008, 1.5, 0.4), (233, 0.9998, -0.006, 0.9, 0.5), (234, 0.9998, 0.004, 0.4, 0.5),
    (235, 0.9997, 0.015, -0.7, 0.7), (236, 0.9998, 0.009, 1.7, 1.0), (237, 0.9998, 0.016, 3.0, 1.1),
    (238, 0.9998, 0.014, 3.1, 1.0), (239, 0.9999, 0.010, 2.2, 1.1), (240, 1.0, 0.015, 0.1, 0.7),
    (241, 1.0, 0.008, -0.2, 0.5), (242, 1.0, 0.010, -0.2, 0.4), (243, 1.0, 0.0, 0.0, 0.0),
    (244, 1.0001, -0.003, 0.4, -0.4), (245, 0.9998, -0.006, 2.1, -1.6), (246, 0.9998, -0.002, 3.2, -3.9),
    (247, 0.9999, -0.007, 3.4, -4.9), (248, 1.0, -0.015, 3.3, -5.1), (249, 0.9999, -0.004, 3.4, -4.9),
    (250, 1.0, 0.005, 2.8, -4.1), (251, 0.9997, 0.003, 2.3, -3.7), (252, 0.9996, 0.004, 2.1, -3.7),
    (253, 0.9995, 0.004, 1.9, -3.6), (254, 0.9995, 0.004, 1.9, -3.6),
], smooth=False)

# the back light blooms over the shirt's top edge (no ink line there) and round the hair's left rim
HAZE_SHIRT = path("960,256 1040,258 1100,263 1170,274 1250,280! 1250,300 1170,296 1100,284 1040,276 960,272")
HAZE_RIM = "1350,-5,10 1318,40,22 1293,80,26 1274,120,28 1260,160,30 1250,200,30 1243,250,30 1239,300,34 1238,360,30 1240,430,16"


def draw_haze(c):
    with glow_layer(c, 16, 0.5):
        fill(c, HAZE_SHIRT, "#ffffff")
        taper(c, HAZE_RIM, color="#f4fbfb")
    with glow_layer(c, 40, 0.22):
        fill(c, ellipse(1180, 300, 190, 70, 8), "#ffffff")


def _art(cv):
    draw_floor(cv)
    draw_shirt(cv)
    draw_face(cv)
    draw_hair(cv)
    draw_haze(cv)


def draw(c, f, ctx):
    c.drawPaint(paint("#d8dbc8"))
    # art is drawn with a 20 px margin so the shake never shows an edge
    img, ppa = ctx.cache("s06_look_art", 1960, 1120, lambda cv: (cv.translate(20, 20), _art(cv)), res=1.0)
    with xf(c, m=CAM.matrix(f)):
        draw_image(c, img, -20, -20, 1960, 1120)
    with layer(c, blend="mul"):
        c.drawPaint(paint("#ffffff"))
        fill(c, rect(-10, 860, 1420, 240), shader=lin((0, 860), (0, 1080), ["#ffffff", "#f2f2f2", "#e8e8e8", "#dfdfdf"],
                                                       [0.0, 0.3, 0.65, 1.0]))
        fill(c, rect(1200, 850, 740, 250), shader=lin((1200, 0), (1400, 0), [col("#fff", 0.0), col("#fff", 1.0)]))
