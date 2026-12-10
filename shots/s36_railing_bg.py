"""s36_railing background: stormy sky (typed gradient + soft typed cloud / light shapes + drifting cloud texture), dark post with the white glow at the far left, and the iron railing (out of focus except round the big post). Everything in key-frame 3960 coordinates (camera is static). Sizes and opacities of the soft sky shapes were settled by"""
import math

from dn import *
import skia

FRAME = rect(-20, -20, 1960, 1120)
# the dark storm side: black at the top, navy in the middle, blue low down
STORM = lin((0, 0), (0, 1080), ["#17181d", "#1b252c", "#1f343c", "#234152", "#2a5773"], [0.0, 0.3, 0.55, 0.75, 1.0])
# soft shapes, painted in this order: (shape, colour, opacity, blur)
SKY_SHAPES = [
    # ---- the teal light: a big body left of centre, greyer at the top, a pale cyan core beside the figure
    (ellipse(620, 640, 500, 620, 0), "#5fb0ad", 1.0, 120),
    (ellipse(700, 90, 380, 230, 0), "#6e9a95", 0.8, 90),
    (ellipse(820, 330, 260, 200, 20), "#57827e", 0.6, 80),
    (ellipse(720, 800, 330, 230, 0), "#7fb4b6", 0.95, 80),
    (ellipse(600, 500, 150, 120, 0), "#99ced2", 0.8, 70),
    # dimmer teal reaching into the dark half
    (ellipse(1050, 650, 270, 190, -15), "#34676d", 0.7, 80),
    (ellipse(1110, 880, 270, 120, 0), "#42808d", 0.7, 70),
    # ---- the glow at the left: lower haze first, then the wide pale column, then its white core
    (ellipse(150, 1000, 320, 160, 0), "#88acc8", 0.85, 80),
    (ellipse(230, 760, 290, 300, 0), "#81a2a7", 0.9, 100),
    (ellipse(300, 290, 340, 330, 0), "#dce4e6", 0.75, 110),
    (ellipse(235, 80, 230, 320, 0), "#f6f5f8", 1.0, 80),
    # pale light band along the bottom, behind the railing
    (ellipse(780, 1065, 520, 130, 0), "#83a4ae", 0.8, 70),
    (ellipse(335, 950, 120, 150, 0), "#679bab", 0.55, 60),
    (ellipse(925, 375, 150, 210, 15), "#3d6563", 0.55, 70),
]


def draw_sky_static(c):
    """Typed sky for the static cache: storm gradient, then the soft cloud and light shapes."""
    fill(c, FRAME, "#000000", shader=STORM)
    for shape, colr, a, blur in SKY_SHAPES:
        fill(c, shape, colr, a=a, blur=blur)


