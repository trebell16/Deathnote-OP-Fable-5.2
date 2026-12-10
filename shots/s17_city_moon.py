"""Shot 17 scene 2 (dissolve from ~2306, full from 2336, to 2396): a giant yellow-green moon over a violet sky. This module: the moon disc, its surface (seas, crater rings, speckle fields, the ray streaks) and the limb band. Tower and figure: s17_city_fig.py."""
import math

from dn import *
import skia

SKY2_TOP = "#918eb3"
SKY2 = "#8683ae"

DISC_R = 1329.0
DISC_KEYS = [(-206.11, 1019.5, -289.0), (0.0, 1013.0, -102.0), (201.2, 976.0, 43.0)]   # (moon-camera ty, cx, cy)


def disc_at(f, m_moon):
    ty = m_moon.getTranslateY()
    k = DISC_KEYS
    i = 0 if ty < k[1][0] else 1
    (t0, x0, y0), (t1, x1, y1) = k[i], k[i + 1]
    u = (ty - t0) / (t1 - t0)
    return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u


DEEP, DARK, DARK2, MID, MIDL, LITE, PALE = "#525912", "#687024", "#757d30", "#8a923f", "#a6ad5c", "#bcc374", "#d2d88a"

A0, A1 = (-80.0, -340.0), (2000.0, 1350.0)      # extent of the surface art (2366 screen coordinates)
BB = rect(A0[0], A0[1], A1[0] - A0[0], A1[1] - A0[1])


def _m96(spec):
    """2396 screen point string -> surface art coordinates (moon camera 2396: s 1.0115, t (-12.6, 201.2))."""
    out = []
    for tok in spec.split():
        v = tok.rstrip("!").split(",")
        out.append(f"{(float(v[0]) + 12.6) / 1.0115:.1f},{(float(v[1]) - 201.2) / 1.0115:.1f}" + ("!" if tok.endswith("!") else ""))
    return " ".join(out)


A_ALL = path("305,250 310,215 330,195 355,185 385,175 420,170 450,180 480,185 500,200 512,235 545,252 565,268 "
             "585,290 592,318 586,345 610,355 640,360 665,372 690,385 705,405 715,425 720,445 700,455 690,470 "
             "700,500 715,520 735,545 748,575 752,610 750,640 745,665 730,700 705,730 670,745 635,748 605,740 "
             "575,725 545,712 515,700 490,690 465,686 430,690 390,680 350,672 310,665 280,650 265,620 255,580 "
             "270,550 285,520 295,500 315,486 340,490 370,508 395,522 400,500 395,470 385,440 370,410 350,380 "
             "330,350 315,320 305,285")
A_DARK = path("420,300 470,285 530,300 575,330 590,360 640,365 690,388 712,420 718,445 700,462 695,485 708,512 "
              "730,540 748,580 752,620 745,660 720,700 690,733 640,742 590,728 545,710 505,690 480,660 470,620 "
              "455,580 440,540 425,500 400,470 385,435 378,395 388,350 400,320")
A_DEEP = [path(s_) for s_ in (
    "405,345 440,325 480,335 510,365 525,410 515,450 485,470 450,470 425,450 408,400",
    "520,410 570,392 630,395 680,418 700,455 692,500 665,535 620,552 575,545 540,510 522,460",
    "560,560 620,555 680,575 725,620 735,665 705,700 650,715 600,705 565,670 550,615")]
A_UPPER_MID = path("400,240 450,225 520,235 570,265 590,310 580,345 540,350 490,340 440,335 405,300")
A_LOBE_CORE = path("278,530 320,510 365,520 400,550 415,595 405,640 365,658 320,650 290,625 272,580")
A_LOBE_L = path("295,500 315,486 340,490 370,508 395,522 420,545 440,590 455,640 465,686 430,690 390,680 350,672 "
                "310,665 280,650 265,620 255,580 270,550 285,520")                       # lighter left lobe
A_LOBE_MID = path("290,540 320,520 355,530 385,555 400,590 395,625 365,640 330,632 300,610 285,575")
A_TOP_L = path("305,250 310,215 330,195 355,185 385,175 420,170 450,180 480,185 500,200 512,235 480,240 440,250 "
               "410,285 395,330 370,345 340,335 318,310 305,285")                          # speckled upper part
# ---- the smaller seas on the left ---------------------------------------------------------------------
C_ALL = path("-60,105 0,105 40,100 80,105 110,115 140,130 170,140 200,135 230,145 245,170 240,200 225,225 200,235 "
             "175,225 150,235 130,260 100,285 70,305 40,315 0,320 -60,320")
