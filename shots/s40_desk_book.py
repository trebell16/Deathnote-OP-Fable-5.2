from dn import *
import skia

COVER = path("713,440! 1212,441! 1341,945! 580,946!")
RIGHT_EDGE = path("1211,441! 1217,442! 1347,947! 1340,946!")            # white page block along the right
BOTTOM_EDGE = path("580,945! 1342,945! 1349,947! 1349,960! 584,960! 576,954!")   # page block along the bottom
LEFT_LIP = path("713,440! 722,441! 590,946! 580,946!")                   # dark rounded spine edge

BOOK_LIGHT = path("560,594 660,594 760,601 860,613 950,634 1020,658 1078,688 1106,712 1114,732 1104,752 1076,774 "
                  "1020,804 950,826 880,842 800,852 700,858 600,858 560,858")

LETTERS = [
    # D: stem with a small serif and a foot, the bowl, the dash inside
    "800,485,3.2 800,497,4.6 799,510,4.6 798,522,4.6 796,529,4 793,531,2.4",
    "794,486,2.4 800,485,3.6 807,486,2.6",
    "801,487,2.6 815,487,3 828,488,3.6 834,492,4.4 838,496,4.6 841,501,4.6 842,506,5 841,511,5 839,514,5 836,517,4.6 830,520,4.6 820,522,4.4 810,524,4 803,525,3.2",
    "816,504,3.2 822,504.5,2.6",
    # E
    "858,497,3.6 857,504,4.6 856,512,4.4 853,520,4",
    "856,498.5,3.4 864,498.5,3.2 872,498,3 883,498.5,2.8",
    "856,507,3.4 863,507,3.4 870,507,2.8",
    "851,520,3.6 860,520.5,3.8 870,521,3.6 878,521.5,3",
    # A
    "898,494,2.6 894,501,4.2 892,507,4.2 890.5,513,4.6 889,519,5 886,522,3.6",
    "898,494,2.6 902.5,501,3.8 906,507,4.2 909.5,513,4.8 912.5,519,5 913,521,3.6",
    "895,510,2.6 899,510,2.8 904,510,2.6",
    # T (the stem rises through the bar)
    "912,497,3.2 920,497,3.6 930,497,4 945,496.5,3.2",
    "931,488,3.6 933,496,4.4 933.5,505,4 934,513,5 935.5,520,6",
    # H
    "951,494,3.2 955,499,4.4 957,506,4.4 957,514,4.4 956,522,5",
    "977,494,3.6 977.5,503,4.8 977.5,513,3.6 978.5,522,4.6",
    "957,507,3 966,507,3.4 975,507,3",
    # N
    "1021,495,2.4 1020,501,4 1019.5,510,5 1019.5,518,5 1017,522,3",
    "1016,498,2.6 1020,498,3.6 1025,498,3",
    "1023,498,3.2 1027,501,4.2 1032,504,4.6 1036,507,5 1039.5,510,5 1043.5,513,5 1048,516,5 1051,519,5 1055,522,4",
    "1049,494,3.6 1049,500,4.8 1050,507,4.4 1050,513,4.4 1051,517,4",
    # T
    "1091,497.5,2.6 1100,498,3.4 1109,498,3.8 1127,498,3.2",
    "1109.5,490,3.8 1109.5,500,5 1108,510,4.6 1107.5,516,6 1107,520,6",
    # E
    "1134,501,3.6 1134,507,4.6 1135.5,513,4.6 1137.5,519,5 1138,523,5",
    "1131,501,3.6 1140,501,3.6 1150,501,3.4 1159,501,3",
    "1136,513,3.2 1145,513,3.2 1154,513.5,3.6",
    "1136,522,4 1145,523,3.6 1152,524,4 1163,525,3.2",
]
O_RING = ellipse(1075.5, 510.5, 14.2, 10)
LETTER_COL = "#b2acaa"


