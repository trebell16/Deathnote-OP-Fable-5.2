"""Shot 6, the white shirt (frame 243 coordinates): shoulder and back filling the lower left, the collar leaf with its point at (782,1002), the head's soft shadow over the right part, blue-grey fold shadows."""
from dn import *
import skia

OUTLINE = ("1250,283 1240,283 1200,284 1170,279 1150,273 1100,266 1080,263 1040,261 1000,260 900,259 820,261 795,265 780,269 770,273 750,285 730,299 710,317 690,339 670,363 "
           "655,385 645,402 635,425 628,445 622,465 617,485 612,505 608,530 604,555 600,580 597,600 591,618 579,640 "
           "564,660 553,680 538,700 524,720 506,736 496,746 491,753! 488,770 486,800 484,840 482,880 480,905 474,925 "
           "466,940 461,947! 452,955 438,970 424,985 411,1000 397,1020 383,1040 371,1060 360,1085")
SHIRT = path(OUTLINE + "! 1420,1085! 1420,283!")


def _outline_spec(w):
    out = []
    for tok in OUTLINE.split():
        x = float(tok.rstrip("!").split(",")[0])
        ww = w * clamp((1100.0 - x) / 80.0, 0.08, 1.0)   # the top edge right of x 1040 has no ink line
        out.append(tok.rstrip("!") + ",%g" % ww + ("!" if tok.endswith("!") else ""))
    return " ".join(out)


SHIRT_OUT = _outline_spec(4.5)

# the head's shadow over the right part: its edge runs from the hair down-left to the collar's corner, then down the
# right side of the lit triangle under the collar
SH_BIG = path("1242,290! 1238,330 1232,363 1220,420 1205,470 1186,494 1148,563 1109,625 1071,686 1032,740 1009,778 "
              "994,802! 1001,821 1021,844! 994,932 955,1009 932,1085! 1420,1085! 1420,290!")
# behind the collar's stand line (x ~1187..1215) the inside of the collar is darker still
COLLAR_BACK = path("1187,575! 1192,620 1187,660 1185,700 1187,740 1195,780 1200,820 1200,880 1202,940 1207,1000 "
                   "1215,1085! 1420,1085! 1420,560! 1240,560!")
# collar leaf: top corner (948,762), right corner (1021,844), point (782,1002); its face is in shade, a white sliver
# runs along its left edge from the point up to the top corner
LEAF = path("948,762! 978,790 1001,821 1021,844! 955,878 894,917 832,963 782,1002! 801,971 832,917 878,855 925,778!")
LEAF_LIGHT = path("948,762! 925,778 878,855 832,917 801,971 782,1002! 815,982 850,948 888,905 922,862 945,820 958,788")
# lit triangle of the shirt front under the collar's lower edge
UNDER_TRI = path("1021,844! 955,878 894,917 832,963 782,1002! 820,1030 860,1058 894,1085! 932,1085! 955,1009 994,932!")
# shade left of the collar leaf and under its point
SH_LOW = path("748,720! 771,780 771,850! 801,894 832,917! 801,971 782,1002! 820,1030 860,1058 894,1085! 745,1085! "
              "740,900 740,800!")
