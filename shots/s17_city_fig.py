"""Shot 17 scene 2: the pale tower top and the small figure (Light, left profile, lifting a red apple to his mouth) in front of the moon. tower camera. Scene assembly (sky, moon, tower, figure) is draw_scene2()."""
import math

from dn import *
import skia

from .s17_city_moon import draw_moon, SKY2, SKY2_TOP

T_TOP = 651.0
T_SIL = path("752,651! 1186,651! 1366,857! 1424,1083! 1430,1900! 548,1900! 552,990! 587,884!")
T_FARL = path("587,884! 552,990! 548,1900! 590,1900!")
T_LEFT = path("752,651! 587,884! 590,1900! 756,1900!")
T_FRONT = path("752,651! 1186,651! 1186,1900! 756,1900!")
T_RIGHT = path("1186,651! 1366,857! 1368,1900! 1186,1900!")
T_FARR = path("1366,857! 1424,1083! 1430,1900! 1368,1900!")
T_BB = rect(500, 640, 960, 1270)
T_X0, T_Y0, T_W, T_H = 490.0, 630.0, 980.0, 1280.0      # extent of the cached tower image (art coordinates)


def _streaks(c, colr, fx, seed, gain, bias, a=1.0):
    fill(c, T_BB, shader=noise(fx, 0.0035, 3, seed, color=colr, gain=gain, bias=bias), a=a)