C_IN = path("-60,130 20,125 70,135 105,160 110,200 90,240 55,270 10,285 -60,285")
B_ALL = path("80,520 100,508 130,505 160,515 185,540 200,570 205,600 190,620 165,612 150,590 125,575 100,560 85,540")
B2_ALL = path("165,620 190,600 220,600 240,625 250,660 245,700 225,720 195,715 175,690 162,655")
B2_IN = path("182,640 205,628 228,645 232,680 215,700 192,695 180,668")
# ---- sea D (small, right of the head) and sea E (big, upper right; its top from 2396) -------------------
D_ALL = path("1110,150 1120,120 1145,105 1180,98 1210,100 1240,115 1270,125 1305,120 1290,140 1260,155 1240,175 "
             "1210,190 1175,195 1145,190 1120,180")
D_IN = path("1125,150 1140,125 1170,115 1200,120 1215,145 1205,170 1175,180 1145,175")
E_ALL = path("1310,125 1316,97 1336,76 1362,62 1392,50 1422,36 1445,16 1466,-2 1482,-40 1492,-80 1490,-115 1470,-145 "
             "1440,-170 1400,-198 1400,-300 1640,-300 1645,-199 1673,-159 1713,-130 1752,-90 1782,-51 1822,-11 "
             "1861,26 1905,46 1990,60 1990,365 1930,372 1900,385 1880,370 1850,345 1830,320 1810,290 1790,265 "
             "1760,240 1745,210 1730,185 1705,150 1675,145 1645,150 1615,162 1585,185 1558,215 1530,240 1500,245 "
             "1460,235 1430,215 1410,205 1380,195 1360,170 1350,140")
E_DARK = path("1335,110 1355,85 1390,68 1430,55 1470,40 1500,10 1520,-30 1560,-60 1620,-70 1680,-50 1730,-15 1758,30 "
              "1752,85 1735,120 1705,135 1670,135 1635,140 1600,155 1570,185 1540,215 1495,232 1460,222 1425,205 "
              "1390,190 1365,165 1345,138")
E_DEEP = [path(s_) for s_ in ("1420,95 1460,75 1510,62 1560,85 1575,130 1550,170 1500,190 1455,182 1425,155 1410,125",
                              "1590,20 1640,5 1700,20 1725,60 1710,105 1665,125 1615,115 1585,75")]
E_RIGHT_CORE = path("1745,70 1790,45 1861,40 1905,60 1990,75 1990,250 1900,262 1850,250 1800,235 1760,215 1742,150")
E_RIGHT = path("1745,60 1790,30 1861,26 1905,46 1990,60 1990,365 1930,372 1900,385 1880,370 1850,345 1830,320 "
               "1810,290 1790,265 1760,240 1745,210 1740,140")
E_UP = path("1466,-2 1482,-40 1492,-80 1490,-115 1470,-145 1440,-170 1400,-198 1400,-300 1640,-300 1645,-199 "
            "1673,-159 1713,-130 1752,-90 1740,-40 1700,-55 1640,-72 1580,-65 1530,-40 1500,-5")
T_PALE = path(_m96("597,-80 596,60 560,110 520,150 506,182 504,218 511,264 525,300 543,327 570,338 602,327 634,309 "
                   "665,295 693,284 729,271 765,265 788,273 806,302 834,314 865,314 893,302 929,293 956,289 984,284 "
                   "1002,268 1004,250 993,227 965,214 929,218 893,207 870,180 880,140 920,132 965,130 1000,120 "
                   "1010,95 1050,88 1100,85 1150,82 1185,70 1195,30 1195,-80"))
# the mottled, lighter zone the rays cross (above the dark band) and a darker patch in it
T_ZONE = path(_m96("597,-80 596,60 560,110 520,150 506,182 547,164 593,150 647,150 693,155 738,164 784,177 820,170 "
                   "838,120 838,40 835,-80"))
T_MIDP = path(_m96("602,64 660,58 720,80 725,125 690,148 640,148 605,120"))
T_BAND = path(_m96("506,182 547,164 593,150 647,150 693,155 738,164 784,177 820,186 856,195 893,207 929,218 965,214 "
                   "993,227 1004,250 1002,268 984,284 956,289 929,293 893,302 865,314 834,314 806,302 788,273 765,265 "
                   "729,271 693,284 665,295 634,309 602,327 570,338 543,327 525,300 511,264 504,218"))
T_UR = path(_m96("835,-80 838,40 850,90 870,125 920,132 965,130 1000,120 1010,95 1050,88 1100,85 1150,82 1185,70 "
                 "1195,30 1195,-80"))
T_DEEP = [path(_m96(s_)) for s_ in ("560,215 620,205 690,225 730,262 700,300 640,318 590,310 555,270",
                                    "800,205 860,212 930,232 985,240 990,270 940,282 880,295 830,300 800,270",
                                    "880,-40 960,-50 1040,-20 1060,40 1000,80 930,95 880,60")]
