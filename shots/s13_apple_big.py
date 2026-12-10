"""Shot 13 phase 2/3: the huge glossy red apple held in a pale hand, on black. The shot zooms this whole composition (see s13_apple.py)."""
from dn import *
import skia

APPLE = path("600,-60 567,22 522,67 483,133 444,222 420,300 411,367 405,467 408,556 420,640 444,700 480,780 "
             "520,900 555,1000 590,1130! 1240,1130! 1250,1000 1300,956 1350,880 1400,800 1440,720 1460,690 1478,611 "
             "1494,500 1500,367 1489,244 1467,144 1440,80 1422,56 1390,10 1367,-60!")
# window of the reflected scene (soft mask, apple coordinates)
WIN_C = (950, 470)


def window(top=0.0):
    t = float(top)
    return path("688,%.1f 795,%.1f 900,%.1f 1100,%.1f 1185,%.1f 1215,%.1f 1215,450 1195,560 1150,640 1070,700 960,722 "
                "840,705 735,650 684,540" % (400 + 0.4 * t, 340 + t, 328 + t, 326 + t, 326 + t, 352 + 0.7 * t))


WINDOW = window(0.0)
RIM = "700,96 752,108 820,104 872,115 915,133 960,142 1012,142 1060,128 1110,106 1180,100 1252,104 1300,92"
HOLLOW = path("640,-60! 700,96 752,108 820,104 872,115 915,133 960,142 1012,142 1060,128 1110,106 1180,100 1252,104 "
              "1300,92 1350,-60!")

# ---------------------------------------------------------------------------------------- left hand
# three fingers up the left side of the apple (cel shaded: lit strip on the left of each, grey towards the apple)
F1 = path("350,527 349,490 350,465 356,447 366,438 378,436 392,440 398,452 400,470 396,500 392,527")
F1_SH = path("372,470 380,450 392,442 398,452 400,470 396,500 392,530 370,530")
F2 = path("336.7,556.7 348,538 363.3,528 378,528 390,532 400,541 410,553.3 426.7,600 436.7,640 446.7,680 450,700! "
          "451,760 446,860 450,926.7 466.7,966.7 490,1013.3 523.3,1090! 500,1090! 463.3,1046.7 433.3,1006.7 406.7,953.3 "
          "383.3,893.3 356.7,826.7 343.3,786.7 336.7,746.7 326.7,720 323.3,680 331.3,613.3")
F2_LIT = path("336.7,556.7 348,538 363.3,528 372,530 376.7,543.3 370,600 360,666.7 356.7,733.3 370,773.3 383,840 "
              "396.7,906.7 416.7,966.7 433.3,1003.3! 406.7,953.3 383.3,893.3 356.7,826.7 343.3,786.7 336.7,746.7 "
              "326.7,720 323.3,680 331.3,613.3")
NAIL2 = path("338,560 353.3,570 360,600 362,653.3 356.7,666.7 346.7,663.3 338,626.7 335.3,586.7")
SLIVER2 = path("324,682 330,676 334,700 336,730 332,734 326,712")
F3 = path("448.7,706.7 453.3,690 470,683.3 490,686.7 502,696.7 516.7,713.3 530,746.7 540,786.7 546.7,826.7 550,880 "
          "570,933.3 603.3,986.7 643.3,1026.7 690,1060 730,1100! 523.3,1100! 510,1053.3 490,1013.3 466.7,966.7 "
          "450,926.7 442,893.3 446.7,853.3 451.3,800 450,746.7")
F3_LIT = path("448.7,706.7 453.3,690 470,683.3 484,685 490,693.3 483.3,746.7 476.7,800 490,853.3 483.3,906.7 496.7,960 "
              "520,1013.3 540,1066.7 548,1100! 523.3,1100! 510,1053.3 490,1013.3 466.7,966.7 450,926.7 442,893.3 "
              "446.7,853.3 451.3,800 450,746.7")
NAIL3 = path("456.7,726.7 470,720 476.7,740 478,786.7 470,803.3 456.7,800 451.3,773.3")
PALM = path("410,553 436.7,640 450,700 451,760 446,860 450,926.7 466.7,966.7 490,1013.3 523.3,1100! 400,1100! 400,950 "
            "383,893 400,800 420,700")