def draw_tower(c):
    fill(c, T_FARL, shader=lin((0, 880), (0, 1400), ["#d6d0da", "#cdc6d1", "#686474", "#2a2830"], [0, 0.4, 0.79, 1.0]))
    fill(c, T_LEFT, shader=lin((0, 650), (0, 1500), ["#e9e4ec", "#e5e0e9", "#dcd6e0", "#b4adb8", "#5a5462"],
                               [0, 0.26, 0.66, 0.8, 1.0]))
    fill(c, T_FRONT, shader=lin((0, 650), (0, 1400), ["#f8f5fb", "#e9e5ec", "#b8b1ba", "#686370", "#15131c"],
                                [0.12, 0.335, 0.51, 0.685, 0.895]))
    # the left third of the front stays lighter lower down
    fill(c, rect(756, 900, 260, 1000), shader=lin((760, 0), (1000, 0), ["#ffffff", "#ffffff00"]), a=0.32, blend="screen")
    fill(c, T_RIGHT, shader=lin((0, 650), (0, 1400), ["#6a6873", "#55535e", "#2a2930", "#121115"], [0, 0.27, 0.585, 0.86]))
    fill(c, T_FARR, shader=lin((0, 850), (0, 1400), ["#3a3940", "#1e1e22", "#0e0e11"], [0, 0.45, 1.0]))
    # weathering: soft vertical streaks, stronger towards the bottom of the front; the right face is hatched
    with clip(c, T_LEFT):
        _streaks(c, "#b3aebb", 0.07, 401, 2.6, -0.5, a=0.28)
        _streaks(c, "#ffffff", 0.12, 407, 3.0, -0.9, a=0.3)
        fill(c, rect(735, 640, 22, 1260), shader=lin((735, 0), (757, 0), ["#8d889600", "#8d8896"]), a=0.55)
    with clip(c, T_FARL):
        _streaks(c, "#8a8592", 0.12, 409, 3.0, -0.4, a=0.5)
    with clip(c, T_FRONT):
        with layer(c):
            _streaks(c, "#4a4652", 0.06, 402, 3.0, -0.3, a=0.6)
            _streaks(c, "#25232b", 0.14, 403, 4.0, -1.0, a=0.7)
            # the streaks only take hold lower down (the top of the wall is clean white) and more towards
            # the right half of the wall
            fill(c, T_BB, shader=lin((0, 860), (0, 1200), ["#00000000", "#000000ff"]), blend="dstin")
            fill(c, T_BB, shader=lin((760, 0), (1000, 0), ["#00000066", "#000000ff"]), blend="dstin")
        _streaks(c, "#d9d3de", 0.1, 405, 3.0, -0.8, a=0.4)
        _streaks(c, "#c4bec9", 0.05, 411, 2.4, -0.65, a=0.3)
        fill(c, rect(756, 640, 34, 1260), shader=lin((756, 0), (790, 0), ["#9a95a2", "#9a95a200"]), a=0.6)
        fill(c, rect(1120, 640, 66, 1260), shader=lin((1120, 0), (1186, 0), ["#8a859200", "#8a8592"]), a=0.28)
        # cracks and marks read on 2336: the long crack left of centre, short ones, a pale seam on the right
        taper(c, "921,893,0.8 919,925,2.4 922,960,2.2 918,990,3 921,1012,1.5 919,1035,0.6", color="#3e3b46")
        taper(c, "915,1040,0.6 916,1062,2.2 913,1090,0.8", color="#4a4652")
        taper(c, "935,1045,0.6 937,1070,2 936,1100,0.6", color="#4a4652")
        taper(c, "1093,950,0.6 1096,975,2.4 1094,1000,2 1097,1030,0.6", color="#5a5662")
        taper(c, "1105,1010,0.5 1104,1035,2 1106,1060,0.5", color="#6a6672")
        taper(c, "1040,1150,0.6 1042,1175,2.6 1040,1200,0.6", color="#2a2830")
        taper(c, "1178,1240,0.6 1176,1275,3 1178,1310,0.6", color="#17161b")
        taper(c, "1143,814,0.6 1144,890,1.8 1143,972,0.6", color="#fffaff", a=0.9)
        for x, y, r in ((790, 1150, 3), (798, 1172, 4), (806, 1158, 2.5), (776, 1162, 2.5), (1040, 1128, 2.5)):
            fill(c, circle(x, y, r), "#f4eef6", a=0.8, blur=0.8)
        for x, y in ((760, 835), (758, 1010), (762, 1130), (759, 1228)):
            fill(c, ellipse(x, y, 2, 4.5), "#4a4652", a=0.8)
    with clip(c, T_RIGHT):
        _streaks(c, "#0e0d11", 0.16, 404, 3.4, -0.3, a=0.55)
        _streaks(c, "#8e8a98", 0.2, 406, 4.0, -1.5, a=0.3)
        fill(c, rect(1186, 640, 30, 1260), shader=lin((1186, 0), (1216, 0), ["#17161b", "#17161b00"]), a=0.7)
    with clip(c, T_FARR):
        _streaks(c, "#000000", 0.2, 408, 3.0, -0.3, a=0.5)
    # edges: grey line between left face and front, thin dark lines on the far-left facet, the pale edge on the right
    stroke(c, "754,652 756,1900", "#8b8693", 3.5, cap="butt", blur=0.8)
    stroke(c, "588,886 590,1900", "#5d5966", 2.5, cap="butt", a=0.85)
    taper(c, "587,1002,0.6 589,1050,2.6 588,1100,1.2 589,1180,2.4 590,1260,1", color="#3a3742")
    stroke(c, "1366,860 1368,1280", "#b6b2bd", 3, cap="butt", a=0.9, blur=0.6)
    stroke(c, "1186,652 1186,1900", "#2c2a33", 2.5, cap="butt", a=0.7)
    stroke(c, path("1186,651! 1366,857! 1424,1083!", False), "#3d3b45", 2, a=0.6)
    # the narrow inverted-U rail on the left face (dark tube, light gap)
    stroke(c, path("714,1900! 714,838! 716,831 723,827 730,827 738,830 741,838! 741,1900!", closed=False), "#35333d", 5.5)
    stroke(c, path("722,1900! 722,842! 724,837 728,835 732,837 734,842! 734,1900!", closed=False), "#cdc8d3", 3.5)
    # small grey box on a pale pole beyond the tower's left edge (2336)
    fill(c, rect(521, 1146, 20, 760), "#e9e5ee")
    stroke(c, "521,1148 521,1900", "#3c3a45", 2.5, cap="butt")
    stroke(c, "541,1148 541,1900", "#55525e", 2, cap="butt")
    fill(c, rect(510, 1036, 38, 112, 2), "#8f8d98")
    fill(c, rect(515, 1042, 28, 100, 1), shader=lin((0, 1042), (0, 1142), ["#a09ea8", "#807e8a"]))
    stroke(c, rect(510, 1036, 38, 112, 2), "#55535f", 2.5, closed=True)
    stroke(c, "510,1147 548,1147", "#2c2a33", 3.5, cap="butt")


_T96 = (0.9851, 14.8, 277.8)


def _f96(spec):
    s, tx, ty = _T96
    out = []
    for tok in spec.split():
        v = tok.rstrip("!").split(",")
        out.append(f"{(float(v[0]) - tx) / s:.2f},{(float(v[1]) - ty) / s:.2f}" + ("!" if tok.endswith("!") else ""))
    return " ".join(out)