# ---- faint pale-olive patches on the white ground (2366) ----------------------------------------------
PATCHES = [("1300,305 1330,298 1352,315 1348,340 1320,348 1300,332", PALE, 0.8),
           ("1200,352 1228,348 1242,365 1232,386 1208,384", LITE, 0.8),
           ("1485,402 1530,395 1562,420 1570,455 1550,480 1510,480 1485,450", PALE, 0.9),
           ("1600,585 1650,578 1685,600 1680,632 1640,642 1605,622", PALE, 0.75),
           ("1360,250 1410,245 1470,262 1490,285 1440,292 1385,280", PALE, 0.7),
           ("1690,290 1730,285 1745,300 1720,312 1692,306", PALE, 0.7),
           ("215,565 255,558 290,575 285,598 245,602 215,588", PALE, 0.8),
           ("205,385 240,378 270,395 300,430 295,470 265,480 235,455 212,420", PALE, 0.6),
           ("1500,860 1540,850 1560,875 1545,905 1505,905 1485,880", PALE, 0.6),
           ("1610,855 1650,850 1668,872 1645,892 1612,884", PALE, 0.6),
           ("1010,300 1060,285 1120,300 1150,350 1140,420 1100,450 1050,440 1015,400 1000,345", PALE, 0.55),
           ("780,205 820,195 858,215 862,250 835,270 795,262 775,235", PALE, 0.5)]

RINGS = [(325, 148, 13, "r"), (160, 240, 12, "r"), (470, 318, 14, "c"), (423, 415, 13, "d"), (638, 475, 17, "d"),
         (432, 590, 15, "c"), (588, 605, 9, "d"), (655, 565, 9, "c"), (140, 470, 22, "r"), (815, 445, 38, "r"),
         (625, 765, 25, "r"), (875, 135, 18, "d"), (800, 300, 25, "r"), (790, 355, 12, "r"), (745, 140, 6, "r"),
         (375, 720, 6, "r"), (420, 755, 7, "r"), (545, 365, 12, "c"), (860, 300, 14, "r"), (835, 345, 10, "r"),
         (1558, 52, 26, "c"), (1490, 105, 17, "d"), (1425, 157, 20, "r"), (1538, 170, 14, "d"), (1472, 210, 13, "d"),
         (1430, 100, 14, "r"), (1345, 78, 13, "c"), (1702, 25, 15, "d"), (1615, 120, 6, "c"), (1855, 290, 14, "d"),
         (1163, 152, 8, "d"), (1235, 170, 17, "d"), (1168, 222, 12, "d"), (1395, 450, 36, "r"), (1455, 410, 35, "r"),
         (1450, 420, 15, "r"), (1513, 467, 11, "d"), (1390, 538, 25, "r"), (1475, 550, 27, "r"), (1460, 495, 12, "r"),
         (1435, 520, 9, "r"), (1500, 505, 8, "r"), (1120, 443, 17, "r"), (1185, 458, 22, "r"), (1080, 405, 14, "r"),
         (1090, 570, 20, "r"), (1060, 190, 15, "r"), (1495, 885, 28, "r"), (1150, 520, 12, "r"), (1055, 480, 12, "r"),
         (1010, 495, 14, "r"),
         # upper band (2396 screen -> art): the ray crater, two on the top sea, sea E's upper craters
         (474.6, -65.4, 34.5, "r"), (629, -165, 18, "d"), (822, 24, 20, "d"), (1688, -41, 16, "d"),
         (1693, 20, 16, "d")]
# short open arcs (x, y, r, start deg, sweep deg) scattered on the white ground (2366)
ARCS = [(800, 555, 22, 110, 120), (850, 530, 18, 250, 110), (900, 610, 20, -40, 100), (1380, 590, 16, 20, 130),
        (1370, 705, 18, 200, 100), (1250, 670, 14, 150, 140), (1590, 685, 16, 30, 110), (1290, 690, 10, 180, 150),
        (1330, 760, 12, 200, 120), (600, 880, 14, 90, 150), (700, 600, 12, 0, 140), (960, 620, 18, 300, 100),
        (1230, 610, 12, 60, 150), (1690, 420, 10, 100, 150), (1760, 470, 9, 220, 140), (1280, 520, 10, 0, 130)]
# speckle fields (cx, cy, rx, ry, count, dark share): olive dabs and tiny rings; the two fields that flank the
# figure, the diagonal band of specks at the lower right, the loose marks below sea A and near the limb
FIELDS = [(812, 238, 50, 30, 40, 0.8), (832, 305, 80, 105, 45, 0.3), (1082, 372, 62, 60, 60, 0.85),
          (1115, 445, 125, 165, 90, 0.25), (1048, 250, 34, 45, 16, 0.6), (1700, 572, 90, 26, 36, 0.9),
          (1650, 612, 50, 28, 14, 0.4), (430, 820, 100, 70, 40, 0.7), (1560, 930, 90, 35, 20, 0.6),
          (255, 430, 60, 55, 16, 0.2), (640, 920, 60, 60, 14, 0.5), (1230, 720, 60, 60, 12, 0.4),
          (1200, 365, 40, 30, 8, 0.3), (140, 480, 45, 40, 8, 0.2), (262, 215, 60, 100, 50, 0.5)]