CLOUD_FORMS = [
    # the storm's dark body right of the diagonal that cuts the teal light off (everything else sits in it)
    ("1060,-60 1100,120 1160,260 1240,370 1310,480 1350,600 1370,740 1380,900 1980,900 1980,-60", "#1b252c", 0.8, 110),
    # dark arm that curls down and to the left out of the storm, cutting into the teal light
    ("1000,-40 1060,80 1100,200 1090,320 1040,430 1010,500 1070,470 1150,380 1210,280 1220,180 1190,80 1160,-40",
     "#1c2a30", 0.5, 38),
    # charcoal mass along the top right, lumpy underside
    ("1140,-40 1160,60 1230,120 1330,110 1420,150 1540,140 1640,180 1760,150 1860,190 1980,170 1980,-40",
     "#17191e", 0.95, 26),
    # grey-teal plume sweeping up to the right through the upper middle, a lighter lump in it
    ("1150,330 1230,250 1330,180 1440,150 1530,170 1520,230 1430,260 1340,300 1260,370 1190,410", "#263b41", 0.35, 28),
    ("1300,230 1380,180 1470,170 1500,205 1420,235 1340,270", "#2c4449", 0.2, 20),
    # the charcoal core at the right, darker in its middle
    ("1560,200 1660,230 1760,250 1880,300 1980,330 1980,640 1880,620 1780,590 1690,560 1620,480 1580,380 1550,290",
     "#182028", 0.45, 32),
    ("1700,380 1800,360 1900,400 1940,480 1880,560 1780,560 1700,500", "#141a20", 0.3, 26),
    # dim teal-slate lump left of the core
    ("1500,330 1570,290 1660,300 1750,330 1790,390 1730,430 1640,440 1560,420 1510,380", "#22353c", 0.5, 22),
    # teal cloud body in the middle, a lighter lump in it, its streak running on to the right
    ("1120,600 1180,540 1260,515 1350,520 1430,550 1460,610 1420,670 1340,690 1240,690 1160,665", "#2a4f55", 0.45, 26),
    ("1180,590 1250,550 1330,548 1390,580 1370,630 1290,650 1210,640", "#30595f", 0.3, 18),
    ("1430,560 1540,540 1660,560 1760,600 1700,640 1580,625 1470,620", "#25434a", 0.5, 24),
    # dark lump under the teal body, ragged underside with a point at (1420,830)
    ("1250,700 1300,660 1380,650 1470,655 1550,690 1585,740 1540,790 1470,815 1420,830 1380,800 1310,780 1265,745",
     "#1b2a31", 0.5, 22),
    ("1330,700 1420,685 1500,710 1520,750 1450,780 1370,765", "#17242b", 0.3, 16),
    # blue bank low on the right: a peaked hill (1727,747), a lower hump to its left, brighter inside
    ("1400,960 1430,880 1500,820 1560,800 1620,790 1680,765 1727,747 1780,770 1850,790 1980,800 1980,960",
     "#27506f", 0.85, 20),
    ("1470,900 1520,850 1590,830 1640,860 1600,920", "#2f6690", 0.5, 16),
    ("1600,900 1650,830 1720,790 1800,810 1880,840 1900,900", "#3572a0", 0.4, 24),
    ("860,-40 1000,-40 1060,120 1040,260 960,300 900,200 860,90", "#3c5d5f", 0.45, 50),
    # brighter teal lump beside the figure
    ("690,560 740,440 830,400 900,470 905,600 860,720 770,750 700,690", "#6fb9b8", 0.35, 34),
]
_FORM_PATHS = [(path(sp), colr, a, bl) for sp, colr, a, bl in CLOUD_FORMS]


def _cloud_forms(c):
    """The cloud masses, drawn once with a 100 px margin for the drift."""
    c.translate(100, 100)
    for shape, colr, a, bl in _FORM_PATHS:
        fill(c, shape, colr, a=a, blur=bl)


# drifting cloud texture: soft, low-contrast darker / bluer mottling over the right two thirds. Masked by a
# horizontal gradient so there is no visible edge.
def _cloud_mask(c):
    return lin((760, 0), (1250, 0), [col("#000", 0.0), col("#000", 1.0)])


def _cloud_tex(c):
    """The soft cloud mottling, drawn once (with a 100 px margin for the drift) and already masked."""
    c.translate(100, 100)
    with layer(c, blur=18):
        fill(c, rect(-100, -100, 2200, 1300), shader=noise(0.0022, 0.004, 3, 7.0, color="#0e161b", gain=1.6, bias=-0.30))
        fill(c, rect(-100, 500, 2200, 800), shader=noise(0.003, 0.005, 3, 11.0, color="#3a7090", gain=1.6, bias=-0.40), a=0.5)
        fill(c, rect(-100, -100, 2200, 1300), shader=_cloud_mask(c), blend="dstin")


def draw_clouds(c, f, ctx=None):
    dx = (f - 3960) * 0.15
    dy = (f - 3960) * -0.03
    if ctx is None:               # no cache available: draw it directly (slow)
        with xf(c, dx * 0.6 - 100, dy * 0.6 - 100):
            _cloud_forms(c)
        with xf(c, dx - 100, dy - 100):
            _cloud_tex(c)
        return
    forms, _ = ctx.cache("s36_cloudforms", 2200, 1300, _cloud_forms, res=0.5)
    draw_image(c, forms, dx * 0.6 - 100, dy * 0.6 - 100, 2200, 1300)
    img, _ = ctx.cache("s36_cloudtex", 2200, 1300, _cloud_tex, res=0.5)
    draw_image(c, img, dx - 100, dy - 100, 2200, 1300, a=0.6)