BODY = path("986,127 991,138 997,147 1003,159 1007,173 1010,197 1012.5,225 1014,255 1014.5,285 1014,315 1012.5,345 "
            "1011,375 1010,400 1008,408! 1001,412! 999,450 998,490 1000,530 1002,570 1004,610 1005,646! 957,648! "
            "955,636 948,606 938,578 926,552 920,530 918,500 918,470 919,440 921,412! 915,408! 914,380 915,350 "
            "917,320 920,296 923,276 925,250 925.5,232 926.5,215 927,197 927,177 931,162 938,148.5 950,145 965,138")
TROUSERS = path("921,410! 1003,410! 999,450 998,490 1000,530 1002,570 1004,610 1005,646! 957,648! 955,636 948,606 "
                "938,578 926,552 920,530 918,500 918,470 919,440")
LEG_LIT = path("922,414 946,416 949,470 947,520 941,548 927,552 921,530 919,500 919,470 920,440")
FRONT_PANEL = path("938,149 950,152 951,180 950,215 948,245 944,275 938,300 930,330 924,365 921,405 915,406 914,380 "
                   "915,350 917,320 920,296 923,276 925,250 925.5,232 926.5,215 927,197 927,177 931,162")
SLEEVE_NEAR = path("972,150 986,143 997,150 1004,162 1008,180 1011,215 1013,255 1013.5,300 1012,335 1006,343 988,347 "
                   "975,343 972,320 969.5,290 969,255 969.5,225 968.5,195 969,170")
HAIR = path("922.1,119.1 916.2,110.3 912.4,102.9 913.2,94.1 918.2,85.3 927.1,77.9 938.2,73.5 951.5,71.8 963.2,73.5 "
            "972.1,79.4 977.9,88.2 981.5,98.5 982.9,108.8 983.5,117 984,123 978.5,127.5 972,131 966.2,134.5 "
            "961.2,134.5 958.2,130 953.5,127.1 948.5,128.8 943.5,125.9 938.2,123.5 932.4,122.4 927.1,121.5")
FACE = path("923.5,120 922.6,125 924.1,131 925.9,136 928.8,139.7 933.8,144.7 939.7,146.5 947.1,143.5 952.9,139.7 "
            "959.4,136.8 961.2,135.3 958.2,130 953.5,127.1 948.5,128.8 943.5,125.9 938.2,123.5 932.4,122.4 927.1,121.5")
NECK = path("939,146 948,143 960,137 966,139 962,145 950,150 941,151")
HEAD_PIVOT = (950.0, 112.0)
HAIR2 = path("917,122! 910,117! 913,106 912,96 918,87 928,80 942,76 956,76 966,80 973,84! 976,92 982,102 986,116 988,130 "
             "989,136! 984,138 980,142! 973,138 966,139! 960,136 952,133! 948,128 944,133! 940,125 936,129! 931,121 927,125! 923,117")
# (fourth look: a row of even tips read as a toothed crown: the top is one smooth dome with a single tuft at the back,
# the forelock points forward at 910,117, and the fringe ends above the face, which shows from the brow at 923,118
# down to the chin at 940,144)
FACE2 = path("922,119 920,127 923,133! 926,137! 929,139 933,141 940,145 947,143 951,136 946,129 937,122 929,120")
FAR_LEG = path("921,410! 947,412! 948,470 952,520 960,560 968,600 975,640 975,648! 957,648! 950,635 943,610 936,585 928,560 "
               "921,540 919,500 920,450")
SLEEVE_A = "927,289 920.6,282.4 905.9,264.7 888.2,244.1 870.6,220.6 861.8,198.5! 876,196 892,198! 898,212 906,226.5 917.6,238 927,241!"
SLEEVE_B = _f96("928,552.4 917.6,555.3 903,552.4 891.2,537.6 889.7,508.2 893.5,472.9! 908.8,464.1 925,461.2! 927,478.8 "
                "928,502.4 928.8,525.9 928.8,543.5!")
APPLE_A, APPLE_B = (878.5, 187.0, 13.0), (913.9, 153.3, 14.5)
FEET = (980.0, 648.0)

JACKET, JACKET_DK = "#5c6068", "#45464e"            # 2366: #68717a (985,180) #585e64 (950,240) #515059 (940,340) #47484d (985,380)
PANTS, HAIRC, SKIN = "#474947", "#4a4c45", "#999687"     # #474947 (975,470), #454740 (950,100) / #515446 (945,82), #999687 (935,135)


def arm_t(f):
    """0 = the 2366 pose (held before ~2361), 1 = apple at the mouth on 2396 (apple position read every 5th
    frame 2351..2396: still until ~2361, then a steady lift)."""
    return ease(clamp((f - 2361.0) / 35.0), "io")


