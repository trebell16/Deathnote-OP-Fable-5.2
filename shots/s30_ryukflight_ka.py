"""s30 view 1, the first drawing (3154..3161): the close framing that opens the shot, typed in the screen s30_ryukflight_k (head parts -> draw_head, collar outline + 30 blades -> draw_mane), so the opening and the rest of view 1 are the same character. --gain 2.0 (body). Before 3158 the shot shows THE ENTRY (draw_entry, bottom of this file): the same figure lunging in from the upper left, dark and soft, with the red beam trailing from the eye. #181e23)."""
import math

from dn import *
import numpy as np
import skia

from . import s30_ryukflight_k as kk

# ---------------------------------------------------------------------------------------------- head, 3159
# the profile head, with the parts of the K80 head (hair = brow junction + twelve spikes + back / ear / hairline)
HA = {
    "NECK": "640,200 660,196 680,200 690,240 690,300 680,340 660,348 644,340 636,300 636,240",
    "SIDE": "500,150 540,144 590,142 640,146 660,170 664,240 662,320 656,400 640,440 604,436 598,404 562,366 "
            "545,300 520,240 505,190",
    "EARB": "654,230 650,190 654,158 666,142 682,138 698,144 710,162 713,200 700,236",
    "EARR": "654,218,2 652,172,5 664,147,6 684,140,6 702,148,5 716,176,2",
    "RING": "686,318 692,316 696,320 694,326 688,326 684,322",
    # lit face: top tip, down the forehead and nose bridge to the brow notch, the nose to its tip, back under the
    # eye, the cheek triangle (bottom-left corner, top corner), and over the eye back to the top
    "FACE": "487,129! 478,140 470,152 460,165 452,178 446,192 441,208 439,225 437,245 435,265 434,285 433,300 "
            "432,312! 445,318 455,326 460,345 458,360 454,376! 462,372 470,362 480,350 491,339 497,350 504,357! "
            "518,360 532,361 538,345 540,326 542,305 543,289 544,268 543,250! 530,254 516,247 505,238 497,226 "
            "493,212 493,198 496,184 498,170 498,158 496,148 493,140 490,133",
    "FSH": "474,160 484,154 493,160 495,175 494,190 491,204 486,214 480,212 477,198 474,184 472,170",
    "NOSE": "441,205,5 436,245,9 434,283,10 434,311,7",
    "SOCK": "462,262 482,256 504,262 512,280 510,302 498,318 480,320 464,312 456,296 456,276",
    "UEYE": "470,318 482,322 494,326 492,338 482,342 472,336 468,326",
    "CREASE": "500,330 506,340 512,350",
    "FSTRAND": "470,170 468,182 466,194",
    # the dark under the nose and the open mouth, back to the corner of the jaw
    "MOUTH": "506,372 516,364 532,362 548,360 566,364 585,378 597,402 590,420 574,438 556,448 536,440 520,428 "
             "510,412 506,392",
    # teeth: the front fang, then the upper row back along the gum; the lower row standing on the jaw
    "UT": ["491,381! 502,380! 498,406!", "517,374! 530,371! 526,396!", "531,371! 545,368! 541,396!",
           "545,368! 558,366! 555,392!", "558,367! 570,371! 566,394!", "569,373! 580,380! 574,402!",
           "579,383! 588,391! 581,406!"],
    "LT": ["514,418! 527,424! 522,398!", "527,424! 540,428! 536,402!", "540,430! 553,434! 549,408!",
           "553,432! 565,428! 561,404!", "565,426! 576,418! 572,400!", "576,416! 585,408! 581,396!"],
    # the lit jaw strip running down from the corner of the mouth, and the long chin
    "JAW": "597,401 604,408! 590,432 602,452 620,448 635,445! 643,482 641,520 629,537 613,539! 602,523 596,490 "
           "588,462 557,459! 575,428",
    "JAWL": "590,462,2 596,480,4 600,494,4 603,510,4 606,524,4 620,539,2",
    "CHK": "548,246 566,240 586,244 600,262 606,300 606,340 602,378 596,398 580,384 562,362 550,326 546,286",
    # lit plane = the cheek triangle (the forehead and nose flank are the mid-grey shadow tone here, with the
    # pale ridge NOSE); lip line from the corner of the mouth up toward the ear
    "LIT": "543,250! 530,268 513,301 491,339 497,350 504,357! 518,360 532,361 538,345 540,326 542,305 543,289 "
           "544,268",
    "LIP": "597,402,2 603,360,6 604,310,6 600,262,2",
    "HAIR": "437,236! 400,228 332,215! 372,205 393,201! 350,180 293,154! 345,152 372,150! 350,110 319,16! "
            "352,60 379,89! 372,40 366,-40! 392,20 406,58! 410,10 415,-50! 428,-10 440,30! 460,-10 480,-60! "
            "500,-30 520,-12! 550,-25 580,-70! 610,-35 640,-12! 660,-25 690,-70! 720,-35 740,-12! 760,-25 "
            "790,-60! 810,-30 825,-10! 832,10 846,-30! 842,60 836,138! 838,160 842,178! 834,190 826,200! "
            "822,206 820,214! 812,218 800,221! 790,222 770,216 750,210 735,202 722,190 713,170! 712,150 702,138 "
            "680,134 660,142 652,160! 640,152 610,147 580,145 550,147 510,152! 506,160 498,150 487,129! 478,140! "
            "472,153 462,163 452,174 446,188 442,205 439,222",
    "HSTR": ["470,120 520,60 580,10", "560,130 640,70 700,10", "700,120 760,60 800,0"],
    "EYE": (482.5, 288.0, 13.0, 21.0),
    "EYE2": (433.0, 318.0, 0.5, 0.5),
    "A": (0.9, 0.9, 0.0, 0.0),
}
PA = kk.parse_key(HA)
from . import s30_ryukflight_head2 as h2          # the second drawing of head and hair (typed on 3159: h2.P59)
if h2.ON:
    PA["H2"] = h2.P59