# heel of the right hand under the apple at the lower right: lit crescent outside, grey towards the apple
HEEL = path("1423.3,768! 1450,793.3 1483.3,820 1510,846.7 1536.7,886.7 1563.3,940 1590,993.3 1610,1033.3 1630,1100! "
            "1220,1100! 1250,1033 1283,1000 1330,940 1373,873 1406.7,806.7")
HEEL_LIT = path("1423.3,768! 1450,793.3 1483.3,820 1510,846.7 1536.7,886.7 1563.3,940 1590,993.3 1610,1033.3 1630,1100! "
                "1532,1100! 1526.7,1053.3 1516.7,1006.7 1503.3,960 1476.7,913.3 1443.3,880 1420,846.7 1410,813.3")

HAND_INK = "#262224"
HAND_LIT = "#dfd5d7"
HAND_SH = "#8c8384"


def draw_apple_body(c):
    """black ground, red apple with its shading (no reflection, no highlights)"""
    c.drawPaint(paint("#000"))
    # red halo round the apple on black
    fill(c, APPLE, "#b0001c", a=0.6, blur=16)
    with clip(c, APPLE):
        c.drawPaint(paint(shader=lin((0, 0), (0, 1080), ["#c0061a", "#c8051c", "#b80416", "#82030a", "#400003"],
                                         [0, 0.14, 0.28, 0.56, 1])))
        # glossy left flank and right shoulder: saturated light red
        fill(c, ellipse(668, 340, 118, 235, 8), "#f6082e", a=0.95, blur=60)
        fill(c, ellipse(708, 172, 120, 72, -15), "#ee0424", a=0.8, blur=45)
        fill(c, ellipse(1310, 190, 130, 130), "#de0822", a=0.85, blur=55)
        fill(c, ellipse(1432, 262, 55, 105, -8), "#f00a2e", a=0.6, blur=34)
        fill(c, ellipse(1230, 520, 110, 120), "#c80a1a", a=0.45, blur=60)
        # darker middle of the top, the turn of the form at both sides
        fill(c, ellipse(1040, 205, 200, 50), "#8c0009", a=0.8, blur=40)
        fill(c, ellipse(462, 520, 62, 240, -3), "#560004", a=0.85, blur=30)
        fill(c, ellipse(1450, 540, 62, 270, 4), "#5e0005", a=0.65, blur=36)
        fill(c, ellipse(760, 640, 240, 90, 12), "#c20a1e", a=0.35, blur=60)
        # the lower left turns away from the light: deep, nearly black red (single points on 1920: #56000d at
        # 550,700 and #360005 at 600,900)
        fill(c, ellipse(545, 860, 150, 250, -16), "#240003", a=0.6, blur=60)
        fill(c, ellipse(900, 850, 200, 100), "#8a0410", a=0.4, blur=60)
        # the hollow round the stem, with the lit edges of the two shoulders running into it
        fill(c, HOLLOW, shader=lin((0, 0), (0, 140), ["#62000a", "#4a0006", "#2c0004", "#2e0003"], [0, 0.35, 0.65, 1]), blur=5)
        fill(c, ellipse(965, 100, 150, 42), "#260003", a=0.8, blur=22)
        # the hollow fades into the lit shoulders at both ends
        fill(c, ellipse(660, 40, 90, 70, -20), "#c0061a", a=0.9, blur=30)
        fill(c, ellipse(1310, 40, 80, 70, 20), "#a40410", a=0.85, blur=30)
        fill(c, ellipse(962, 168, 120, 20), "#6c0004", a=0.75, blur=12)
        stroke(c, RIM, "#e8102c", 6, a=0.45, blur=4)
        # rim light down the right edge, a duller one low on the left
        stroke(c, "1440,90 1475,170 1494,280 1498,380 1490,480 1476,600", "#ff3048", 14, a=0.8, blur=8)
        stroke(c, "425,640 450,710 485,790 525,900 560,1000", "#c8102a", 16, a=0.55, blur=10)
    stroke(c, APPLE, "#2a0004", 3, closed=True)


def draw_stem(c):
    taper(c, "951,36,11 954,55,10.5 958,78,9.5 964,100,8.5 969,120,7.5 969,138,6", color="#5a4634")
    taper(c, "949,38,4.5 952,58,4.5 956,80,4 961,102,3.5 966,122,3", color="#a8946e")
    fill(c, "938,33! 958,15! 975,25! 960,42!", "#c8b89c")
    stroke(c, "938,33! 958,15! 975,25! 960,42!", "#4a3a2c", 1.6, closed=True)


