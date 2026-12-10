"""s30 view 1 (3154..3193): Ryuk crouched close to camera, night sky, towers low in frame."""
import math

from dn import *
import skia

INK = "#0d1114"
BODY = "#13171b"
SKIN = "#363b47"
SKIN_LIT = "#454955"
CHEST = "#4b555d"

SKY_STOPS = ["#8e8ba3", "#626895", "#53539b", "#393991"]
SKY_POS = [0.04, 0.31, 0.57, 0.93]


# moon glow at the upper left: strong on 3154..3168 (#d3dac1 at 50,50 on 3166), gone by ~3180
GLOW = Track([(3154, 1.0), (3167, 1.0), (3171, 0.35), (3175, 0.0)])


def draw_sky(c, f=3180):
    fill(c, rect(-50, -50, 2020, 1180), "#000", shader=lin((0, 0), (0, 1080), SKY_STOPS, SKY_POS))
    fill(c, rect(-50, -50, 2020, 1180), "#000", shader=rad((60, -60), 900, [col("#b4b2c2", 0.55), col("#b4b2c2", 0.0)]))
    # the right half is deeper blue below the pale top band (3180: #4b498e at 1860,330; #202346 at 1880,560)
    fill(c, rect(-50, -50, 2020, 1180), "#000",
         shader=rad((2000, 560), 1000, [col("#34337c", 0.7), col("#3c3b86", 0.45), col("#3c3b86", 0.0)], [0, 0.5, 1]))
    g = GLOW(f)
    if g > 0:
        fill(c, rect(-50, -50, 2020, 1180), "#000",
             shader=rad((0, 0), 620, [col("#e4eacc", g), col("#b8c0b8", 0.55 * g), col("#8890a8", 0.0)],
                        [0, 0.3, 1]))


# ---------------------------------------------------------------------------------------------- figure (f3180)
HAIR = path("702,224! 744,212 742,196 686,188! 736,170 732,160 682,150! 728,138 722,120 690,104! 736,98 "
            "745,46! 762,82 780,38! 790,70 812,20! 840,40 860,-20 1010,-20 1020,60! 1000,100 980,140 960,150 "
            "930,140 905,175 880,200 860,180 846,150 830,126 800,140 770,168 752,200 750,230")

BODY_SIL_SPEC = ("860,150 900,100 940,40 990,0 1005,-20! 1017,12! 1017,62! 1054,69! 1036,100! 1054,106! "
                "1041,125! 1110,130 1180,134! 1186,75! 1192,144! 1211,125! 1250,85 1280,50! 1336,12! 1350,-20! "
                "1930,-20! 1930,170! 1820,186 1700,210! 1690,250 1700,290 1730,330 1780,400 "
                "1840,480 1880,560 1930,640! 1930,1100! 950,1100! 975,950 990,800 990,690 980,644! 950,660 "
                "909,701 851,751 794,744 694,723 620,700 580,680 594,600 620,520 651,473 694,409 722,372 760,345 "
                "790,322")
BODY_SIL = path(BODY_SIL_SPEC)

# mane strands hanging down-left from the neck (f3180): base ... tip, width at the root
MANE = [("690,430 640,500 600,570 566,630", 30), ("650,520 600,600 545,700 494,809", 36),
        ("640,620 600,700 560,820 519,966", 30), ("620,700 600,740 587,780", 18),
        ("650,720 620,790 587,851", 22), ("744,709 700,800 659,887", 26), ("800,740 790,810 780,880", 20),
        ("860,740 856,770 851,787", 12), ("890,720 884,745 880,766", 12), ("930,680 920,690 916,701", 10)]

TOP_SLIVER = path("1360,-20! 1370,40 1450,30 1560,15 1570,-20!")
BACK_BLADES = [("1690,206 1745,203 1790,200", 16), ("1690,246 1745,258 1790,268", 16), ("1690,298 1735,302 1770,305", 13)]

GAP_SPEC = ("1188,683 1168,714 1165,791 1172,906 1203,1006 1218,1100! 1600,1100! 1588,991 1595,945 1607,852 "
           "1595,791 1572,737 1534,698 1495,668 1465,645 1380,645 1311,652 1226,668")
GAP = path(GAP_SPEC)

FACE = path("828,128! 835,150 838,175 841,195 846,210 843,230 845,250 843,278 837,295 828,307 815,320 800,338 "
            "784,336 776,322 765,308 757,292 752,270 751,245 755,220 758,200 764,182 774,168 790,158 808,140")
CHEEK = path("850,210 880,215 897,240 895,270 880,297 850,300 848,278 851,250 849,230")
TEETH = ["800,326 806,338! 812,328 818,342! 824,331 830,345! 836,334 842,350! 848,340",
         "806,372 812,358! 818,374 824,360! 830,377 836,363! 842,381 848,368!"]
MOUTH = path("786,320 820,312 848,300 862,320 872,350 866,384 846,398 822,392 806,372 796,348")
EAR = path("921,152 929,143 940,144 947,152 943,166 937,190 930,201 925,191 923,172")
CHEST_P = path("1046,452 1064,446 1104,438 1140,442 1168,430 1176,410 1188,394 1196,402 1198,434 1208,458 1200,474 "
               "1176,486 1160,506 1144,510 1132,498 1120,510 1108,490 1092,498 1080,486 1064,482 1048,474")