# ---------------------------------------------------------------------------------------------- collar, 3159
# the feather collar hangs almost straight down here: outline, then the 30 blades in the order of BL in K80
# (1 = the blade under the chin, 2..11 the long ones whose tips make the left edge and the hem, 12..22 fan down
# from the collar line, 23..28 between them, 29 / 30 under the jaw)
MANE_A = pts("640,440! 700,448 800,424 867,403 940,396 1032,365! 1100,420 1140,520 1135,640 1100,720! 1050,690 "
             "1000,700 960,760 925,810! 916,900 908,1000 905,1120! 885,1120! 873,1045! 858,1010 850,990! 830,960 "
             "812,950! 800,975 790,1010! 772,960 750,900! 738,905 723,940! 716,880 700,800 688,720 680,650! "
             "655,690 627,713! 645,640 660,580 672,540! 655,535 645,520")
BL_A = [pts(b) for b in (
    "700,470,50 660,590,34 627,713,0", "720,560,50 700,760,30 723,940,0", "760,700,40 760,860,24 790,1010,0",
    "800,720,40 815,860,24 850,990,0", "840,740,40 850,900,26 873,1045,0", "880,760,40 885,920,26 895,1090,0",
    "690,520,30 668,600,18 650,668,0", "740,600,36 728,740,22 735,870,0", "780,640,36 776,780,22 800,930,0",
    "830,660,36 832,800,22 845,935,0", "900,700,30 900,800,18 905,900,0",
    "740,450,40 700,560,28 680,680,0", "790,440,44 740,580,30 720,720,0", "840,425,46 790,580,32 765,740,0",
    "890,410,46 840,580,32 815,750,0", "940,400,46 895,570,32 870,740,0", "985,390,44 950,550,30 925,720,0",
    "1025,380,40 1005,520,28 985,660,0", "1060,400,36 1050,520,24 1040,640,0", "1090,440,30 1090,540,20 1085,640,0",
    "1110,500,26 1112,580,16 1105,660,0", "1120,560,20 1118,620,12 1105,690,0",
    "770,520,40 730,660,26 720,800,0", "820,540,40 790,690,26 785,840,0", "870,560,40 850,710,26 850,860,0",
    "920,580,36 905,700,24 900,820,0", "965,600,30 950,690,20 940,780,0", "1010,620,26 995,690,16 980,750,0",
    "690,450,26 668,500,18 652,545,0", "710,455,24 690,520,16 672,585,0")]