RAY_O = (474.6, -65.4)
# the long / clear ones, read one by one: (angle deg, clockwise from +x, screen sense), r0, r1, width
RAYS = [(11.4, 128, 445, 3.4), (19.2, 118, 470, 3.4), (15.0, 100, 300, 2.2), (24.0, 85, 330, 2.6), (28.5, 70, 290, 2.4),
        (33.0, 75, 300, 2.8), (37.5, 62, 255, 2.4), (42.0, 70, 270, 2.6), (47.0, 60, 240, 2.6), (52.0, 66, 215, 2.2),
        (57.0, 60, 200, 2.2), (62.0, 62, 180, 1.8), (6.0, 120, 290, 1.8), (1.0, 130, 330, 2.0), (-5.0, 125, 300, 2.0),
        (-10.0, 135, 320, 2.2), (-16.0, 130, 290, 1.8), (-22.0, 140, 310, 2.2), (-29.0, 135, 270, 1.8),
        (-37.0, 140, 260, 1.8), (-46.0, 130, 230, 1.6), (70.0, 70, 190, 1.8), (79.0, 75, 230, 1.8), (88.0, 80, 250, 2.0),
        (97.0, 85, 200, 1.6), (108.0, 80, 170, 1.4)]
# single pale streaks elsewhere (sea C, sea A's upper part): x0, y0, x1, y1, width (2366)
STREAKS = [(196, 212, 243, 158, 3.0), (84, 102, 112, 172, 2.5), (148, 118, 162, 182, 3.0), (60, 130, 20, 235, 2.0),
           (431, 172, 436, 242, 3.0), (494, 200, 499, 262, 2.5), (452, 255, 470, 300, 2.0), (395, 205, 372, 262, 2.0),
           (118, 250, 60, 300, 2.0), (30, 110, 70, 160, 2.0)]


def _blob(c, sh, colr, blur, a=1.0):
    fill(c, sh, colr, a=a, blur=blur)


def _nz(c, colr, f, seed, gain, bias, a=1.0, octaves=3, fy=None):
    """soft noise blotches of one colour over what is already in the layer (srcatop keeps the seas' edges)."""
    fill(c, BB, shader=noise(f, f if fy is None else fy, octaves, seed, color=colr, gain=gain, bias=bias), a=a,
         blend="srcatop")


def _alpha_cf(g, o):
    """colour filter that steepens a layer's alpha: a' = g * a + o (colour untouched)."""
    return skia.ColorFilters.Matrix([1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, g, o])