CHEST_P2 = path("1212,372 1222,364 1230,380 1232,410 1222,420 1210,408 1208,385")

EYE_C = (802.0, 240.0)
EYE2_C = (757.0, 271.0)


HEAD_D = Track([(3154, (-24, 25)), (3161, (-24, 25)), (3162, (-35, 26)), (3163, (-35, 26)), (3164, (-24, 25)), (3165, (-25, 24)),
                (3166, (-25, 32)), (3168, (-13, 13)), (3170, (-13, 14)), (3172, (-10, 11)), (3173, (-9, 6)),
                (3175, (-13, 10)), (3176, (-7, 5)), (3177, (-5, 4)), (3178, (-2, 2)), (3180, (-1, 1)),
                (3182, (0, 1)), (3184, (0, -1)), (3186, (4, 1)), (3187, (12, 7)), (3188, (26, 16)),
                (3190, (25, 16)), (3191, (30, 14)), (3192, (40, 9)), (3193, (20, 15))])


SHOULDER = path("959,212 1052,212 1120,205 1190,215 1180,280 1160,330 1146,356 1090,368 1034,369 965,350 945,290")
BODY_LINES = [("1096,537 1150,550 1200,565 1221,578", 7), ("1477,506 1510,520 1540,540 1552,552", 8),
              ("1596,545 1598,600 1602,675 1620,750 1625,860", 9), ("1571,462 1578,490 1584,512", 6),
              ("1290,250 1300,290 1315,325", 7), ("1021,675 1036,710 1052,744", 6)]


def draw_body(c, f, fill_sil=True, blades=True):
    if fill_sil:
        with clip(c, TOP_SLIVER, diff_=True):
            fill(c, BODY_SIL, BODY)
    if blades:
        for sp, w in BACK_BLADES:
            taper(c, sp, w, BODY, w0=1.0, w1=0.0, peak=0.0, blur=1)
    # soft mid-tones of the back hump and the shoulder (f3180 samples #1f2527 on the back, #0c110d below)
    soft(c, BODY_SIL, ellipse(1330, 230, 300, 170, -10), "#1c2224", 60, a=0.8)
    fill(c, SHOULDER, "#1e252c", blur=6)
    for sp, w in BODY_LINES:
        taper(c, sp, w, "#2a3339", w0=0.3, w1=0.3, blur=2)
    fill(c, CHEST_P, "#58636a", blur=1.5)
    fill(c, CHEST_P2, "#4c565d", blur=1.5)


HAIR_B = path("757,187! 740,190 712,186 678,182! 706,172 727,160! 708,150 690,143! 712,134 722,122! 690,118 "
              "658,112! 690,104 717,92! 690,80 660,63! 700,62 722,60 743,43! 730,25 724,5! 740,20 754,40 765,62! "
              "760,30 757,3! 775,10 793,20 808,-30! 823,-30! 829,15! 835,-30! 893,-30! 897,20! 903,-30! 955,-30! "
              "962,27! 968,-30! 1010,-30! 1020,30 1017,62! 1040,50 1063,40! 1050,70 1040,95 1063,97! 1048,112 "
              "1040,127! 1034,160 1020,200 1000,226 975,238 962,214! 958,170 950,152 934,150 922,164 916,186! "
              "900,176 880,170 868,200! 850,205 838,200! 837,173 832,157 828,128! 813,133 803,140 793,143 773,167")
FACE_B = path("757,187 773,167 793,143 803,140 813,133 828,128! 832,157 837,173 838,200 847,220 846,250 850,280 "
              "856,310 850,335 842,360 826,376 806,370 790,352 776,332 762,310 753,283 747,263 737,257! 742,247 "
              "743,213")
CHEEK_B = path("838,200 870,196 905,190 925,200 934,236 926,280 906,318 884,344 866,360 850,335 856,310 850,280 "
               "846,250 847,220")
HOLLOW_B = path("848,290 872,300 880,340 866,362 852,350 846,320")          # dark hollow behind the grin
CHEEKBONE_B = path("822,205 846,214 850,250 838,268 820,262 814,236")       # lit cheekbone right of the eye
BEAK_B = path("790,326! 806,372 780,410 740,440 700,452! 720,420 750,380 770,350")   # long chin in shadow
CHIN_B = path("806,372 828,384 852,388 858,416 842,436 822,428 810,404")             # lit jaw under the grin
FACE_LIT = path("757,187 770,180 780,190 778,215 770,240 760,256 748,262 737,257! 742,247 743,213")
FACE_SHADE = path("800,150 812,146 818,180 816,216 806,218 802,190")
MOUTH_B = path("794,306 812,310 832,320 850,334 864,352 872,374 866,382 850,376 832,364 814,350 800,336")
JAW_B = path("790,326 800,340 820,362 842,378 860,380 870,372 856,368 842,366 826,352 810,338 796,322")
EAR_B = path("923,200 922,170 928,158 940,152 952,154 959,164 958,182 952,198 940,206")
NECK_B = path("930,200 962,210 1000,250 1030,300 990,330 950,330 920,330 906,318 926,280 934,236")
TEETH_U = [(800, 312), (822, 320), (842, 334), (858, 352), (870, 372)]      # upper gum line
TEETH_L = [(800, 332), (816, 348), (834, 362), (852, 374), (866, 380)]      # lower gum line
# the mane as a mass of strands: roots along the underside of jaw and neck, sweeping down-left (3180)
MANE_ROOTS = "780,350 760,420 760,500 790,580 840,650 900,700 960,720"