def draw_highlights(c, a=1.0):
    """specular highlights on the apple skin (apple coordinates)"""
    with layer(c, a=a, blend="screen"):
        # a little white glow of the sky at the top of the reflection (the big haze over the whole window is gone:
        # it washed the reflected scene out; the sun's bloom is draw_bloom now)
        fill(c, ellipse(940, 385, 170, 60, -4), "#ffffff", a=0.22, blur=40)
        fill(c, ellipse(625, 287, 24, 23), "#fff4e4", blur=8)
        fill(c, ellipse(1325, 247, 12, 16), "#ffeedd", blur=6)
        fill(c, ellipse(1416, 165, 23, 50, -20), "#ffeedd", blur=10)
        fill(c, ellipse(498, 160, 34, 96, 25), "#ffdcbc", a=0.9, blur=13)
        fill(c, ellipse(1475, 300, 12, 90, -5), "#ff6070", a=0.6, blur=10)


BLOOM_C = Track([(1870, (1210.0, 366.0)), (1880, (1242.0, 325.0)), (1900, (1234.0, 328.0))])


def draw_bloom(c, f):
    a = ramp(f, 1861, 1869)
    if a <= 0:
        return
    cx, cy = [float(v) for v in BLOOM_C(f)]
    g = 0.7 + 0.3 * a                       # it grows as it comes in
    with layer(c, a=a, blend="screen"):
        fill(c, ellipse(cx, cy, 98 * g, 88 * g, -12), "#ff8a48", a=0.45, blur=18)          # warm halo on the red
        # (single points: #feecb7 on 1870, #fef8c9 on 1890, #fff7e2 on 1920: it pales as the camera pulls back)
        fill(c, ellipse(cx, cy, 84 * g, 75 * g, -12), mix("#ffedb4", "#fff6da", ramp(f, 1870, 1905)), blur=8)
        fill(c, ellipse(cx - 78, cy + 20, 84 * g, 46 * g, -18), "#fff6d2", a=0.92, blur=13)   # its tongue towards the sky


def _cel(c, shape, lit=None, sh=None):
    fill(c, shape, HAND_SH)
    if lit is not None:
        with clip(c, shape):
            fill(c, lit, HAND_LIT, blur=0.8)
    if sh is not None:
        with clip(c, shape):
            fill(c, sh, HAND_SH, blur=0.8)


def draw_hand(c):
    # soft white glow of the lit skin on the black ground
    with glow_layer(c, 14, 0.5):
        for p in (F1, F2_LIT, F3_LIT, HEEL_LIT):
            fill(c, p, "#e8e0e2")
    fill(c, F1, HAND_LIT)
    with clip(c, F1):
        fill(c, F1_SH, HAND_SH, blur=0.8)
    stroke(c, F1, HAND_INK, 2.6, closed=True)
    fill(c, PALM, shader=lin((0, 600), (0, 1080), ["#8c8384", "#857c7d", "#7a7173"]))
    _cel(c, F2, F2_LIT)
    stroke(c, F2, HAND_INK, 2.8, closed=True)
    fill(c, NAIL2, "#9b9395")
    stroke(c, NAIL2, HAND_INK, 2.0, closed=True)
    fill(c, SLIVER2, "#9b9395")
    _cel(c, F3, F3_LIT)
    with clip(c, F3):
        fill(c, "520,900 560,930 620,990 700,1060 700,1100 560,1100 540,1000", "#6e6567", a=0.7, blur=14)
    stroke(c, F3, HAND_INK, 2.8, closed=True)
    fill(c, NAIL3, "#9b9395")
    stroke(c, NAIL3, HAND_INK, 2.0, closed=True)
    # right hand heel
    fill(c, HEEL, shader=lin((1300, 0), (1500, 0), ["#7f7375", "#908686"]))
    with clip(c, HEEL):
        fill(c, HEEL_LIT, HAND_LIT, blur=1.0)
    stroke(c, "1423.3,768 1450,793.3 1483.3,820 1510,846.7 1536.7,886.7 1563.3,940 1590,993.3 1610,1033.3 1626,1085",
           HAND_INK, 2.0, a=0.6)