def _seas(c):
    for sh in (A_ALL, C_ALL, B_ALL, B2_ALL, D_ALL, E_ALL, T_PALE):
        fill(c, sh, "#e2e6a2", a=0.8, blur=36)
    for sh in (A_ALL, D_ALL, E_ALL, T_PALE):
        fill(c, sh, "#cdd487", a=0.5, blur=20)
    with layer(c, cf=_alpha_cf(2.3, -0.55)):
        _blob(c, T_ZONE, "#c0c67a", 14)
        _blob(c, T_MIDP, "#a2aa5a", 14, 0.9)
        _blob(c, C_ALL, "#c3ca7c", 14)
        _blob(c, C_IN, "#b4bb6a", 16, 0.85)
        _blob(c, B_ALL, "#bfc577", 11)
        _blob(c, B2_ALL, "#b0b768", 11)
        _blob(c, B2_IN, "#959c4b", 9, 0.9)
        _blob(c, D_ALL, "#b2b96c", 11)
        _blob(c, D_IN, "#9aa156", 12, 0.9)
        _blob(c, A_ALL, MIDL, 16)
        _blob(c, A_LOBE_L, "#b1b86c", 12, 0.9)
        _blob(c, A_LOBE_MID, "#989a4d", 14, 0.95)
        _blob(c, A_TOP_L, "#b9c070", 14, 0.8)
        _blob(c, E_ALL, "#aab160", 16)
        _blob(c, E_RIGHT, "#b0b768", 18, 0.9)
        _blob(c, E_UP, "#a4aa59", 18, 0.9)
        _nz(c, "#5a6118", 0.03, 31.0, 3.4, -0.5, a=0.35)
        _nz(c, "#d3d88e", 0.04, 37.0, 4.0, -1.0, a=0.6)
        # fray: coarse lobes x fine nibbling (each 0.55..1)
        fill(c, BB, shader=noise(0.014, 0.014, 3, 47.0, color="#000000", gain=1.5, bias=0.3), blend="dstin")
        fill(c, BB, shader=noise(0.055, 0.055, 3, 53.0, color="#000000", gain=1.5, bias=0.32), blend="dstin")
    # ragged bits along the outlines (inside and outside): a wide soft stroke broken into specks
    with layer(c, cf=_alpha_cf(3.4, -1.25)):
        for sh, col_ in ((A_ALL, "#a2a958"), (E_ALL, "#a2a958"), (C_ALL, "#b8bf70"), (D_ALL, "#aab162"),
                         (T_PALE, "#b2b968"), (B_ALL, "#b6bd6e"), (B2_ALL, "#aab162")):
            stroke(c, sh, col_, 46, a=0.9, closed=True, blur=12)
        fill(c, BB, shader=noise(0.02, 0.02, 3, 71.0, color="#000000", gain=2.6, bias=0.1), blend="dstin")
        fill(c, BB, shader=noise(0.085, 0.085, 3, 73.0, color="#000000", gain=3.0, bias=0.05), blend="dstin")
    with layer(c, cf=_alpha_cf(1.9, -0.38)):
        _blob(c, C_IN, "#b4bb6a", 18, 0.9)
        _blob(c, B_ALL, "#bcc274", 16, 0.8)
        _blob(c, B2_IN, "#9aa150", 12, 0.9)
        _blob(c, D_IN, "#9ba159", 14, 0.9)
        _blob(c, E_RIGHT_CORE, "#9aa356", 24, 0.9)
        _blob(c, A_LOBE_CORE, "#989a4d", 16, 0.85)
        _blob(c, A_DARK, "#757c2e", 20)
        _blob(c, A_UPPER_MID, "#757c30", 18, 0.85)
        _blob(c, A_DEEP[2], "#666e22", 20, 0.8)
        _blob(c, A_DEEP[1], "#4f5519", 18, 0.95)
        _blob(c, A_DEEP[0], "#3f4311", 16, 0.95)
        _blob(c, E_DARK, "#788030", 20)
        _blob(c, E_DEEP[0], "#5b6218", 20, 0.95)
        _blob(c, E_DEEP[1], "#6d7723", 20, 0.9)
        _blob(c, T_UR, "#717929", 15)
        _blob(c, T_BAND, "#6f7729", 13)
        for sh in T_DEEP:
            _blob(c, sh, "#616727", 16, 0.9)
        _nz(c, "#454b0a", 0.028, 61.0, 3.4, -0.45, a=0.3)
        _nz(c, "#959d48", 0.04, 67.0, 4.0, -1.0, a=0.6)
        _nz(c, "#4f5512", 0.08, 41.0, 4.0, -0.9, a=0.3, octaves=2)
        _nz(c, "#3d4307", 0.13, 77.0, 5.0, -1.5, a=0.3, octaves=2)
        _nz(c, "#aeb566", 0.12, 79.0, 5.0, -1.6, a=0.55, octaves=2)
        _nz(c, "#e6e9aa", 0.1, 43.0, 8.0, -3.0, a=0.85, octaves=2)
        fill(c, BB, shader=noise(0.016, 0.016, 3, 83.0, color="#000000", gain=1.2, bias=0.35), blend="dstin")
        fill(c, BB, shader=noise(0.06, 0.06, 3, 89.0, color="#000000", gain=1.2, bias=0.38), blend="dstin")


def _ring(c, x, y, r, kind):
    """crater ring, lit from the lower right.  'r': on the pale ground, a thin olive ring, heavier on the
    lower left, a pale glint inside; 'd' / 'c': in a sea, a thin pale rim (brightest lower right), 'd' with a
    dark floor."""
    box = skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r)
    arc1, arc2 = skia.Path(), skia.Path()
    if kind == "r":
        w = max(1.5, r * 0.075)
        rg = rng_for("s17ring", int(x), int(y))
        stroke(c, circle(x, y, r), "#7c843a", w, a=0.75, closed=True, blur=0.7)
        arc1.addArc(box, rg.uniform(40, 200), rg.uniform(90, 170))
        stroke(c, arc1, "#667030", w * 2.0, a=0.7, blur=0.8)
        arc2.addArc(skia.Rect.MakeLTRB(x - r + 2 * w, y - r + 2 * w, x + r - 2 * w, y + r - 2 * w), rg.uniform(-60, 30), 110)
        stroke(c, arc2, "#d6da98", w * 1.6, a=0.5, blur=1.0)
    else:
        w = max(1.5, r * 0.1)
        if kind == "d":
            fill(c, circle(x, y, r * 0.86), "#525914", a=0.8, blur=max(1.0, r * 0.16))
        stroke(c, circle(x, y, r), "#dfe2a2", w, a=0.75, closed=True, blur=0.7)
        arc1.addArc(box, -30, 200)
        stroke(c, arc1, "#f6f7cc", w * 1.6, a=0.9, blur=0.7)