def _teeth(c, A, B, n, colr):
    """n pointed teeth standing on the polyline A, their tips reaching 60 % of the way to the polyline B"""
    def at(P, t):
        k = t * (len(P) - 1)
        i = min(int(k), len(P) - 2)
        u = k - i
        return (P[i][0] + (P[i + 1][0] - P[i][0]) * u, P[i][1] + (P[i + 1][1] - P[i][1]) * u)
    for j in range(n):
        t0, t1 = (j + 0.08) / n, (j + 0.92) / n
        p0, p1 = at(A, t0), at(A, t1)
        q = at(B, (t0 + t1) / 2)
        m = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2)
        tip = (m[0] + (q[0] - m[0]) * 0.6, m[1] + (q[1] - m[1]) * 0.6)
        fill(c, poly("%.1f,%.1f %.1f,%.1f %.1f,%.1f" % (p0[0], p0[1], p1[0], p1[1], tip[0], tip[1])), colr)


def draw_mane_strands(c):
    xy, _ = sample_spline(MANE_ROOTS, closed=False, step=6.0)
    r = rng_for("mane-b")
    n = 30
    for k in range(n):
        t = (k + 0.5) / n
        x0, y0 = xy[int(t * (len(xy) - 1))]
        ang = math.radians(152.0 - 44.0 * t + (r.rand() - 0.5) * 14.0)     # shallow at the chin, steeper lower down
        L = 190.0 + 170.0 * math.sin(math.pi * min(1.0, t * 1.25)) + 60.0 * r.rand()
        x1, y1 = x0 + math.cos(ang) * L, y0 + math.sin(ang) * L
        sag = 0.12 * L
        xm, ym = (x0 + x1) / 2 + math.sin(ang) * sag * 0.3, (y0 + y1) / 2 + sag
        taper(c, [(x0, y0), (xm, ym), (x1, y1)], 24.0 + 16.0 * r.rand(), "#12171f", w0=1.0, w1=0.0, peak=0.0)
    for k in range(9):                                                        # a few lighter strand lines
        t = (k + 0.5) / 9.0
        x0, y0 = xy[int(t * (len(xy) - 1))]
        ang = math.radians(150.0 - 42.0 * t)
        L = 150.0 + 120.0 * r.rand()
        taper(c, [(x0 - 10, y0 + 10), (x0 + math.cos(ang) * L * 0.5, y0 + math.sin(ang) * L * 0.5 + 12),
                  (x0 + math.cos(ang) * L, y0 + math.sin(ang) * L)], 5.0, "#26303a", a=0.8, w0=0.3, w1=0.0)


def draw_mane(c):
    with layer(c, blur=1.4, bounds=(380, 250, 1100, 1100)):
        for sp, w in MANE:
            taper(c, sp, w, "#141a26", w0=1.0, w1=0.05, peak=0.0)
        draw_mane_strands(c)


PROFILE_S = 0.775
PROFILE_ROT = Track([(3162, 3.0), (3163, 3.0), (3166, 0.4), (3168, -5.0)])
HEAD_TURN = Track([(3166.5, 0.0), (3168.5, 1.0)])
# top of the hair for the profile head (the opening drawing is cut by the frame there): typed on 3163, screen px
CROWN_63 = path("640,300 600,307! 630,285 650,262! 590,255 553,247! 600,232 640,215! 600,195 573,173! 620,165 "
                "660,150! 670,95 693,33! 715,70 747,87! 780,50 824,7! 842,35 860,60! 884,45 907,27! 925,50 940,70 "
                "967,47! 975,90 987,127! 1020,110 1053,100! 1030,150 1000,200 980,260 960,300 900,330 800,330 "
                "700,320")
EYE_63 = (700.0, 349.0)


def draw_head_profile(c, f, m):
    from .s30_ryukflight_a import draw_head_a, EYE_A
    hd = HEAD_D(f)
    e = m.mapXY(EYE_C[0] + float(hd[0]), EYE_C[1] + float(hd[1]))
    with xf(c, e.x() - EYE_63[0], e.y() - EYE_63[1]):
        fill(c, CROWN_63, INK, blur=1.3)
    with xf(c, e.x() - EYE_A[0], e.y() - EYE_A[1], s=PROFILE_S, rot=PROFILE_ROT(f), about=EYE_A):
        with clip(c, rect(150, 62, 900, 700)):       # above this line the crown replaces the cut-off hair
            draw_head_a(c)