# ------------------------------------------------------------------------------------------------ post + glow
def draw_post(c):
    # dark post at the far left (x 0..95), soft right edge (out of focus), a pale sliver of sky along the frame edge
    fill(c, rect(-10, -10, 102, 1100), "#141416", blur=5)
    fill(c, rect(25, -10, 40, 1100), "#111113", blur=8)
    fill(c, rect(-6, 0, 10, 1080), shader=lin((0, 0), (0, 1080), [col("#4a4c50"), col("#9aa6aa"), col("#8aa0a8")]), blur=3)


INK = "#1d2426"


def _bar(c, x0, x1, y0, colr, y1=1090, a=None):
    fill(c, rect(x0, y0, x1 - x0, y1 - y0), colr, a=a)


def _pale_bar(c, x0, x1, y0, body, edge, we=6):
    """A flat pale bar seen from the front: light body, whiter left and right edges."""
    _bar(c, x0, x1, y0, body)
    _bar(c, x0, x0 + we, y0, edge)
    _bar(c, x1 - we * 1.6, x1, y0, edge, a=0.8)


def _dark_post(c, x0, x1, y0, colr="#2e383c"):
    _bar(c, x0, x1, y0, colr)
    # painted, mottled surface: a lighter soft patch and a darker right side
    fill(c, rect(x0 + 6, y0 + 10, (x1 - x0) * 0.45, 170), "#3d494d", blur=7)
    fill(c, rect(x1 - 10, y0, 9, 190), "#20282b", blur=3)


_WORN = [
    ("638,925 660,930 666,960 658,990 642,985 636,955", ["645,912,0 646,935,2 645,962,0", "668,950,0 669,975,1.6 668,1000,0"]),
    ("728,932 752,928 758,965 750,1002 732,998 726,960", ["740,1005,0 741,1030,2 740,1058,0", "764,915,0 765,940,1.6 764,962,0"]),
    ("820,962 846,958 852,1000 844,1042 824,1038 818,1000", ["830,912,0 831,935,2 830,955,0", "858,1030,0 859,1055,1.6 858,1080,0"]),
    ("1050,940 1080,945 1088,985 1078,1020 1054,1012 1048,975", ["1062,1020,0 1063,1045,2 1062,1070,0", "1090,930,0 1091,955,1.6 1090,975,0"]),
]


def _iron_post(c, x0, x1, y0, k, base="#2c3638"):
    """A dark iron slat, mottled: darker right side, noise blotches, a worn grey-green patch, pale drips."""
    r = rect(x0, y0, x1 - x0, 1090 - y0)
    fill(c, r, shader=lin((x0, 0), (x1, 0), [base, base, "#20282b"], [0, 0.6, 1.0]))
    with clip(c, r):
        fill(c, r, shader=noise(0.03, 0.012, 3, 11.0 + 7 * k, color="#46575a", gain=2.4, bias=-0.45), a=0.8)
        fill(c, r, shader=noise(0.05, 0.02, 2, 31.0 + 5 * k, color="#161c1f", gain=2.4, bias=-0.5), a=0.7)
        patch, drips = _WORN[k]
        fill(c, patch, "#3e4e4d", blur=5, a=0.8)
        for d in drips:
            taper(c, d, color="#7d979c", a=0.55, blur=0.8)


def _worn_bar(c, x0, x1, y0, ragged, body="#90b2bd"):
    """A pale bar: blue body, a whiter left edge, a ragged whiter streak down its right side (typed zigzag)."""
    fill(c, rect(x0, y0, x1 - x0, 1090 - y0), body)
    fill(c, rect(x0, y0, 4, 1090 - y0), "#b4ccd1", a=0.8)
    P_, C_, _ = pts(ragged)
    fill(c, ragged + " %d,1090! %d,%d!" % (x1, x1, y0), "#bcd3d8", blur=1.2)