def _arc(c, x, y, r, a0, sw, colr="#7a8238", w=2.2, a=0.7):
    p = skia.Path()
    p.addArc(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), a0, sw)
    stroke(c, p, colr, w, a=a, blur=0.7)


def _cloud(c, sh, colr, blur, seed, a=1.0, f1=0.02, f2=0.075, gain=3.0, off=-0.9):
    """a broken, clumpy tint: a soft blob whose alpha is multiplied by two noises and steepened (the mottled
    olive patches and speckle fields on the pale ground)."""
    b = sh.getBounds()
    m = blur * 3 + 4
    with layer(c, cf=_alpha_cf(gain, off), bounds=(b.left() - m, b.top() - m, b.right() + m, b.bottom() + m)):
        fill(c, sh, colr, a=a, blur=blur)
        fill(c, BB, shader=noise(f1, f1, 3, seed, color="#000000", gain=2.0, bias=0.2), blend="dstin")
        fill(c, BB, shader=noise(f2, f2, 3, seed + 3.0, color="#000000", gain=2.4, bias=0.1), blend="dstin")


def _field(c, k, cx, cy, rx, ry, n, dark):
    """a speckle field: clumpy olive mottle (two tones) plus a few dabs, commas and tiny rings (seeded)."""
    sh = ellipse(cx, cy, rx, ry)
    _cloud(c, sh, "#b7be70", min(rx, ry) * 0.45, 100.0 + k, a=0.95, f2=0.06)
    _cloud(c, ellipse(cx, cy, rx * 0.7, ry * 0.7), mix("#8a9340", "#5c6420", dark), min(rx, ry) * 0.3, 140.0 + k,
           a=0.7 + 0.3 * dark, f1=0.03, f2=0.1, gain=3.6, off=-1.0)
    for i in range(n):
        rg = rng_for("s17spk", k, i)
        ang = rg.uniform(0, 2 * math.pi)
        rr = abs(rg.normal()) * 0.6
        x, y = cx + math.cos(ang) * rr * rx, cy + math.sin(ang) * rr * ry
        sz = rg.uniform(1.4, 4.2)
        colr = mix("#4e5614", "#8b9440", rg.random()) if rg.random() < dark else mix("#a8b060", "#c9cf86", rg.random())
        t = rg.random()
        if t < 0.5:
            fill(c, ellipse(x, y, sz, sz * rg.uniform(0.4, 0.8), rg.uniform(0, 180)), colr, a=0.8, blur=0.7)
        elif t < 0.85:
            _arc(c, x, y, sz * 1.8, rg.uniform(0, 360), rg.uniform(90, 200), colr, w=rg.uniform(1.2, 2.2), a=0.8)
        else:
            stroke(c, circle(x, y, sz * 1.8), colr, 1.3, a=0.65, closed=True, blur=0.5)


def _rays(c):
    ox, oy = RAY_O
    lines = [(a, r0 * 0.8, r1, w * 1.35, 1.0) for a, r0, r1, w in RAYS]
    for i in range(110):                     # the fine ones between them (seeded): dense fan 10..65 deg
        rg = rng_for("s17ray", i)
        if i < 76:
            a = rg.uniform(8, 66)
            r0 = rg.uniform(58, 110)
            r1 = r0 + rg.uniform(60, 190)
        else:
            a = rg.uniform(-50, 8) if i % 3 else rg.uniform(66, 118)
            r0 = rg.uniform(115, 170) if a < 8 else rg.uniform(70, 110)
            r1 = r0 + rg.uniform(50, 160)
        if 4 < a < 30:
            r1 += rg.uniform(40, 170)
        lines.append((a, r0, r1, rg.uniform(1.6, 3.6), rg.uniform(0.6, 1.0)))
    for k, (a, r0, r1, w, al) in enumerate(lines):
        rg = rng_for("s17ray2", k)
        if a > 62:                       # the few rays that run down across the pale ground are faint
            al *= 0.45
        t = math.radians(a)
        # rays leave the crater rim a little off-centre, like spokes that miss the hub
        off = rg.uniform(-14, 14)
        bx, by = ox - math.sin(t) * off, oy + math.cos(t) * off
        t2 = t + math.radians(rg.uniform(-1.5, 1.5))
        x0, y0 = bx + math.cos(t2) * r0, by + math.sin(t2) * r0
        x1, y1 = bx + math.cos(t2) * r1, by + math.sin(t2) * r1
        xm, ym = (x0 + x1) / 2 + rg.uniform(-2, 2), (y0 + y1) / 2 + rg.uniform(-2, 2)
        nx, ny = -math.sin(t2) * (w * 0.5 + 0.6), math.cos(t2) * (w * 0.5 + 0.6)
        taper(c, f"{x0 + nx},{y0 + ny} {xm + nx},{ym + ny} {x1 + nx},{y1 + ny}", w * 0.8, "#6a7128", a=0.3 * al,
              w0=0.3, w1=0.15, peak=0.35, blur=0.8)
        taper(c, f"{x0},{y0} {xm},{ym} {x1},{y1}", w, "#f4f6b6", a=0.88 * al, w0=0.35, w1=0.15, peak=0.35, blur=0.7)