def draw_head(c, f):
    hd = HEAD_D(f)
    with xf(c, hd[0], hd[1]):
        with layer(c, blur=1.3, bounds=(620, -40, 1100, 480)):
            fill(c, BEAK_B, "#1a2030")
            fill(c, NECK_B, "#262a32")
            fill(c, CHEEK_B, "#3c404a")
            fill(c, FACE_B, "#474b57")
            fill(c, CHEEKBONE_B, "#5c626e", blur=2)
            fill(c, HOLLOW_B, "#262a33", blur=1.5)
            fill(c, FACE_LIT, "#000", shader=lin((738, 0), (782, 0), ["#7a808c", "#646a76", "#525763"]))
            fill(c, FACE_SHADE, "#2a2f3a", blur=2)
            soft(c, FACE_B, path("820,196 848,214 852,300 840,350 820,330 812,260"), "#363a46", 7)
            taper(c, "781,187 778,200 772,213", 5, "#252832")                                   # brow
            taper(c, "742,250 752,262 766,268", 4, "#2a2c38", w0=0.4, w1=0.4)                   # under the nose
            fill(c, MOUTH_B, "#0b0d12")
            _teeth(c, TEETH_U, TEETH_L, 5, "#a4aa9c")
            _teeth(c, TEETH_L, TEETH_U, 5, "#8e9688")
            fill(c, JAW_B, "#4a4e58", a=0.9)
            fill(c, CHIN_B, "#5b6472")
            fill(c, EAR_B, "#2a2f38")
            taper(c, "924,197,2 923,168,4 932,156,5 948,153,5 958,163,3", color="#7c8490", a=0.9)
            fill(c, HAIR_B, INK)
            for sp, w in (("800,120 850,70 900,30", 6), ("880,150 950,100 1000,50", 6), ("760,150 790,110 815,70", 5)):
                taper(c, sp, w, "#1a1e28", a=0.9, w0=0.2, w1=0.2, blur=1.5)


# eye flare: the eyes blaze on 3163 (and in the smear 3154..3156), fading over ~4 frames
FLARE = Track([(3154, 0.8), (3156, 0.5), (3157, 0.0), (3162, 0.5), (3163, 1.0), (3164, 0.5), (3165, 0.2),
               (3166, 0.0), (3167, 0.0)])


def draw_eyes(c, f, k=1.0):
    fl = FLARE(f)
    ex, ey = EYE_C
    if fl > 0:
        with layer(c, a=fl, blend="screen", blur=30, bounds=(ex - 330, ey - 220, ex + 220, ey + 240)):
            fill(c, circle(EYE_C[0], EYE_C[1], 60), "#ff1050")
            fill(c, ellipse(EYE_C[0] - 70, EYE_C[1] + 40, 90, 22, 25), "#ff2a70", a=0.8)
    with layer(c, a=0.9 * k, blend="screen", blur=14, bounds=(ex - 150, ey - 110, ex + 110, ey + 130)):
        fill(c, circle(EYE_C[0], EYE_C[1], 26), "#ff1040")
        fill(c, circle(EYE2_C[0], EYE2_C[1], 10), "#ff1040")
    fill(c, ellipse(EYE_C[0], EYE_C[1], 20, 22, -20), "#e0103c", a=0.85, blur=3)
    fill(c, ellipse(EYE_C[0], EYE_C[1], 9, 13, 10), "#fff2f4")
    fill(c, circle(EYE2_C[0], EYE2_C[1], 4), "#ffe0e8")


CAM_B = Cam([
    (3163, 1.1015, -14.586, -185.3, 294.4), (3165, 1.1001, -13.274, -185.3, 267.8),
    (3166, 1.0210, -8.973, -110.0, 193.6), (3167, 1.0370, -6.560, -107.6, 135.1),
    (3168, 1.0053, -4.266, -63.4, 89.9), (3170, 1.0069, -4.131, -65.9, 88.2),
    (3171, 1.0053, -3.651, -57.3, 79.2), (3172, 1.0058, -3.079, -49.8, 65.9),
    (3173, 0.9941, -1.124, -20.4, 32.3), (3176, 1.0053, -1.326, -29.1, 30.6),
    (3177, 1.0038, -0.893, -20.3, 21.0), (3178, 1.0003, -0.042, -1.7, 1.9), (3180, 1.0, 0.0, 0.0, 0.0),
    (3181, 0.9959, 0.079, 0.2, 0.5), (3182, 0.9905, 0.185, 0.9, 1.7), (3183, 0.9805, 0.462, 1.2, 2.3),
    (3185, 0.9786, 0.454, -1.0, 2.2), (3186, 0.9825, 0.639, -10.8, -5.0), (3187, 0.9879, 1.397, -21.8, -23.1),
    (3188, 1.0014, 2.603, -46.2, -54.1), (3190, 1.0009, 2.431, -45.0, -53.2),
    (3191, 1.0228, 0.903, -84.3, -32.5), (3192, 1.0334, -0.483, -117.4, -6.4)], smooth=False)


CAM_A = Cam([(3154, 1.3102, 6.302, -398.1, -281.5), (3158, 1.3102, 6.302, -398.1, -281.5),
             (3159, 1.2921, 5.231, -396.3, -257.5), (3160, 1.2990, 4.914, -403.7, -255.3),
             (3161, 1.1761, 1.584, -290.5, -99.1)], smooth=False)   # translations corrected to the eye centroid

