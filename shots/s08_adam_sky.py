"""the soft blue-violet shadow shapes, pencil hatching along their undersides, the long pale light rays that cross diagonally, and the pale flame forms with ink lines under the cloud. formula divided out (cloud #e6e3e6, shadows #b6b5c9 / #9d9dbf / #a9a8c8). Hatching and rays are procedures along"""
import math

from dn import *
import numpy as np
import skia

from .s08_adam_base import *
from .s08_adam_wc import pencil, pencils, pool, scumble

F4 = 440
K4 = dict(F=F4)
RAY_DEG = 32.5                    # the rays run down to the right at this slope (same as the beams)

CLOUD = ("60,262 46,196 84,150 70,104 116,88 120,40 190,36 220,8 290,14 334,-10 420,10 500,-10 600,20 700,50 720,300 "
         "700,560 40,580 26,470 54,400 30,330")
# shadow shapes: (outline, colour, alpha, blur, hatch angle, hatch count)
SHADOWS = (
    ("-40,330 30,338 60,372 90,405 104,440 100,456 78,470 40,480 -40,492", "#a9a9c6", 0.62, 8, 52, 60),
    ("-40,480 40,476 70,500 80,540 50,566 -40,570", "#a9a9c6", 0.5, 9, 48, 36),
    ("170,372 215,378 262,420 268,470 240,476 200,440 176,410", "#b6b5c9", 0.6, 9, 50, 30),
    ("300,-30 350,20 400,10 440,35 500,25 560,45 610,30 624,-30", "#a9a8c8", 0.55, 9, 34, 60),
    ("620,196 668,200 704,230 700,262 660,252 628,228", "#b9b6d2", 0.5, 9, 34, 14),
    ("400,350 470,335 560,370 570,420 500,430 430,400", "#cfcadd", 0.3, 16, 38, 0),
    ("461,426 479,448 500,473 521,487 539,501 543,523 532,530 514,498 493,484 479,466", "#bdb8cc", 0.6, 3, 50, 22),
    ("240,150 300,136 352,170 340,214 296,222 250,196", "#d2cfe0", 0.25, 18, 40, 0),
    ("100,214 150,200 190,232 180,280 135,290 104,258", "#c6c4d8", 0.25, 18, 46, 0),
)
# long pale rays: start point (frame 440) and length
RAYS = ((330, -5, 150, 4.0, 0.5), (365, -5, 170, 3.0, 0.45), (410, 0, 120, 5.0, 0.35), (560, 190, 150, 4.0, 0.45),
        (592, 178, 130, 3.0, 0.4), (430, 400, 170, 4.0, 0.45), (470, 395, 150, 3.0, 0.4), (520, 430, 110, 5.0, 0.3),
        (150, 300, 200, 6.0, 0.25), (230, 258, 180, 4.0, 0.3), (60, 120, 220, 7.0, 0.22), (300, 80, 200, 5.0, 0.25))


def sky_ul(c):
    # the lit cloud: one typed mass, soft, pushed back from the dark corner
    fill(c, P(CLOUD, F4), "#e6e3e6", a=0.82, blur=16)
    wash(c, "150,90 330,60 520,90 600,220 560,360 380,400 220,360 140,230", "#f2eff1", a=0.6, blur=30, **K4)
    for spec, col_, a_, bl, ang, n in SHADOWS:
        p = P(spec, F4)
        fill(c, p, col_, a=a_, blur=bl)
        # pencil hatching along the underside (the lower part of the shape reads darker)
        if n:
            scumble(c, p, ("sky", spec[:12]), ang, n, ["#8684a4", "#9a98b6"], a=0.2, length=(10, 28), width=(0.4, 0.9), jitter=9)
    # the dark stroke inside the left shadow, creases
    for s_, w_, a_ in (("68,392 84,408 98,432 102,452", 6.0, 0.5), ("20,350 44,372 60,400", 4.0, 0.3),
                       ("170,395 196,410 214,440", 4.0, 0.12), ("486,428 504,441 518,455 532,464 545,473 550,487", 1.6, 0.75),
                       ("643,487 629,501 614,516 604,525", 1.5, 0.7), ("657,484 650,498 636,512 629,525", 1.4, 0.65),
                       ("596,530 593,551 591,573", 1.3, 0.55), ("582,530 575,551 568,573", 1.3, 0.55),
                       ("500,473 514,490 524,510", 1.2, 0.5)):
        if w_ > 3:
            L(c, s_, w_, "#77779a", a=a_, blur=2.2, **K4)
        else:
            pencil(c, s_, w_, "#5e5a6c", a=a_, restate=0.3, **K4)
    fill(c, P("643,487 657,484 652,500 640,514 629,525 616,520 628,504", F4), "#d8d4dc", a=0.7, blur=1.2)
    # puffs of the lit cloud along its edge towards the dark corner (typed places, read on the boosted view of 454)
    for x_, y_, r_ in ((78, 112, 26), (128, 66, 30), (196, 44, 28), (262, 22, 30), (60, 170, 24), (44, 236, 22),
                       (36, 300, 20), (150, 110, 34), (100, 160, 30), (330, 16, 26)):
        ax, ay = A(x_, y_, F4)
        c.drawCircle(ax, ay, D(r_, F4), paint("#ebe7ea", 0.5, None, None, D(r_, F4) * 0.45))
    tex_fill(c, rect(-MARG, -MARG, AW, AH), noise(0.05, 0.05, 3, 31.0, gain=1.4), a=0.04, blend="mul")
    t = math.tan(math.radians(RAY_DEG))
    with layer(c, blend="screen"):
        for x0, y0, ll, w, a in RAYS:
            L(c, "%g,%g %g,%g" % (x0, y0, x0 + ll, y0 + ll * t), w * 1.3, "#ffffff", a=a * 0.6, w0=0.1, w1=0.1, blur=w * 0.6, **K4)