# ---------------------------------------------------------------------------------------------- body, 3159
# silhouette: sky notch right of the hair, the ridge, second notch, the back out to the right edge, the sky at the
# right, the far leg, the gap between the legs, the window between leg and arm, the arm
BODY_A = path("836,140! 840,40 846,-40! 984,-40! 1000,30 1008,62! 1034,-40! 1960,-40! 1960,180! 1880,196 1790,216! "
              "1826,320 1868,420 1905,520 1960,600! 1960,1120! 1615,1120! 1612,960 1606,856! 1580,852! 1574,960 "
              "1570,1120! 1210,1120! 1210,960 1207,800 1190,760 1150,746 1110,750 1090,770 1087,900 1087,1120! "
              "900,1120! 880,900 850,700 800,500 760,430 800,300 820,200")
# the lit plane of neck and shoulder behind the ear, and the lit top edge of the collar under it
NECKL = path("700,205 760,200 830,204 880,206 872,260 850,330 820,400 800,422 740,440 700,448 664,440 660,330 "
             "668,250")
COLLAR_EDGE = "690,448,3 740,440,6 800,426,7 840,412,6 867,403,4 900,398,2"
# broad soft planes on the back and the legs (the long wing feathers lying over the body), then the crisp lit
# contours: the upper arm, the front of the thigh, the left edge of the forearm
SOFT_A = ["1160,110,10 1150,250,50 1140,400,50 1130,520,10", "1400,150,10 1380,330,70 1340,520,70 1300,680,10",
          "1590,90,10 1570,330,60 1560,560,60 1570,780,10", "1740,320,10 1740,520,60 1750,740,60 1760,950,10"]
LIT_A = ["1067,627,3 1030,665,8 1000,700,9 973,740,4", "1127,613,3 1175,668,9 1215,730,10 1260,873,3",
         "916,810,3 920,880,10 928,950,10 940,1010,3", "1129,97,3 1090,200,7 1060,290,7 1032,371,3",
         "1339,16,3 1290,130,8 1250,230,8 1210,323,3"]
# the ring that hangs from the ear lobe (a thick horseshoe) and the lobe it hangs on
RING_A = "673,363,5 668,340,9 678,323,10 692,318,10 708,323,10 719,338,9 716,356,5"
LOBE_A = "684,236,7 683,252,5 684,268,3"
# the dark under the nose (upper lip in shadow) in front of the mouth
NOSTRIL_A = path("456,378 466,364 480,350 492,340 504,357 516,364 508,380 512,404 506,420 492,412 478,398 464,388")


# tones of the opening: side of the head / masseter band (3159: #21252b at 620,300, #14181e at 575,300)
# face: forehead / nose flank #464753 (470,200), lit cheek #66626d
TONES_A = {"SIDE": "#21252b", "CHK": "#151a20", "NECK": "#27282f", "FACE": "#464753", "LIT": "#66626d",
           "TEETH_U": "#747c74", "TEETH_L": "#5a625c"}


def draw_body_a(c):
    with layer(c, blur=2.2):
        fill(c, BODY_A, "#0d1113")
        with clip(c, BODY_A):
            for sp in SOFT_A:
                taper(c, sp, color="#181f22", a=0.8, blur=14)
            for sp in LIT_A:
                taper(c, sp, color="#2c373c", a=0.8, blur=2.5)
        fill(c, NECKL, "#000", shader=lin((660, 0), (880, 0), ["#2a2b33", "#26282f", "#1e2429"]), blur=3)
        taper(c, COLLAR_EDGE, color="#3b444c", a=0.8, blur=1.2)


def draw_ring_a(c):
    with layer(c, blur=1.2, bounds=(620, 200, 760, 400)):
        taper(c, LOBE_A, color="#3a3e47")
        taper(c, RING_A, color="#8e929e", a=0.95)