B1_ROOF = path("200,850 330,750 580,660! 840,800! 860,1100! 200,1100!")
B1_LIT = path("555,690 640,700! 640,1100! 560,1100!")


def draw_bg_towers(c, f):
    dx = -37.0 * (f - 3190) if f <= 3190 else -19.0 * (f - 3190)     # slower after 3190 (tower 588 -> 525)
    dy = -7.0 * (f - 3190)
    with xf(c, dx, dy):
        with layer(c, blur=3, bounds=(150, 560, 1560, 1140)):
            with xf(c, sx=ramp(f, 3178, 3190, 0.4, 1.0), sy=1.0, about=(600, 660)):
                fill(c, B1_ROOF, "#1d2050")   # the roof widens as it turns toward camera
            fill(c, B1_LIT, "#9c9ee6", a=0.85)
            for x in (575, 600, 622):
                fill(c, rect(x, 700, 5, 400), "#5c5ea8", a=0.6)
            fill(c, path("1000,1100 1020,1000 1460,820 1500,900 1500,1100"), "#22224a")
            for k in range(4):
                taper(c, "%d,%d %d,%d" % (1040, 1000 - 24 * k, 1460, 830 - 24 * k), 9, "#b8b8f0", w0=1, w1=1,
                      a=0.8)


# ---------------------------------------------------------------------------------------------- key drawings
def _parse(spec):
    out = []
    for tok in spec.split():
        b = tok.endswith("!")
        x, y = [float(v) for v in tok.rstrip("!").split(",")[:2]]
        out.append([x, y, b])
    return out


class KeyShape:
    """A shape typed on 3180, carried by a camera, plus per-key redraw corrections in screen pixels.
    keys: {frame: {point index: (x, y) screen target}}; other points of that key follow their neighbours
    (inverse-distance weights), points of 3180 stay put.  In-betweens interpolate the corrections."""

    def __init__(self, spec, cam, keys):
        self.P = _parse(spec)
        self.cam = cam
        self.frames = sorted(set(list(keys.keys()) + [3180]))
        D = []
        for kf in self.frames:
            tg = keys.get(kf, {})
            m = cam(kf)
            base = [m.mapXY(x, y) for x, y, _ in self.P]
            known = {i: (tx - base[i].x(), ty - base[i].y()) for i, (tx, ty) in tg.items()}
            d = []
            for i, q in enumerate(base):
                if i in known:
                    d.append(known[i])
                elif known:
                    ws = sx = sy = 0.0
                    for j, (dx, dy) in known.items():
                        r2 = (base[j].x() - q.x()) ** 2 + (base[j].y() - q.y()) ** 2 + 1.0
                        w = 1.0 / (r2 ** 1.5)
                        ws += w; sx += w * dx; sy += w * dy
                    d.append((sx / ws, sy / ws))
                else:
                    d.append((0.0, 0.0))
            D.append((kf, d))
        self.track = Track(D)

    def screen_spec(self, f):
        m = self.cam(f)
        d = self.track(f)
        out = []
        for (x, y, b), (dx, dy) in zip(self.P, d):
            q = m.mapXY(x, y)
            qx, qy = q.x() + dx, q.y() + dy
            if x >= 1920: qx = max(qx, 1990.0)      # points on the frame edge stay outside the frame
            if x <= 0: qx = min(qx, -70.0)
            if y >= 1080: qy = max(qy, 1150.0)
            if y <= -20 and dy == 0: qy = min(qy, -60.0)
            out.append("%.1f,%.1f%s" % (qx, qy, "!" if b else ""))
        return " ".join(out)


def _to_master(spec, key=3190):
    m = CAM_B.matrix(key)
    inv = skia.Matrix()
    m.invert(inv)
    out = []
    for tok in spec.split():
        bang = tok.endswith("!")
        x, y = [float(v) for v in tok.rstrip("!").split(",")[:2]]
        q = inv.mapXY(x, y)
        out.append("%.1f,%.1f%s" % (q.x(), q.y(), "!" if bang else ""))
    return " ".join(out)


FAN_W1 = path(_to_master("720,60 560,70 470,140 420,220 390,400 330,560! 360,470 420,330 480,260 560,250 640,280 "
                         "720,300"))
FAN_BLADES = [(_to_master("720,430 640,420 560,400 460,390"), 30), (_to_master("760,470 680,520 600,580 560,640"), 30),
              (_to_master("700,260 600,200 520,190 440,230"), 26)]
FAN_PIVOT = CAM_B.matrix(3190)
FAN_S = Track([(3182, 0.0), (3183, 0.55), (3185, 0.9), (3187, 1.1), (3188, 1.05), (3190, 1.0), (3193, 0.95)])
FAN_R = Track([(3182, 25.0), (3185, -12.0), (3187, -18.0), (3188, -2.0), (3190, 0.0), (3193, 6.0)])