def _pg(h):
    v = [int(h[i:i + 2], 16) for i in (1, 3, 5)]
    return tuple(int(round((x + 538.3) / 3.361)) if x > 228 else x for x in v)


HAZE = [("170,235 260,215 350,235 395,270 380,330 300,372 215,355 165,300", "#f4f5ce", 0.8, 22),
        ("1010,270 1090,255 1170,275 1185,330 1150,370 1070,375 1015,340", "#dcdfac", 0.75, 22),
        ("1400,380 1470,370 1540,395 1570,440 1550,480 1490,490 1430,470 1395,430", "#c9cf7e", 0.75, 16),
        ("1740,240 1800,250 1880,270 1990,280 1990,390 1900,395 1840,370 1790,330 1750,290", "#e4e4a6", 0.85, 22),
        ("1295,270 1340,245 1400,250 1428,285 1410,325 1350,338 1305,315", "#e6e9b4", 0.7, 24),
        ("720,210 800,170 880,200 900,300 880,400 800,430 730,390 705,300", "#eef0c0", 0.3, 30),
        ("985,330 1060,280 1160,300 1215,380 1210,480 1150,560 1060,570 990,500 970,410", "#eaedb8", 0.35, 30),
        ("1045,530 1110,512 1175,535 1180,585 1120,610 1055,592", "#eef0c4", 0.35, 24),
        ("300,790 420,745 540,770 560,840 480,895 360,890 300,850", "#e3e8a0", 0.3, 30),
        ("1590,590 1660,560 1760,545 1790,575 1720,615 1640,650 1595,640", "#eceec2", 0.6, 20)]
# typed zones that carry loose seeded marks (zone, number of tries, share of dark marks)
SCATTER = [("690,110! 1010,90! 1300,110! 1320,640! 1010,660! 700,650!", 260, 0.45),
           ("1300,240! 1700,250! 1920,400! 1920,660! 1300,660!", 200, 0.4),
           ("-60,330! 250,240! 330,330! 300,500! 160,700! -60,700!", 200, 0.35),
           ("560,-200! 1100,-220! 1300,-60! 1290,110! 700,120! 600,60!", 120, 0.4)]
RINGS2 = [(790, 330, 16, "r"), (765, 362, 13, "r"), (858, 385, 10, "r"), (1040, 228, 8, "r")]
ARCS2 = [(1565, 295, 7, 20, 150), (1700, 350, 6, 200, 140), (1640, 405, 7, 90, 160), (1740, 395, 9, 300, 150),
         (1640, 455, 6, 150, 150), (850, 530, 14, 200, 140), (790, 560, 10, 30, 150), (905, 612, 12, 120, 150)]


W_BAND = "#efebe9"


def _scatter(c, k, spec, n, dark):
    """loose olive marks (dabs, commas, tiny rings) inside a typed zone; a coarse noise mask leaves them standing
    in irregular clumps."""
    zone = path(spec)
    b = zone.getBounds()
    with clip(c, zone):
        with layer(c):
            for i in range(n):
                rg = rng_for("s17sc", k, i)
                x = rg.uniform(b.left(), b.right())
                y = rg.uniform(b.top(), b.bottom())
                sz = rg.uniform(1.3, 4.0)
                colr = mix("#5c6420", "#8b9440", rg.random()) if rg.random() < dark else mix("#a8b060", "#c9cf86", rg.random())
                t = rg.random()
                if t < 0.45:
                    fill(c, ellipse(x, y, sz, sz * rg.uniform(0.4, 0.8), rg.uniform(0, 180)), colr, a=0.75, blur=0.7)
                elif t < 0.85:
                    _arc(c, x, y, sz * 2.4, rg.uniform(0, 360), rg.uniform(80, 210), colr, w=rg.uniform(1.2, 2.2), a=0.75)
                else:
                    stroke(c, circle(x, y, sz * 2.2), colr, 1.3, a=0.6, closed=True, blur=0.5)
            fill(c, BB, shader=noise(0.012, 0.012, 2, 500.0 + k, color="#000000", gain=6.0, bias=-0.3), blend="dstin")


