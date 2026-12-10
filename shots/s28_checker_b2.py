"""Shot 28, drawing B, second version (3070..3076: the bowed head, closer; the eyes are small dark slits under the fringe). (A set of extra lit locks for the lower fringe was The shirt and the upper hair (crown fan, slits, upper locks) are the ones of s28_checker_b / s28_checker_bhair, used unchanged. Replaces s28_checker_b.draw_b (same interface)."""
from dn import *

from .s28_checker_b import SHIRT_B, SHIRT_LINES_B
from .s28_checker_bhair import draw_hair_b


def band(a, b):
    """closed lock from its two edges (both typed from the root to the shared tip)"""
    A = a.split()
    B = b.split()[::-1]
    A[-1] = A[-1].rstrip("!") + "!"
    if B[0].rstrip("!") == A[-1].rstrip("!"):
        B = B[1:]
    return path(" ".join(A + B))


# ------------------------------------------------------------------ face
FACE = path("760,890 820,905 900,915 980,925 1060,925 1140,915 1220,905 1250,900 1255,960 1250,1090! 770,1090! 760,1000")
# the lit lower face: its upper edge is the shadow of the fringe, with the nose shadow spike (tip 1022,1024)
FACE_LIT = path("828,974! 860,976 900,970 940,962 968,960 996,966! 1000,974 1002,1002 1016,1018 1022,1024! 1026,1002 "
                "1024,973! 1032,970 1064,978 1100,984 1140,986 1168,982 1178,976! 1260,1090! 760,1090!")
NOSE = "958,1056,1 969,1066,8 984,1072,4 992,1070,3 1001,1067,7 1016,1058,1"

# ------------------------------------------------------------------ eyes: narrow openings, dark irises that fill
# most of them, a sliver of the eyeball showing at each corner
EYE_L = path("810,931! 825,926 845,925 868,927 885,933 901,944! 888,951 868,955 845,954 825,947 814,939")
EYE_R = path("1076,950! 1090,941 1110,936 1132,936 1150,939 1164,943! 1152,953 1132,960 1112,961 1094,957 1082,953")
IRIS_L = (861, 939, 23, 15)
IRIS_R = (1122, 948, 24, 14)
GLINTS = [(820, 937, 5, 3.2, 20, "#8a8e96"), (891, 943, 4, 2.6, 15, "#6a6a72"),
          (1086, 948, 5, 3.0, 12, "#9a989f"), (1156, 944, 4.5, 2.8, -15, "#868c92")]
LASH = ["806,933,1 825,925,3 846,923,3.5 868,925,3.5 886,932,3 903,946,1",
        "1073,952,1 1090,940,3 1110,934,3.5 1132,934,3.5 1150,937,3 1167,944,1"]
UNDER = ["822,950,1 845,958,3 870,958,3 890,953,1", "1088,960,1 1112,965,3 1135,964,3 1154,956,1"]

# ------------------------------------------------------------------ lower fringe
# lock tips that hang over the brow and reach the eyes (dark), root edge to tip twice
TIPS = [
    band("790,868 800,900 810,922 820,935", "818,868 823,900 824,920 820,935"),
    band("845,878 858,900 870,915 882,927", "868,876 877,898 882,912 882,927"),
    band("885,883 898,905 910,920 918,931", "906,880 915,902 919,916 918,931"),
    band("958,896 973,930 988,952 1000,969", "1002,894 1008,925 1007,950 1000,969"),
    # right of the middle the locks lean the other way
    band("1048,896 1044,920 1041,938 1040,953", "1072,898 1060,925 1048,940 1040,953"),
    band("1084,891 1079,912 1077,926 1076,939", "1106,893 1094,915 1083,928 1076,939"),
    band("1130,888 1125,908 1122,920 1121,933", "1152,890 1140,910 1128,922 1121,933"),
    band("1174,893 1169,915 1166,930 1165,943", "1196,895 1184,915 1172,930 1165,943"),
]

def _eye(c, e, iris):
    cx, cy, rx, ry = iris
    fill(c, e, shader=lin((e.getBounds().left(), 0), (e.getBounds().right(), 0), ["#4c5058", "#33363d", "#4c5058"]),
         blur=0.8)
    with clip(c, e):
        fill(c, ellipse(cx, cy, rx, ry), "#22060e", blur=0.9)
        fill(c, ellipse(cx + 2, cy - 2, rx * 0.55, ry * 0.6), "#0c0308", a=0.85, blur=2.5)
        fill(c, ellipse(cx - 4, cy + ry * 0.55, rx * 0.7, ry * 0.4), "#4a0a18", a=0.6, blur=2.5)


def draw_b(c):
    fill(c, SHIRT_B, shader=lin((0, 800), (0, 1080), ["#8f939b", "#80828a", "#6c6e75"]), blur=1.0)
    for s in SHIRT_LINES_B:
        taper(c, s, color="#3c3f47", blur=0.8)
    fill(c, FACE, "#2c3036", blur=2)
    fill(c, FACE_LIT, shader=lin((0, 960), (0, 1080), ["#55585b", "#5a5d60"]), blur=1.6)
    for s in UNDER:
        taper(c, s, color="#1c2026", a=0.5, blur=2.0)
    _eye(c, EYE_L, IRIS_L)
    _eye(c, EYE_R, IRIS_R)
    for x, y, rx, ry, rot, colr in GLINTS:
        fill(c, ellipse(x, y, rx, ry, rot), colr, blur=1.0)
    for s in LASH:
        taper(c, s, color="#070d13", a=0.8, blur=1.0)
    taper(c, NOSE, color="#2a2b31", blur=1.4)
    draw_hair_b(c)
    for lk in TIPS:
        fill(c, lk, "#061620", blur=0.9)