def draw_fan(c, f):
    sc = FAN_S(f)
    if sc <= 0.01:
        return
    piv = _to_master("730,300").split(",")
    px, py = float(piv[0]), float(piv[1])
    with xf(c, s=sc, rot=FAN_R(f), about=(px, py)):
        fill(c, FAN_W1, "#10141c", blur=1.5)
        for sp, w in FAN_BLADES:
            taper(c, sp, w, "#10141c", w0=1.0, w1=0.05, peak=0.0, blur=1.5)


CAM_BODY = Cam([(3162, 1.0187, 1.446, -32.0, -45.7), (3168, 1.0187, 1.446, -32.0, -45.7),
                (3169, 1.0160, 0.922, -33.6, -30.9), (3170, 1.0258, 1.334, -42.6, -43.5),
                (3171, 1.0482, 0.739, -86.3, -35.4), (3172, 1.0656, -1.521, -125.6, 46.9),
                (3173, 1.0344, -1.614, -71.8, 48.3), (3175, 1.0328, -2.030, -76.0, 62.6),
                (3176, 1.0250, -1.214, -56.6, 37.9), (3177, 1.0161, -0.805, -37.4, 25.5),
                (3178, 0.9999, -0.030, -1.0, 2.0), (3180, 1.0, 0.0, 0.0, 0.0), (3181, 0.9901, -0.002, 6.0, 4.1),
                (3182, 0.9788, 0.028, 13.0, 8.1), (3183, 0.9332, -0.709, 50.0, 39.0), (3184, 0.9435, -0.095, 38.2, 21.0),
                (3185, 0.9286, -0.926, 50.2, 44.0), (3186, 0.9485, 0.593, 25.3, 7.0), (3187, 0.9479, 0.601, 17.4, 6.9),
                (3188, 0.9267, 0.499, 25.6, 20.0), (3193, 0.9267, 0.499, 25.6, 20.0)], smooth=False)


GAP_3190 = path("1090,1100! 1085,800 1100,650 1150,590 1250,565 1350,560 1440,580 1490,640 1500,760 1490,900 "
                "1480,1100!")
RIGHT_3190 = path("1640,-20! 1940,-20! 1940,700! 1840,560 1760,400 1700,250 1680,120")


BODY_KEYS = {
    3172: {4: (960, 40), 5: (1000, 50), 6: (1040, 48), 7: (1080, 52), 8: (1110, 50), 9: (1140, 55),
           10: (1170, 50), 11: (1200, 45), 12: (1230, 40), 13: (1250, 15), 14: (1265, 45), 15: (1300, 40),
           16: (1360, 38), 17: (1420, 36), 18: (1480, 30), 50: (735, 360), 49: (715, 400), 48: (700, 440),
           47: (690, 480), 46: (680, 530), 45: (668, 590), 44: (660, 650), 43: (650, 720), 42: (680, 760),
           41: (720, 780), 40: (780, 790), 39: (820, 800)},
    3190: {4: (1005, -25), 5: (1017, -25), 6: (1017, -25), 7: (1054, -25), 8: (1036, -25), 9: (1054, -25),
           10: (1041, -25), 11: (1110, -25), 12: (1180, -25), 13: (1186, -25), 14: (1192, -25), 15: (1211, -25),
           16: (1250, -25), 17: (1280, -25), 18: (1336, -25), 20: (1930, 40), 21: (1930, 50), 22: (1760, 45),
           23: (1600, 60), 24: (1585, 130), 25: (1600, 200), 26: (1640, 300), 27: (1690, 420), 28: (1760, 500),
           29: (1830, 560), 30: (1930, 600)},
}
GAP_KEYS = {
    3172: {0: (1185, 690), 1: (1150, 720), 2: (1140, 800), 3: (1140, 900), 4: (1150, 1000), 17: (1230, 655),
           16: (1310, 648), 15: (1380, 642), 14: (1450, 645), 13: (1495, 665)},
    3190: {0: (1130, 672), 1: (1095, 710), 2: (1070, 770), 3: (1040, 880), 4: (1015, 980), 5: (1000, 1100),
           6: (1430, 1100), 7: (1440, 1000), 8: (1455, 944), 9: (1458, 860), 10: (1455, 778), 11: (1440, 720),
           12: (1415, 690), 13: (1390, 672), 14: (1350, 665), 15: (1290, 662), 16: (1220, 665), 17: (1160, 668)},
}
BODY_KS = KeyShape(BODY_SIL_SPEC, lambda f: CAM_BODY.matrix(f), BODY_KEYS)
GAP_KS = KeyShape(GAP_SPEC, lambda f: CAM_BODY.matrix(f), GAP_KEYS)


SKY_FEATHERS = [(355, 80, 110, 24, -70), (410, 210, 70, 18, -58), (60, 640, 80, 18, -72), (430, 925, 60, 16, -76),
                (1370, 820, 110, 26, 58)]


WING_UR = path("1130,160 1150,80 1200,-40! 1700,-40! 1740,20 1700,60 1760,100! 1690,130 1640,160 1700,190! 1640,205 "
               "1600,220 1680,262! 1610,270 1570,280 1640,320! 1560,318 1500,330 1400,330 1300,330 1200,310 "
               "1150,300")