def draw_surface(c):
    fill(c, BB, shader=lin((0, -340), (0, 1350), [_pg("#f8feb8"), W_BAND, W_BAND, _pg("#fafebb"),
                                                 _pg("#eaefa2")], [0.2, 0.3, 0.56, 0.66, 0.76]))
    # soft haze, then the faintest tint patches
    for spec, colr, a, bl in HAZE:
        fill(c, path(spec), _pg(colr), a=a, blur=bl)
    for k, (spec, colr, a) in enumerate(PATCHES):
        _cloud(c, path(spec), colr, 10, 200.0 + k, a=min(1.0, a + 0.25), f2=0.05, gain=2.4, off=-0.6)
    for k, (spec, n, dark) in enumerate(SCATTER):
        _scatter(c, k, spec, n, dark)
    _seas(c)
    # lighter, pale-flecked inclusions inside sea A's dark core (2366)
    for k, spec in enumerate(("500,335 560,330 590,350 585,385 550,400 510,395 495,365",
                              "400,480 430,500 455,560 470,630 450,640 425,590 405,530",
                              "330,215 380,200 430,205 470,225 480,270 440,300 390,300 345,280",
                              "300,560 340,548 370,575 380,620 350,650 310,640 290,600")):
        _cloud(c, path(spec), "#c3c97c", 10, 260.0 + k, a=0.95, f1=0.035, f2=0.1, gain=3.4, off=-1.0)
    for k, fld in enumerate(FIELDS):
        _field(c, k, *fld)
    for x0, y0, x1, y1, w in STREAKS:
        taper(c, f"{x0},{y0} {(x0 + x1) / 2},{(y0 + y1) / 2} {x1},{y1}", w, "#f1f3b4", a=0.8, w0=0.3, w1=0.2, blur=0.8)
    _rays(c)
    for x, y, r, kind in RINGS + RINGS2:
        _ring(c, x, y, r, kind)
    for x, y, r, a0, sw in ARCS + ARCS2:
        _arc(c, x, y, r, a0, sw)
    # loose olive commas and dots over the lower yellow ground (seeded scatter, denser to the lower left)
    for i in range(420):
        rg = rng_for("s17low", i)
        x = rg.uniform(60, 1860)
        y = 700 + 560 * rg.random() ** 1.3
        if rg.random() > (0.9 if x < 700 else 0.5):
            continue
        sz = rg.uniform(1.5, 5.0)
        colr = mix("#7e8638", "#b9c070", rg.random())
        if rg.random() < 0.5:
            fill(c, ellipse(x, y, sz, sz * rg.uniform(0.4, 0.8), rg.uniform(0, 180)), colr, a=0.75, blur=0.8)
        else:
            _arc(c, x, y, sz * 2.2, rg.uniform(0, 360), rg.uniform(80, 220), colr, w=rg.uniform(1.3, 2.4), a=0.75)


def draw_moon(c, f, m_moon, ctx=None):
    cx, cy = disc_at(f, m_moon)
    disc = circle(cx, cy, DISC_R)
    # glow outside the limb
    ro = DISC_R + 22.0
    fill(c, circle(cx, cy, ro), shader=rad((cx, cy), ro, ["#eef2a2c8", "#eef2a2c8", "#eef2a200"], [0.0, DISC_R / ro, 1.0]))
    with clip(c, disc):
        with xf(c, m=m_moon):
            if ctx is None:
                draw_surface(c)
            else:
                def _art(cv):
                    cv.translate(-A0[0], -A0[1])
                    with layer(cv, blur=1.3):
                        draw_surface(cv)
                img, _ = ctx.cache("s17_moon_surface3", A1[0] - A0[0], A1[1] - A0[1], _art, res=1.0)
                draw_image(c, img, A0[0], A0[1], A1[0] - A0[0], A1[1] - A0[1])
        _limb(c, cx, cy)


def _limb(c, cx, cy):
    """the darker olive band inside the limb (a radial gradient ring) with tangential streaks (seeded marks)."""
    R = DISC_R
    fill(c, circle(cx, cy, R), shader=rad((cx, cy), R, ["#b0b86800", "#b0b86880", "#868e42c8", "#596128f0"],
                                          [1 - 95.0 / R, 1 - 48.0 / R, 1 - 12.0 / R, 1.0]))
    for i in range(700):
        rg = rng_for("s17limb", i)
        a = math.radians(rg.uniform(15, 165))
        d = abs(rg.normal()) * 30 + 3
        rr = R - d
        x, y = cx + rr * math.cos(a), cy + rr * math.sin(a)
        if y < -40 or y > 1120 or x < -40 or x > 1960:
            continue
        L = rg.uniform(6, 26) * (1.0 - min(d, 80) / 120.0)
        wd = rg.uniform(1.0, 3.2)
        colr = "#59611f" if rg.random() < 0.7 else "#eef0b0"
        fill(c, ellipse(x, y, L, wd, math.degrees(a) + 90 + rg.uniform(-9, 9)), colr, a=rg.uniform(0.3, 0.65))