def _texture_marks():
    """Embossed leather marks (seeded): short diagonal ticks, a dark side and a lit side."""
    r = rng_for("s40book_tex")
    marks = []
    for i in range(1500):
        x = 600 + r.rand() * 520
        y = 600 + r.rand() * 260
        ln = 4 + r.rand() ** 1.5 * 13
        ang = -0.85 + (r.rand() - 0.5) * 0.9
        dx, dy = math.cos(ang) * ln / 2, math.sin(ang) * ln / 2
        bx, by = (r.rand() - 0.5) * ln * 0.6, (r.rand() - 0.5) * ln * 0.6
        marks.append(("%.1f,%.1f %.1f,%.1f %.1f,%.1f" % (x - dx, y - dy, x + bx * 0.5, y + by * 0.5, x + dx, y + dy),
                      1.2 + r.rand() * 1.6))
    return marks


import math
MARKS = _texture_marks()


def _lit_marks():
    out = []
    for spec, w in MARKS:
        x, y = [float(v) for v in spec.split()[1].split(",")]
        k = sum(1 for dx, dy in ((0, 0), (14, 0), (-14, 0), (0, 12), (0, -12), (10, 9), (-10, -9), (10, -9), (-10, 9))
                if BOOK_LIGHT.contains(x + dx, y + dy)) / 9.0
        if k > 0:
            out.append((spec, w, k * k))
    return out


MARKS_LIT = _lit_marks()


def notebook(c):
    # soft contact shadow round the book
    fill(c, poly("575,948 1352,950 1356,966 580,966"), "#0a0f0e", a=0.8, blur=5)
    fill(c, COVER, shader=lin((0, 440), (0, 946), ["#20211e", "#1b1b19", "#171717"]))
    with clip(c, COVER):
        # haze makes the top right of the cover a little lighter and greener
        fill(c, rect(700, 430, 660, 200), shader=rad((1260, 430), 420, ["#3a403a90", "#00000000"]))
        # fine leathery grain over the whole cover
        tex_fill(c, COVER, noise(0.09, 0.07, 3, 4, 'turb'), a=0.035, blend='screen')
        # the light
        # brightest (whitish cream) at the right tip, tan towards the spine: an elliptical radial ramp
        with layer(c, blur=9):
            with clip(c, BOOK_LIGHT):
                with xf(c, 0, 0, sx=1.0, sy=1.8, about=(1100, 728)):
                    c.drawPaint(paint(shader=rad((1100, 728), 470, ["#f3ecde", "#f6e3c0", "#ceb194", "#8b7a65", "#817b71"],
                                                       [0.04, 0.26, 0.51, 0.77, 0.98])))
        # embossed leather relief: each mark is faded by how far inside the light it sits
        with clip(c, BOOK_LIGHT):
            for spec, w, k in MARKS_LIT:
                taper(c, spec, w, "#8a7058", a=0.32 * k, blend='mul', w0=0.3, w1=0.3, blur=1.0)
            with xf(c, 1.4, 1.4):
                for spec, w, k in MARKS_LIT:
                    taper(c, spec, w * 0.9, "#6a5a48", a=0.45 * k, blend='screen', w0=0.3, w1=0.3, blur=1.0)
            # the board's inset groove parallel to the spine
            taper(c, "731,441 680,690 628,946", 2.0, "#6a5444", blend='mul', a=0.5, blur=0.6)
            taper(c, "734,441 683,690 631,946", 1.6, "#5a4c3c", blend='screen', a=0.4, blur=0.6)
    fill(c, LEFT_LIP, shader=lin((0, 440), (0, 946), ["#0d1110", "#141716"]))
    taper(c, "722,443 656,700 592,943", 2.2, "#4a4c46", a=0.6)
    taper(c, "713,441 646,700 581,945", 2.2, "#8a908a", a=0.7)
    fill(c, RIGHT_EDGE, shader=lin((0, 441), (0, 946), ["#f2f8ee", "#dfe8da", "#d8e2d2"]))
    fill(c, BOTTOM_EDGE, shader=lin((0, 945), (0, 960), ["#2a302e", "#232927", "#1a1e1d"]))
    taper(c, "590,948 960,949 1344,949", 1.6, "#8a9490", a=0.6)
    taper(c, "590,955 960,956 1346,956", 1.4, "#6c7672", a=0.5)
    stroke(c, poly("713,440 1212,441"), "#3d403a", 1.6, a=0.7)
    # title
    with layer(c, blur=0.7):
        for spec in LETTERS:
            taper(c, spec, None, LETTER_COL)
        stroke(c, O_RING, LETTER_COL, 3.8)
        fill(c, circle(1074, 510, 2.2), LETTER_COL)
