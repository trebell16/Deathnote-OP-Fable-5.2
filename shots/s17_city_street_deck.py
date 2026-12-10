"""Shot 17 street level, the elevated road and what lies under it (S x 165..880, y 695..1087): the deck as a band with a white kerb line, the colonnade of white piers in groups, the black curved facade with two rows of small lit windows, two white road lanes with a navy divider and a navy road in the black lower left."""
from dn import *
import skia

from .s17_city_street_kit import *

UNDER = path("165,822! 520,822 600,826 640,838 680,850 720,860 760,872 780,885 810,900 830,920 850,945 870,965 "
             "882,990 878,1010 864,1034 861,1087! 165,1087!")
DECK = path("165,785! 450,783 520,790 600,797 680,805 740,815 790,830! 800,892! 780,885 760,872 720,860 680,850 "
            "640,838 600,826 520,822! 165,822!")
DECK_SHADE = path("165,789! 440,789 454,797 440,806! 165,806!")          # the left part's surface, in shade
# colonnade: the navy band behind it and the piers (x0, x1), in groups
COL_BAND = path("296,832! 450,834 540,842 640,862! 640,918! 560,902 450,886 296,884!")
PIERS = [(302, 307), (320, 327), (332, 342), (345, 360), (387, 400), (402, 415), (417, 430), (432, 445), (462, 475),
         (478, 488), (492, 507), (510, 522), (533, 550), (553, 567), (570, 587), (602, 617), (620, 640)]
SLAB = path("200,834! 293,833! 294,880! 200,881!")
# two rows of lit windows on the curved facade: (x0, x1, y0, y1), read one by one
TICKS = [(657, 662, 883, 897), (667, 673, 882, 898), (680, 685, 887, 902), (689, 697, 888, 908), (713, 718, 898, 912),
         (722, 727, 902, 918), (733, 740, 904, 922), (744, 753, 908, 929), (761, 767, 922, 937), (772, 778, 930, 943),
         (785, 793, 939, 950), (799, 807, 950, 958), (818, 822, 957, 967), (835, 840, 973, 983), (855, 860, 990, 1007),
         (660, 667, 932, 943), (669, 676, 937, 947), (682, 687, 941, 955), (692, 698, 945, 958), (710, 717, 950, 967),
         (723, 731, 953, 973), (735, 742, 958, 977), (746, 754, 962, 982), (762, 767, 968, 987), (787, 793, 982, 1002),
         (801, 807, 988, 1013), (818, 823, 1000, 1020), (835, 840, 1013, 1037), (845, 852, 1023, 1045)]
# under the deck
NAVY = P("173,887! 293,887! 293,913! 173,913!", "296,886! 560,902! 560,918! 420,915! 296,912!",
         "507,948! 532,948! 532,984! 507,984!")
GREY = P("220,920! 270,920! 262,947! 222,947!")
ROAD_NAVY = "398,930 372,975 350,1020 330,1060 318,1090"                  # the road in shade, 22 wide
LANE_A = path("333,921! 371,921! 349,946 327,970 300,1003 280,1032 262,1058 240,1087! 215,1087! 243,1047 257,1033 "
              "260,1020 270,1003 283,987 307,957")
ROAD_W = "356,921 334,946 312,975 289,1008 268,1040 248,1070 236,1092"
DECK_SP = "165,804 300,804 450,802 520,805 600,811 660,822 720,841 770,864"   # spine of the elevated road
DECK_KERB_T = "165,787 300,786 450,784 520,790 600,797 680,805 740,815 790,830"
DECK_KERB_B = "165,820 300,820 450,819 520,818 620,823 687,840 747,860 785,884"
LANE_B = "378,930 352,962 332,990 312,1020 296,1048 285,1082"            # second lane, 12 wide
BAND_3 = "423,930 413,967 392,995 370,1027 352,1050 343,1090"            # white band right of the navy road, 22 wide
WHITE = P("165,1040! 200,1037 235,1033 262,1040 250,1060 240,1087! 165,1087!",          # pale ground, lower left
          "405,920! 436,918! 438,960! 425,972! 408,968!", "283,917! 303,917! 300,943! 286,940!",
          "568,940! 579,938! 580,1000 576,1012! 569,1000", "618,960! 632,958! 633,1000! 620,1003!")