def draw_railing(c):
    if LEFT6:
        with layer(c, blur=2.4):
            fill(c, "160,1095! 172,1062 186,1034 200,1010 212,990 222,972! 222,1095!", "#465158", a=0.55, blur=5)
            _bar(c, 222, 240, 973, "#3f4c50")
            _bar(c, 240, 260, 962, "#58676e")
            _bar(c, 260, 280, 958, "#3e4b4d")
            _bar(c, 280, 300, 950, "#677b7e")
            _bar(c, 300, 312, 946, "#36403d")
            _bar(c, 312, 324, 942, "#8399a1")
            _bar(c, 324, 361, 938, "#3d4748")
            fill(c, "324,938! 361,932! 361,962 350,972 336,966 324,950!", "#343c3f", blur=3)       # shadow under the rail
            _bar(c, 380, 392, 928, "#83979e")
            fill(c, "340,1011! 375,1009! 375,1018! 340,1020!", "#849895")
            fill(c, rect(300, 1025, 12, 6), "#849895")
            # the rail: bright and about 11 px deep at the figure, dimmer and thinner where it turns down at the left
            fill(c, "392,917! 360,921 340,926 320,932 300,940 280,948 260,956 240,964 222,973! 222,983! 240,974 260,965 "
                    "280,957 300,950 320,943 340,937 360,933 392,929!",
                 shader=lin((230, 0), (392, 0), ["#7596a4", "#8ba9af", "#92aeb4", "#9fb8c0"]))
            stroke(c, "224,977 214,990 202,1010 188,1036 174,1064 162,1092", "#7596a4", 7, a=0.6, cap="butt", blur=2)
    else:
        _railing_left5(c)
    with layer(c, blur=2.0):
        for k, (x0, x1) in enumerate([(627, 680), (720, 777), (813, 870)]):
            _iron_post(c, x0, x1, 906, k)
        fill(c, rect(603, 910, 24, 180), "#a9c5cc")
        fill(c, "612,910! 616,950! 613,990! 617,1040! 614,1090! 627,1090! 627,910!", "#c3d6da", blur=1.2)
        _worn_bar(c, 680, 720, 912, "703,912! 707,935! 703,960! 709,985! 704,1010! 710,1040! 705,1065! 709,1090!")
        _worn_bar(c, 777, 813, 912, "797,912! 801,930! 796,955! 802,980! 798,1005! 803,1035! 799,1060! 802,1090!")
        fill(c, rect(870, 912, 30, 180), "#86b2bb")
        # bracket stubs: pale top, dark underside, a bolt head at the post end
        for (x0, x1, y, h) in [(580, 625, 995, 8), (647, 703, 990, 11), (747, 790, 988, 11), (853, 897, 995, 8)]:
            fill(c, "%d,%d! %d,%d! %d,%d! %d,%d!" % (x0, y + 2, x1, y, x1, y + h, x0 + 3, y + h + 1), "#a4babf")
            fill(c, "%d,%d! %d,%d! %d,%d! %d,%d!" % (x0, y + 2, x1, y, x1, y + 3, x0, y + 5), "#cddbdd")
            stroke(c, "%d,%d %d,%d" % (x0 + 3, y + h + 1, x1 - 2, y + h), INK, 2.2, a=0.75)
            fill(c, ellipse(x1 - 5, y + h * 0.5 + 1, 2.2, 2.2), "#4d5d60")
        # top rail 600..900: uneven pale band, ragged bright top edge, dark line under it, a rust spot at its end
        fill(c, "598,892 640,890 700,891 760,889 820,890 870,888 902,889! 902,909! 860,911 800,910 740,912 690,911 "
                "640,913 598,912!", "#9db8c0")
        fill(c, "598,891! 650,889! 720,890! 790,888! 850,889! 902,888! 902,894! 860,896! 800,894! 730,897! 670,895! "
                "620,898! 598,896!", "#c9d9dc", a=0.85)
        fill(c, "640,904! 700,902! 760,905! 820,903! 870,906! 870,909! 800,908! 720,909! 640,908!", "#8eaab2", a=0.8)
        stroke(c, "598,913 690,912 800,911 900,910", "#33413f", 2.2, a=0.85)
        fill(c, ellipse(890, 914, 3, 2.4), "#8a6650", a=0.9)
        # big post with a rounded cap (x 900..987, top y 866)
        post = path("900,1090! 900,905 902,888 910,875 925,867 942,865 958,867 972,874 982,886 986,902 987,1090!")
        fill(c, post, shader=lin((917, 0), (987, 0), ["#2b3236", "#22272c", "#1a1e22"]))
        with clip(c, post):
            fill(c, post, shader=noise(0.028, 0.011, 3, 23.0, color="#4a5858", gain=2.2, bias=-0.42), a=0.7)
            fill(c, ellipse(942, 884, 26, 13), "#4c5a5e", blur=6, a=0.8)                 # lighter cap
            fill(c, "950,930 975,940 980,1010 960,1090 940,1090 948,1000", "#15181c", blur=9, a=0.7)
            # dull pale rim down the left side and thinly over the cap
            fill(c, "900,1090! 900,905 902,888 910,875 925,867 942,865 958,867 958,871 942,870 928,873 921,882 "
                    "919,905 919,1090!", "#86a7aa")
            fill(c, "900,1090! 900,905 902,888 908,878 908,905 907,1090!", "#aac4c8")
            stroke(c, "914,1090 914,905 916,886 923,877", "#5d7a80", 1.6, a=0.8)
            fill(c, "909,930! 913,960! 910,1000! 914,1040! 911,1090! 907,1090! 907,930!", "#cfdfe1", a=0.6, blur=1.0)
        stroke(c, post, INK, 1.8, closed=True, a=0.8)
        fill(c, "937,897! 1000,901 1060,904 1125,908! 1125,928! 1060,923 1000,920 937,916!", "#9fbcc4")
        fill(c, "937,897! 1000,901! 1060,904! 1125,908! 1125,913! 1060,909! 1000,906! 937,903!", "#c6d8db", blur=0.8)
        stroke(c, "940,917 1000,921 1060,924 1125,929", "#3a4a4e", 1.8, a=0.7)
        fill(c, "960,997! 1017,1003! 1017,1015! 990,1014! 960,1006!", "#b3c9cc")
        stroke(c, "962,1007 990,1015 1016,1016", INK, 2.0, a=0.7)
    with layer(c, blur=2.2):
        _iron_post(c, 1040, 1103, 925, 3, base="#232b2e")
        _worn_bar(c, 1020, 1040, 922, "1031,922! 1034,950! 1030,985! 1035,1020! 1031,1055! 1034,1090!", body="#98b9c2")
    draw_railing_right(c)