WING_UR_S = Track([(3181, 0.55), (3184, 0.92), (3187, 1.0), (3193, 1.04)])
BIG_FEATHER = Track([(3182, (300, 1000, 500, 60, -50)), (3184, (520, 820, 760, 64, -47)), (3186, (430, 820, 620, 66, -52)),
                     (3188, (455, 800, 540, 74, -44)), (3190, (466, 791, 500, 80, -41)), (3193, (420, 860, 420, 60, -40))])


def draw_wing_ur(c, f):
    if f < 3181:
        return
    with xf(c, s=WING_UR_S(f), about=(1320, 330)):
        with layer(c, blur=2.0, bounds=(1080, -60, 1800, 360)):
            fill(c, WING_UR, BODY)
            r = rng_for("wing-ur")
            for i in range(9):                       # feather tips along the top edge
                x = 1220 + i * 56 + 20 * r.rand()
                taper(c, [(x, 30), (x + 16, -10), (x + 30 + 20 * r.rand(), -50)], 26, BODY, w0=1.0, w1=0.0, peak=0.0)
            for sp, w in (("1300,60 1380,150 1420,260", 7), ("1450,40 1520,140 1540,250", 7),
                          ("1200,120 1260,200 1280,290", 6)):
                taper(c, sp, w, "#232b30", a=0.8, w0=0.2, w1=0.2)


def draw_big_feather(c, f):
    if f < 3182:
        return
    from .s30_ryukflight_up import feather
    x, y, L, w, ang = [float(v) for v in BIG_FEATHER(f)]
    feather(c, x, y, L, w, ang, 0.16, 8.0, a=ramp(f, 3190, 3193, 0.9, 0.2), seed=3)


def draw_sky_feathers(c, f):
    from .s30_ryukflight_up import feather
    for i, (x, y, L, w, ang) in enumerate(SKY_FEATHERS):
        d = f - 3180.0
        feather(c, x - 2.4 * d + 6 * math.sin(0.4 * f + i), y + 4.2 * d, L, w, ang + 1.4 * d, 0.2, 2.2, a=0.9, seed=i)


K_FROM = 3162
POSE_K = Track([(3180, 0.0), (3181.5, 0.12), (3184, 0.42), (3186.5, 0.75), (3188, 1.0)])
POSE_93 = Track([(3190, 0.0), (3191, 0.4), (3192, 0.6), (3193, 1.0)])


EYE_FIX = Track([(3162, (-3, -15)), (3163, (-3, -15)), (3164, (-10, -10)), (3165, (-5, -7)), (3166, (-5, -3)),
                 (3168.5, (0, 0))])
SMEAR_K = Track([(3162, 6.0), (3163, 0.0)])
JAW_72 = Track([(3166.5, 0.0), (3168, 1.0), (3176, 1.0), (3177, 0.6), (3178, 0.15), (3179, 0.0)])


def fig_k(f):
    """the figure of frame f as a parsed key in screen coordinates; K["H2"] = the second drawing of head and hair
    (s30_ryukflight_head2.head_at), which k.draw_head paints instead of the first head when it is there"""
    from . import s30_ryukflight_head2 as h2
    K = _fig_k1(f)
    if h2.ON:
        K = dict(K)
        K["H2"] = h2.head_at(f)
    return K


def _fig_k1(f):
    """the figure of frame f with the head parts of the first drawing"""
    from . import s30_ryukflight_k as kk
    if f <= 3180:
        K = kk.xform(kk.P80, CAM_BODY.matrix(f), kk.BODY_PARTS)
        mh = CAM_B.matrix(f)
        K = kk.xform(K, mh, kk.MANE_PARTS)
        hd = HEAD_D(f)
        K = kk.xform(K, skia.Matrix.Concat(mh, skia.Matrix.Translate(float(hd[0]), float(hd[1]))), kk.HEAD_PARTS)
        turn = float(HEAD_TURN(f))
        if turn < 1.0:
            e = mh.mapXY(EYE_C[0] + float(hd[0]), EYE_C[1] + float(hd[1]))
            ex, ey = kk.H65["EYE"][0], kk.H65["EYE"][1]
            fx = EYE_FIX(f)
            m65 = skia.Matrix.Translate(e.x() + float(fx[0]) - ex, e.y() + float(fx[1]) - ey)
            m65.preRotate(float(PROFILE_ROT(f)) - 1.3, ex, ey)
            K = kk.mix_head(kk.xform(kk.P65, m65, kk.HEAD_PARTS), K, turn, K)
        w = float(JAW_72(f))
        if w > 0.0:                      # 3169..3176: the long open jaw of that drawing
            K = kk.jaw_72(K, w)
        return K
    if f < 3188:
        return kk.mix(_fig_k1(3180), kk.P90, POSE_K(f))
    if f <= 3190:
        return kk.P90
    t = float(POSE_93(f))
    mb = skia.Matrix.Translate(-62.0 * t, 5.0 * t)
    mb.preRotate(4.0 * t, 1000.0, 450.0)
    K = kk.xform(kk.P90, mb, kk.BODY_PARTS)
    K = kk.xform(K, skia.Matrix.Translate(-38.0 * t, 13.0 * t), kk.HEAD_PARTS)
    K["MANE"] = kk.mane_93(t)
    K["BL"] = kk.blades_93(t)
    return K