CARS = P("303,975 318,968 333,975 332,992 318,1001 305,995", "270,1040 285,1033 293,1045 288,1062 275,1067 268,1055")
# the strip at the far left, above the deck
L_WHITE = P("165,696! 192,696! 192,712! 165,712!")
L_PALE = P("193,700! 250,698! 250,720! 193,722!", "207,753 257,755 257,773 207,773")
L_GREY = P("165,750! 180,750! 180,787! 165,787!")
A_BLOCKS = [(167, 598, 28, 14), (167, 620, 28, 14), (167, 643, 28, 14), (167, 663, 26, 10)]


def _pier_y(x):
    if x < 450:
        return 835.0 + (x - 300) * 0.02, 883.0
    if x < 540:
        return 838.0 + (x - 450) * 0.08, 883.0 + (x - 450) * 0.17
    return 845.0 + (x - 540) * 0.15, 898.0 + (x - 540) * 0.22


def draw_deck(c):
    fill(c, UNDER, BK)
    with clip(c, UNDER):
        fills(c, NAVY, DN, blur=2)
        fill(c, COL_BAND, DN)
        fills(c, GREY, MD, blur=1)
        # roads in the lower left
        ribbon(c, ROAD_NAVY, 22, DN, kerb=LT, kw=1.8, kerb_a=0.85, cars=(WH, (-5, 5), 36, 0.45, (8, 4)), key=201)
        stroke(c, path(BAND_3, closed=False), WH, 22, cap="butt")
        ribbon(c, ROAD_W, 46, WH, kerb=MD, kw=2.0, cars=(BK, (-16, 10), 38, 0.6, (12, 6)), key=202)
        stroke(c, path(side(ROAD_W, -6.0), closed=False), DN, 5, cap="butt")      # the continuous divider
        lane_dashes(c, ROAD_W, 10.0, MD, 1.6, 9, 11)
        fills(c, WHITE, WH)
        dots(c, [(422, 928, 3, 4, 0)], BK)
        mottle(c, WHITE[0], LT, 31, keep=0.3, f=0.04)
        # colonnade
        fill(c, SLAB, WH)
        mottle(c, SLAB, LT, 32, keep=0.3, f=0.05)
        for x0, x1 in PIERS:
            ya, yb = _pier_y(x0)
            fill(c, rect(x0, ya, x1 - x0, yb - ya, 1.5), WH)
        # the curved facade's lit windows
        for k, (x0, x1, y0, y1) in enumerate(TICKS):
            fill(c, poly(f"{x0},{y0} {x1},{y0 + 2} {x1 + 1},{y1} {x0 + 1},{y1 - 2}"), LT if k % 3 else PL)
        speck(c, UNDER, 20, 3, PL, 0.9, 2.0, keep=0.35, nf=0.012)
    # the deck: pale surface, the left part in shade, white kerb lines
    fill(c, DECK, LT)
    with clip(c, DECK):
        fill(c, DECK_SHADE, MD)
        mottle(c, DECK, PL, 33, keep=0.12, f=0.04, fy=0.02)
        # lane dashes and car marks along the spine: pale on the shaded left part, dark on the sunlit right part
        with clip(c, rect(160, 780, 292, 60)):
            lane_dashes(c, DECK_SP, -8.0, WH, 1.8, 11, 12)
            car_marks(c, DECK_SP, (-13, -3), 203, WH, 34, 0.55, (9, 4))
        with clip(c, rect(452, 770, 400, 140)):
            lane_dashes(c, DECK_SP, 0.0, MD, 2.0, 11, 12)
            car_marks(c, DECK_SP, (-8, 8), 204, BK, 32, 0.55, (10, 5))
    lines(c, [DECK_KERB_T], WH, 3)                                   # two continuous kerb lines
    lines(c, [DECK_KERB_B], WH, 3.5)
    lines(c, ["165,824 300,824 440,825"], BK, 3)
    # far-left strip above the deck (tower A's foot)
    fills(c, L_WHITE, WH)
    fills(c, L_PALE, PL)
    fills(c, L_GREY, MD)
    for x, y, w, h in A_BLOCKS:
        fill(c, rect(x, y, w, h, 2), BK)