RIGHT6 = True
# the blue light low behind the right railing: (shape, colour, opacity, blur)
RAIL_LIGHT = [
    (ellipse(1285, 1040, 100, 95, 0), "#447f9b", 0.62, 38),
    (ellipse(1430, 1060, 90, 80, 0), "#427795", 0.62, 34),
    (ellipse(1600, 1055, 80, 75, 0), "#4e798d", 0.50, 34),
    (ellipse(1768, 1075, 55, 50, 0), "#3d7095", 0.55, 20),
]


def draw_railing_right(c):
    if not RIGHT6:
        return _railing_right5(c)
    for shape, colr, a, blur in RAIL_LIGHT:
        fill(c, shape, colr, a=a, blur=blur)
    # ---- first span (x 1100..1340), nearly in focus
    with layer(c, blur=3.0):
        fill(c, rect(1183, 938, 70, 160), "#212227")                                    # dark post 1
        fill(c, rect(1160, 925, 20, 170), "#7ea1a9", a=0.88)                                   # pale bar 1
        fill(c, "1070,1002! 1160,1000! 1160,1016! 1070,1018!", "#66858c")               # peg into bar 1
        fill(c, "1222,1010! 1307,1019! 1307,1034! 1222,1024!", "#6d8992")               # peg from post 1 to bar 2
        fill(c, "1095,906! 1200,911 1300,915 1345,921! 1345,949! 1300,943 1200,937 1095,926!", "#75949a")
        fill(c, "1095,906! 1200,911 1300,915 1345,921! 1345,930! 1300,925 1200,921 1095,914!", "#86aab2", a=0.8)
        fill(c, "1103,909! 1122,911! 1124,918! 1105,916!", "#4f6265", a=0.8)            # the dark gouge at its start
    # ---- second span (x 1300..1650), softer
    with layer(c, blur=4.5):
        fill(c, rect(1307, 943, 20, 150), "#608491")                                    # pale bar 2
        fill(c, rect(1328, 950, 69, 145), "#22252a")                                    # dark post 2
        fill(c, "1320,984! 1330,984! 1330,996! 1320,996!", "#292d34")                   # the peg mount at its side
        fill(c, "1370,1034! 1460,1046! 1460,1060! 1370,1048!", "#6d858a")               # peg from post 2 to bar 3
        fill(c, rect(1460, 962, 23, 132), "#6e959e", a=0.88)                                   # pale bar 3
        fill(c, rect(1485, 972, 68, 122), "#1c1d22")                                    # dark post 3
        fill(c, "1335,920! 1400,930 1480,940 1560,950 1645,963! 1645,992! 1560,981 1480,964 1400,957 1335,948!",
             shader=lin((1335, 0), (1645, 0), ["#749ba5", "#66868c", "#5c7680"]))
    # ---- the hoop and the last span (x 1545..1920), softest
    with layer(c, blur=6.0):
        fill(c, "1545,1062! 1612,1064! 1612,1082! 1545,1080!", "#4e798d", a=0.8)        # peg low in gap 3
        # the dark post inside the hoop, its top seen under the arch
        fill(c, "1662,1095! 1662,990 1668,970 1684,960 1704,959 1722,965 1736,978 1740,995! 1740,1095!", "#1e1d22")
        fill(c, "1668,972 1684,961 1704,960 1722,966 1734,978 1700,982 1675,980", "#353e44", a=0.8)
        # the next length of rail leaves the post inside the hoop and runs out of frame
        fill(c, "1686,976! 1700,977 1800,991 1925,1017! 1925,1054! 1800,1030 1700,1013 1686,1011!",
             shader=lin((1686, 0), (1920, 0), ["#5a6e70", "#647b82", "#536c74"]))
        # the hoop: left leg and arch, pale against the dark post
        stroke(c, "1650,1095 1650,1000 1653,977 1663,962 1680,955 1700,953 1718,958 1731,968", "#66858c", 17)
        stroke(c, "1663,962 1680,955 1700,953", "#758d9a", 9, a=0.7)
        fill(c, rect(1793, 1030, 27, 65), "#63828a")                                    # pale bar 5
        fill(c, rect(1820, 1054, 110, 42), "#1b1f23")                                   # dark post 5 at the frame edge