FIG_FIX = Track([(3158, (-9.0, 16.0)), (3159, (0.0, 0.0)), (3160, (0.0, -4.0))])


def fig_matrix(f):
    from .s30_ryukflight_a import CAM_A
    inv = skia.Matrix()
    CAM_A.matrix(3159).invert(inv)
    m = skia.Matrix.Concat(CAM_A.matrix(f), inv)
    fx = FIG_FIX(f)
    m.postTranslate(float(fx[0]), float(fx[1]))
    return m


ENTRY = Track([(3149, (290.0, 227.0, 1.15, 1.0)), (3155, (290.0, 227.0, 1.15, 1.0)),
               (3156, (340.0, 222.0, 1.12, 0.9)), (3157, (462.0, 274.0, 1.03, 0.6))])
ENTRY_END = 3158
EYE_59 = (482.5, 288.0)
NECK_59 = (700.0, 448.0)
# picked on 3155: sky #4a437b (100,150) / #5c5e92 (60,60), lit tower #a5a5ce (220,620), beam #fd92bf (255,290) /
# #d473a9 (215,370) / #b765a8 (180,430), halo #7a1737 (330,180), chin #13101a (430,460)
TOWER_E = path("0,392 90,404 356,398! 360,560 358,668! 290,704 150,722 0,712!")
TOWER_ROWS = [(96, 430, 350, 424), (96, 462, 352, 456), (96, 494, 354, 488), (98, 526, 356, 521), (98, 558, 356, 554)]
TOWER_DY = Track([(3155, 0.0), (3156, 140.0), (3157, 190.0)])     # the lit tower sinks as the camera settles
GAP_E = path("1475,810 1540,792 1620,830 1645,900 1625,990 1600,1055 1560,1010 1500,985 1462,975 1458,890")
NOTCH_59 = rect(1770, 150, 260, 520)                                 # the sky notch at the right edge: closed too
WINDOW_59 = rect(1070, 730, 160, 420)                                # the window of the 3159 drawing: closed here


def entry_state(f):
    """(eye x, eye y, head scale, k) of frame f < 3158; the last key joins the framing of 3158"""
    if f <= 3157:
        return [float(v) for v in ENTRY(f)]
    m = fig_matrix(ENTRY_END)
    e = m.mapXY(*EYE_59)
    a = [float(v) for v in ENTRY(3157)]
    b = [e.x(), e.y(), float(m.getScaleX()), 0.0]
    t = f - 3157.0
    return [a[i] + (b[i] - a[i]) * t for i in range(4)]


def _about_eye(ex, ey, sx, sy):
    m = skia.Matrix.Translate(ex, ey)
    m.preScale(sx, sy)
    m.preTranslate(-EYE_59[0], -EYE_59[1])
    return m


def draw_beam(c, ex, ey, a, core=True):
    """the red beam that trails from the eye down to the left: soft red glow, pink streak, hot core at the eye;
    core=False: only the fading trail it leaves behind (3156 / 3157)"""
    P = [(ex + 14, ey - 22), (ex - 57, ey + 106), (ex - 123, ey + 206), (ex - 175, ey + 275)]
    soft = 1.0 if core else 2.0
    with layer(c, a=a, blend="screen", blur=22 * soft, bounds=(ex - 380, ey - 240, ex + 260, ey + 470)):
        taper(c, [(x, y, w) for (x, y), w in zip(P, (90, 110, 90, 30))], color="#b01040")
        if core:
            fill(c, circle(ex + 12, ey - 10, 62), "#c8103e")
    with layer(c, a=a, blend="screen", blur=8 * soft, bounds=(ex - 320, ey - 140, ex + 140, ey + 420)):
        taper(c, [(x, y, w) for (x, y), w in zip(P, (30, 48, 40, 10))], color="#d473a9")
    if core:
        with layer(c, a=a, blur=3, bounds=(ex - 200, ey - 80, ex + 80, ey + 260)):
            taper(c, [(ex + 4, ey - 6, 16), (ex - 40, ey + 74, 22), (ex - 86, ey + 150, 6)], color="#fd92bf")
            fill(c, ellipse(ex, ey, 13, 19, -14), "#f5d4e3")