def _eye(K):
    """the eye the flare sits on: the second head drawing's when the key carries it (it is ~3 px off the first's)"""
    E = K["H2"]["EYE"] if "H2" in K else K["EYE"]
    return float(E[0]), float(E[1])


def draw_v1(c, f, ctx):
    draw_sky(c, f)
    draw_sky_feathers(c, f)
    if f >= 3162:
        from . import s30_ryukflight_v1bg2 as bg2       # second drawing of the background (S30_BG2=0: the first)
        if bg2.ON:
            bg2.draw_bg_v1(c, f)
        else:
            draw_bg_towers(c, f)
    if f >= K_FROM:
        from .s30_ryukflight_k import draw_fig
        from . import s30_ryukflight_v1body2 as b2       # second drawing of the body (S30_BODY2=0: the first)
        if b2.ON:
            draw_fig = lambda cc, KK: b2.draw_fig2(cc, KK, f)
        K = fig_k(f)
        sm = float(SMEAR_K(f))
        if sm > 0.3:                                 # 3162: the figure is still soft from the change of framing
            with layer(c, blur=sm):
                draw_fig(c, K)
            ex, ey = _eye(K)
            with layer(c, a=0.55, blend="screen", blur=42, bounds=(ex - 330, ey - 400, ex + 330, ey + 260)):
                fill(c, ellipse(ex + 12, ey - 96, 120, 92), "#a01030")      # red haze over brow and hair
        else:
            draw_fig(c, K)
        fl = FLARE(f)
        if b2.ON:                                    # the flare of the second drawing: red glow + pink beam
            b2.draw_flare2(c, *_eye(K), f)
        elif fl > 0:                                 # the eye flares as the framing changes (3163)
            ex, ey = _eye(K)
            with layer(c, a=fl, blend="screen", blur=30, bounds=(ex - 360, ey - 240, ex + 240, ey + 260)):
                fill(c, circle(ex, ey, 62), "#ff1050")
                fill(c, ellipse(ex - 76, ey + 44, 96, 22, 25), "#ff2a70", a=0.8)
        draw_big_feather(c, f)
        return
    if f >= 3162:
        m = CAM_B.matrix(f)
        mb = CAM_BODY.matrix(f)
    else:
        m = mb = skia.Matrix.Concat(CAM_A.matrix(f), CAM_B.matrix(3164))
    if f >= 3162:
        # the outline is redrawn per key in screen space; interior details ride on the body camera
        sil = path(BODY_KS.screen_spec(f))
        gap = path(GAP_KS.screen_spec(f))
        sliv = skia.Path(TOP_SLIVER)
        sliv.transform(mb)
        with clip(c, gap, diff_=True):
            with clip(c, sliv, diff_=True):
                with clip(c, sil):
                    fill(c, rect(-400, -400, 2800, 1900), BODY)
                    with xf(c, m=mb):
                        draw_body(c, f, fill_sil=False, blades=False)
            with xf(c, m=mb):
                for sp, w in BACK_BLADES:
                    taper(c, sp, w, BODY, w0=1.0, w1=0.0, peak=0.0, blur=1)
    else:
        with xf(c, m=mb):
            draw_body(c, f)   # closer framing in A: the legs fill the gap
    k = 0.0
    if k > 0:
        for win in (GAP_3190, RIGHT_3190):
            with clip(c, win):
                with layer(c, a=k):
                    draw_sky(c, f)
                    draw_bg_towers(c, f)
    draw_wing_ur(c, f)
    turn = HEAD_TURN(f) if f >= 3162 else 1.0
    with xf(c, m=m):
        draw_fan(c, f)
        draw_mane(c)
        if turn >= 1.0:
            draw_head(c, f)
            hd = HEAD_D(f)
            with xf(c, hd[0], hd[1]):
                draw_eyes(c, f)
        elif turn > 0.0:
            with layer(c, a=turn, bounds=(520, -100, 1200, 560)):
                draw_head(c, f)
                hd = HEAD_D(f)
                with xf(c, hd[0], hd[1]):
                    draw_eyes(c, f)
    if turn <= 0.0:
        draw_head_profile(c, f, m)
    elif turn < 1.0:
        with layer(c, a=1.0 - turn, bounds=(380, -40, 1160, 700)):
            draw_head_profile(c, f, m)
    if turn < 1.0:
        fl = FLARE(f)
        if fl > 0:                                   # the eye flares as the framing changes (3163)
            hd = HEAD_D(f)
            e = m.mapXY(EYE_C[0] + float(hd[0]), EYE_C[1] + float(hd[1]))
            with layer(c, a=fl * (1.0 - turn), blend="screen", blur=30,
                       bounds=(e.x() - 360, e.y() - 240, e.x() + 240, e.y() + 260)):
                fill(c, circle(e.x(), e.y(), 62), "#ff1050")
                fill(c, ellipse(e.x() - 76, e.y() + 44, 96, 22, 25), "#ff2a70", a=0.8)
    draw_big_feather(c, f)