def _railing_right5(c):
    with layer(c, blur=4.5):
        _bar(c, 1185, 1255, 938, "#222b2f")
        _bar(c, 1160, 1180, 930, "#a2bdc4")
        _bar(c, 1305, 1320, 940, "#93afb6")
        fill(c, path("1100,907! 1220,914 1340,922! 1340,948! 1220,940 1100,929!"), "#9cb7bd")
        fill(c, rect(1070, 1005, 100, 14, 5), "#9db8bf", a=0.8)
        fill(c, rect(1220, 1016, 76, 18, 6), "#8faab2", a=0.6)
    with layer(c, blur=8):
        for (x0, x1, y0) in [(1327, 1400, 950), (1490, 1550, 970), (1660, 1745, 982), (1825, 1895, 1030)]:
            _bar(c, x0, x1, y0, "#1f272b")
        _bar(c, 1465, 1485, 958, "#8eadb3")
        fill(c, path("1320,920 1430,936 1540,954 1670,974 1770,994 1930,1014! 1930,1042! 1770,1020 1670,1000 1540,980 "
                     "1430,962 1320,946!"), shader=lin((1320, 0), (1920, 0), ["#94b0b6", "#829ea5", "#748f98"]))
        # hoop (rounded post top) rising into the rail at x 1640..1712
        stroke(c, "1640,1088 1643,1020 1650,978 1665,960 1682,955 1700,958 1712,965", "#8eacb0", 18)
        fill(c, rect(1405, 1040, 56, 15, 6), "#7c9ca2", a=0.7)


LEFT6 = True


def _railing_left5(c):
    with layer(c, blur=4.0):
        fill(c, "165,1090! 175,1040 195,990 215,965 285,942 335,927 392,918! 392,1090!", "#7f99a8", a=0.45)
        for (x0, x1, y0) in [(215, 250, 962), (270, 310, 945), (327, 360, 930)]:
            _bar(c, x0, x1, y0, "#4a5d66")
        for (x0, x1, y0, colr) in [(255, 268, 955, "#8aa4b0"), (312, 325, 942, "#a4bcc6"), (362, 390, 924, "#b0c8d0"),
                                   (198, 210, 985, "#7f99a2")]:
            _bar(c, x0, x1, y0, colr)
        fill(c, rect(340, 1008, 36, 9, 3), "#c6d8db")
        fill(c, rect(299, 1024, 13, 6, 3), "#c0d3d6")
        # top rail, curving steeply down at the left end
        stroke(c, "165,1088 175,1040 195,990 215,965 250,951 285,941 335,928 392,918", "#93adb8", 9, a=0.8, cap="butt")
        stroke(c, "190,1012 205,985 222,972 250,960 285,950 335,937 392,927", "#55686f", 3, cap="butt")