def draw_entry(c, f):
    ex, ey, s, k = entry_state(f)
    # the sky is still dark, and a lit tower stands low at the left
    fill(c, rect(-60, -60, 2040, 1200), "#2e2c6a", a=0.66 * k)
    fill(c, rect(-60, -60, 2040, 1200), "#000",          # the glow at the upper left is not there yet
         shader=rad((0, 0), 760, [col("#2a2868", 0.7 * k), col("#2a2868", 0.0)]))
    from . import s30_ryukflight_v1bg2 as bg2
    if bg2.ON:                                       # the typed towers of the second background (S30_BG2=0: the block)
        bg2.towers_entry(c, f)
    else:
        with xf(c, 0, float(TOWER_DY(f))):
            fill(c, TOWER_E, "#a5a5ce", a=0.8 * k, blur=9)
            for x0, y0, x1, y1 in TOWER_ROWS:
                stroke(c, line(x0, y0, x1, y1), "#6f66ac", 7, a=0.5 * k, cap="butt", blur=3)
    # the figure: head 1.15x on the read eye position, the body stretched toward the legs that stay put, the
    # collar swung down-left about the neck; all of it soft and dark
    mh = _about_eye(ex, ey, s, s)
    kb = min(1.0, k * 1.25)
    mb = _about_eye(ex, ey, s + (1.137 - 1.15) * kb, s + (1.04 - 1.15) * kb)
    with layer(c, blur=8.0 * min(1.0, 2.5 * k)):
        with xf(c, m=mb):
            draw_body_a(c)
            fill(c, WINDOW_59, "#0d1113", a=kb, blur=10)
            fill(c, NOTCH_59, "#0d1113", a=kb, blur=10)
        with xf(c, m=mh):
            with xf(c, rot=32.0 * k, about=NECK_59):
                kk.draw_mane(c, {"MANE": MANE_A, "BL": BL_A}, inner=0.2)
            if not h2.ON:
                fill(c, NOSTRIL_A, "#262c40", blur=1.5)
            kk.draw_head(c, PA, tones=TONES_A)
            if not h2.ON:
                draw_ring_a(c)
        fill(c, rect(-60, -60, 2040, 1200), "#0a0810", a=0.42 * k, blend="srcatop")
    fill(c, GAP_E, "#a5a5ce", a=0.5 * kb, blur=8)
    # the beam stays where the eye was while the head pulls back (3156 / 3157), fading
    bx, by = (ex, ey) if f <= 3155 else (300.0, 230.0)
    if h2.ON:                                        # ... which is the eye of the second head drawing
        bx, by = bx + (h2.N59["EYE"][0] - EYE_59[0]) * s, by + (h2.N59["EYE"][1] - EYE_59[1]) * s
    if f <= 3155:
        draw_beam(c, bx, by, 1.0)
    else:
        draw_beam(c, bx, by, 0.6 if f < 3156.5 else 0.18, core=False)
    if f > 3155:                                     # the eye of the arriving drawing lights up
        with layer(c, a=1.0 - k, blend="screen", blur=20, bounds=(ex - 160, ey - 160, ex + 160, ey + 160)):
            fill(c, circle(ex, ey, 46), "#ff1050")


def draw_fig_a(c, f, flare=0.0):
    """the figure of the opening; before 3158 the entering drawing (the flare value of the old code is unused)"""
    if f < ENTRY_END - 0.01:
        draw_entry(c, f)
        return
    from . import s30_ryukflight_v1body2 as b2          # second drawing of the body (S30_BODY2=0: the first)
    with xf(c, m=fig_matrix(f)):
        (b2.draw_body_a2 if b2.ON else draw_body_a)(c)
        kk.draw_mane(c, {"MANE": MANE_A, "BL": BL_A}, inner=0.2)
        if not h2.ON:
            fill(c, NOSTRIL_A, "#262c40", blur=1.5)
        kk.draw_head(c, PA, tones=TONES_A)
        if b2.ON:
            b2.cover_neck_a(c)          # the collar over the lower neck (the neck plane hung down as a slab)
        if not h2.ON:
            draw_ring_a(c)