def draw_figure(c, f):
    t = arm_t(f)
    sp = tween(SLEEVE_A, SLEEVE_B, t)[0]
    sleeve = path(tween(SLEEVE_A, SLEEVE_B, t))
    ax, ay, ar = (lerp(APPLE_A[i], APPLE_B[i], t) for i in range(3))
    with layer(c, blur=1.1, bounds=(830, 40, 1050, 670)):
        # body: jacket, darker trousers with the lit front plane of the far leg
        fill(c, BODY, shader=lin((0, 150), (0, 400), ["#68717a", "#5c6068", "#515059", "#47484d"], [0.0, 0.36, 0.76, 1.0]))
        with clip(c, BODY):
            fill(c, FRONT_PANEL, shader=lin((0, 150), (0, 400), ["#66686c", "#5c5e64", "#4e4d54"]), a=0.7, blur=1.5)   # front panel (945,195 = #636467)
            fill(c, SLEEVE_NEAR, "#5f6069", a=0.55, blur=2.0)         # near sleeve (985,260 = #5f6069)
            # near leg dark (975,470 = #474947, 985,560 = #4b4b49, 990,630 = #62605c), the far leg a lighter plane
            # in front of it (932,470 = #78766e, 940,520 = #51514c, 955,610 = #8a867c): both pale towards the roof
            fill(c, TROUSERS, shader=lin((0, 410), (0, 648), ["#474947", "#4b4b49", "#62605c"], [0.0, 0.62, 1.0]))
            fill(c, FAR_LEG, shader=lin((0, 410), (0, 648), ["#78766e", "#5a5a54", "#6a6862", "#8a867c"], [0.0, 0.46, 0.7, 1.0]), blur=1.6)
            # lapel edge and the dark of the open front
            taper(c, "950,151,0.6 951,180,2 950,215,2.2 948,245,2 944,275,1.6 938,300,0.6", color=JACKET_DK, a=0.85)
            # near sleeve: front crease from the shoulder to the cuff, seam inside the back edge, cuff and pocket
            taper(c, "972,150,0.6 969,172,2.4 968.5,196,2.8 969.5,225,2.6 969,255,2.6 969.5,290,2.6 972,320,2.2 "
                     "976,342,0.6", color="#3e3e48", a=0.6)
            taper(c, "1000,160,0.5 1003.5,200,1.5 1005,250,1.7 1005,300,1.7 1003.5,335,0.6", color="#3d3e49", a=0.6)
            taper(c, "975,343,0.6 988,347,2.4 1002,342,2 1008,338,0.6", color="#2f2f38")
            taper(c, "986,350,0.5 990,372,1.6 996,392,1.8 1004,404,0.6", color="#3d3e49")
            taper(c, "941,300,0.5 938,335,1.6 936,370,1.6 937,404,0.5", color="#45454f")
            # hem, trouser folds
            taper(c, "915,407,0.8 940,409,2.2 975,409,2.4 1008,407,1", color="#2b2b32")
            taper(c, "947,414,0.5 948,470,1.6 952,520,1.6 960,560,1.4 968,600,1.2 975,640,0.5", color="#34353a", a=0.55)
            # rim light down the back (the moon is behind him) and a fainter one on the calves
            taper(c, "993,140,1 1000,152,3.2 1005.5,172,4 1009,200,4.4 1011,250,4.6 1011.5,300,4.4 1010,350,4.2 "
                     "1008,398,2", color="#f6f5f9")
            taper(c, "999,430,0.6 997,480,2 998.5,530,2 1002,600,1.6 1003.5,640,0.6", color="#a9a8ad", a=0.8)
        # far forearm with the apple in the hand: sleeve with a white rim along its outer edge
        fill(c, sleeve, "#85807f")
        with clip(c, sleeve):
            taper(c, f"{sp[5][0] + 1.5},{sp[5][1] + 1},1.5 {sp[4][0] + 1.5},{sp[4][1]},3.6 {sp[3][0] + 1.5},{sp[3][1]},3.8 "
                     f"{sp[2][0] + 1},{sp[2][1] - 1},3.4 {sp[1][0]},{sp[1][1] - 1.5},1", color="#eeeef2")
            taper(c, f"{sp[8][0] - 2},{sp[8][1] + 2},0.5 {sp[9][0] - 3},{sp[9][1] + 2},2 {sp[10][0] - 4},{sp[10][1] + 2},0.5",
                  color="#484955")
        # the fist round the lower half of the apple, the cuff, then the apple (dull red, soft)
        hx, hy = (sp[5][0] + sp[7][0]) / 2, (sp[5][1] + sp[7][1]) / 2
        fill(c, path(f"{ax - ar * 1.2},{ay - ar * 0.2} {ax - ar * 1.15},{ay + ar * 0.6} {ax - ar * 0.5},{ay + ar * 1.15} "
                     f"{ax + ar * 0.5},{ay + ar * 1.1} {ax + ar * 1.1},{ay + ar * 0.5} {hx + 13},{hy + 2} {hx},{hy + 6} "
                     f"{hx - 13},{hy + 2}"), "#d3c5c4", blur=0.8)
        fill(c, ellipse(hx - 1, hy + 2, 11, 3.4, 8), "#dcd9e0", a=0.8, blur=1.2)
        fill(c, circle(ax, ay, ar), "#94736f", blur=1.6)
        fill(c, circle(ax + ar * 0.1, ay + ar * 0.1, ar * 0.72), "#9c5a54", a=0.6, blur=3)
        fill(c, ellipse(ax - ar * 0.25, ay - ar * 0.5, ar * 0.5, ar * 0.3, -15), "#a47b68", a=0.6, blur=2.5)
        taper(c, f"{ax - 2},{ay - ar * 0.9},3 {ax - 2.5},{ay - ar * 1.3},2.4 {ax - 2},{ay - ar * 1.7},1", color="#d8cf9a", a=0.5 * (1 - t))
        for k in range(3):                                            # knuckles over the lower front of the apple
            fill(c, ellipse(ax - ar * (0.95 - 0.4 * k), ay + ar * (0.35 + 0.25 * k), ar * 0.36, ar * 0.24, 40),
                 "#cdbfc0", a=0.9, blur=0.8)
        # head: turns up a little and grows as the apple arrives
        with xf(c, 0, -5.0 * t, s=lerp(1.0, 1.08, t), about=HEAD_PIVOT):
            fill(c, NECK, "#817775", blur=1.0)                        # collar 955,149 = #817775
            fill(c, FACE2, SKIN)
            with clip(c, FACE2):
                fill(c, "920,126 927,127 931,136 926,141 921,135", "#d8d4c6", a=0.55, blur=1.6)   # brow and nose catch the light (927,134 = #efe9dd)
                fill(c, "944,134 962,136 962,142 950,148 940,147", "#78706b", a=0.85, blur=2.2)   # jaw in shade (948,140 = #78706b)
                taper(c, "925,140.5,0.5 929,142.5,1.3 933,142,0.5", color="#5e5a56", a=0.8)       # mouth
            fill(c, HAIR2, HAIRC, blur=0.9)
            with clip(c, HAIR2):
                fill(c, "908,96 922,84 934,82 930,100 918,116 909,112", "#696d4d", a=0.7, blur=3)     # front, green from the moon (915,105 = #696d4d)
                # the back half of the head is lit from behind (978,115 = #787a6f): a broad lighter zone, not a line
                fill(c, "966,80 974,86 980,100 985,116 988,134 978,140 970,134 968,118 966,100", "#787a6f", a=0.7, blur=3.5)
                taper(c, "926,84,0.6 940,79,3 956,79,3.4 968,83,0.6", color="#5e6152", a=0.6, blur=1.6)
                # the locks' own direction: short dark strokes from the crown towards the fringe tips
                for s_ in ("950,90,0.6 942,108,2.4 936,124,2 934,133,0.5", "962,92,0.6 956,112,2.4 949,128,2 946,137,0.5",
                           "938,90,0.6 930,106,2.2 925,120,1.8 924,130,0.5", "972,98,0.6 968,116,2.4 962,132,2 958,137,0.5",
                           "928,90,0.6 919,104,2 916,116,1.4 918,122,0.5"):
                    taper(c, s_, color="#34362f", a=0.55, blur=0.8)
        # collar standing behind the neck (over the head's lower edge)
        taper(c, "938,149,1 950,146.5,2.6 966,140.5,3 980,135,2.6 988,131,1", color="#8d8c95")
        taper(c, "986,128,1 991,138,2.4 997,147,2", color="#77767f")


def draw_scene2(c, f, m_moon, m_tower, ctx=None):
    c.drawPaint(paint(shader=lin((0, 0), (0, 1080), [SKY2_TOP, SKY2])))
    draw_moon(c, f, m_moon, ctx)
    with xf(c, m=m_tower):
        if ctx is None:
            draw_tower(c)
        else:                                   # the tower is static art: draw it once, reuse the image
            def _art(cv):
                cv.translate(-T_X0, -T_Y0)
                draw_tower(cv)
            img, _ = ctx.cache("s17_tower2", T_W, T_H, _art, res=1.0)
            draw_image(c, img, T_X0, T_Y0, T_W, T_H)
        draw_figure(c, f)