# soft blue fold shadows: (shape, colours top to bottom, opacity, blur)
FOLDS = [
    # the long S-shaped one down the back
    ("678,471! 671,563 652,655 636,732 632,778 644,825 663,871 682,917 702,978 717,1040 725,1085! 752,1085! 740,1009 "
     "728,963 717,917 698,871 678,825 667,778 663,732 671,655 682,563 686,471!", ["#daebf2", "#a3c1ce", "#9db7c4"], 0.95, 2.5),
    ("709,601! 708,671 713,740 717,825 721,901! 733,901! 730,825 727,740 723,671 722,601!", ["#c6d8e1", "#bcd0da"], 0.9, 2.5),
    # along the left contour
    ("563,671! 550,700 540,740 534,790 536,832! 546,800 556,760 566,720 575,690", ["#a6bfc9", "#a6bfc9"], 0.9, 2.5),
    ("525,794! 517,850 515,900 518,960 526,1020 532,1085! 556,1085! 548,1020 540,960 538,900 540,850 545,800",
     ["#9db6c1", "#8ba5b1"], 0.95, 3),
    ("602,721! 590,760 580,800 577,880 575,1000 576,1085! 610,1085! 607,1000 605,880 606,800 608,750",
     ["#aac1cc", "#a0b2b9"], 0.9, 3),
    ("467,952! 455,980 444,1010 432,1045 421,1085! 445,1085! 455,1045 464,1005 471,972", ["#9db2bb", "#95abb4"], 0.9, 2.5),
    # from the shoulder down to the collar
    ("1063,405! 1032,448 994,502 955,548 909,609 890,671 882,740 878,825 882,855! 895,830 908,770 918,700 930,640 "
     "950,590 985,540 1020,495 1050,450", ["#d3e0e8", "#b4c8d3"], 0.95, 3),
    ("1155,386! 1078,440 1017,502 994,540! 1032,509 1094,463 1140,413", ["#dbe7ee", "#dbe7ee"], 0.85, 4),
]
# ink lines (tapered): (points with widths, colour)
LINES = [
    ("755,309,0.5 736,348,2.5 713,394,3 690,444,3 682,463,2.5 679,500,2 678,548,1", "#7f8f98"),
    # shoulder seam running into the collar's top corner and down the leaf's left edge to its point
    ("1240,302,0.5 1202,348,2.5 1155,409,3 1117,463,3 1090,509,3 1071,548,3 1055,578,3 1036,609,3 1009,648,3 "
     "978,694,3 955,732,3 948,762,3 925,778,3 878,855,3 832,917,3 801,971,3 782,1002,2", "#61717b"),
    ("1021,844,2 955,878,3 894,917,3 832,963,3 782,1002,1", "#5d6e78"),
    # collar's upper edge, on down to the lower right
    ("948,762,1 978,790,3 1001,821,3 1021,844,3 1048,878,3 1080,930,3 1110,975,3 1140,1005,3 1160,1020,3 1162,1045,2.5 "
     "1155,1080,1", "#4f6069"),
    # the collar's stand line and a fold of the collar back
    ("1187,575,1 1192,620,2.5 1187,660,3 1185,700,3 1187,740,3 1195,780,3 1200,820,3 1200,880,3 1202,940,3 1207,1000,3 "
     "1215,1080,2", "#3b4b54"),
    ("1200,940,1 1230,980,3 1260,1020,3 1290,1060,3 1305,1080,2", "#33424a"),
    ("661,855,0.5 682,917,2.5 702,978,3 720,1030,2.5 740,1080,1", "#74858f"),
]


def draw_shirt(c):
    fill(c, SHIRT, shader=lin((0, 260), (0, 1060), ["#f8f9fc", "#f1f3f9", "#e6e9ee", "#d6dce1"], [0, 0.3, 0.6, 1.0]))
    with clip(c, SHIRT):
        for spec, cols, a, bl in FOLDS:
            P = path_pts(spec)
            y0, y1 = float(P[:, 1].min()), float(P[:, 1].max())
            fill(c, spec, shader=lin((0, y0), (0, y1), cols), a=a, blur=bl)
        # shade left of the collar: #93afb7 (755,900), #84a1ad (700,960), #80949e (760,1040)
        fill(c, SH_LOW, shader=lin((0, 720), (0, 1060), ["#a9c0ca", "#93afb7", "#84a1ad", "#80949e"], [0, 0.5, 0.75, 1.0]),
             blur=3.0)
        # the head's shadow: #a1bdc9 (1200,500), #8baab5 (1150,650), #7894a0 (1100,800), #5f7983 (1050,1000)
        fill(c, SH_BIG, shader=lin((0, 400), (0, 1040), ["#a8c2cd", "#8baab5", "#7894a0", "#5f7983"], [0, 0.4, 0.65, 1.0]),
             blur=6)
        fill(c, "1150,600! 1420,600! 1420,1090! 1150,1090!", shader=lin((1150, 0), (1290, 0), ["#5a6e7a00", "#5a6e7ab3"]),
             blur=18)
        fill(c, COLLAR_BACK, shader=lin((0, 640), (0, 1060), ["#51636c00", "#51636c", "#4d5b64", "#384247"],
                                        [0, 0.33, 0.6, 1.0]), blur=9)
        fill(c, UNDER_TRI, shader=lin((0, 860), (0, 1080), ["#bcc5ca", "#abb4b7"]), blur=1.0)
        fill(c, LEAF, shader=lin((800, 1000), (1010, 820), ["#9fb5c0", "#8ea8b6", "#86a2b1"]), blur=0.8)
        fill(c, LEAF_LIGHT, shader=lin((790, 1000), (950, 770), ["#d6dde2", "#c1cad1", "#b9c6ce"]), blur=1.0)
        for spec, colr in LINES:
            taper(c, spec, color=colr, blur=0.6)
    taper(c, SHIRT_OUT, color="#4b5a5d", blur=0.8)
