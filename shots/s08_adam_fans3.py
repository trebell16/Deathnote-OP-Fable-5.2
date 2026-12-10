"""side the old fan was a field of thin generated strips ("straw") with white curved ghost shapes at its ends, thin near-black ink, and the boughs were many thin black spiky twigs. The painting has WIDE planks in groups, each group ending in its own stepped ragged end, dark grey-brown lines 2.5..3.5 px wide with a brown shadow stripe under them, and few thick olive-grey boughs that hang from one long bough like claws. frame-454 pixels (expect 3..6 px of reading error). Colours are single picks (5 x 5 medians where lines are close) with the shot's vignette formula divided out; the point is noted beside each. Left of x ~900 three plank edges meet in one point when continued (1786, 70): the plank groups run on into the body along rays towards it (ray()). Inside the body the edges are flatter than that, so every long line there is typed on its own. Layers: BODY (the wood right of the ragged ends) -> washes by row -> plank groups (typed polygons, every point a corner: boards are straight) -> lines left of the body -> lines inside the body, each with a soft brown shadow stripe under it -> short grain dashes (seeded places, direction of the nearest typed line)."""
import math

from dn import *
import numpy as np
import skia

from .s08_adam_base import *
from .s08_adam_wc import pencil

F4 = 454
K4 = dict(F=F4)
VP = (1786.0, 70.0)
INK3 = "#6a4638"                 # darkest line pixels read #744c4a .. #4e3223; the lines are soft, so a mid value
INK_G = "#4c3c3e"                 # outlines of the pale plank groups (800,342 = #755e5f; 840,66 = #744c4a)
SHADE_G = "#9a7c72"               # the soft shade under a plank edge in the pale groups (700,345 = #967e78)
INK3_PALE = "#8f8090"            # the lilac-grey outlines of the pale planks
LIGHT3 = "#f8e0a4"                # the lit face of a gold plank (1000,330 = #d1ad84 is the mid tone; lights read paler)
LINE_W, LINE_A, LINE_BLUR = 0.72, 0.85, 0.7     # tuned on the line-contrast map of frames 360 / 454 (maps.py)
SHADOW3 = "#8a6248"              # the brown stripe under a plank edge (840,270 = #8a684e; 1000,360 = #9b7c64)


def ray(x0, y0, x1):
    """y at x1 of the line from (x0, y0) towards VP."""
    return y0 + (VP[1] - y0) * (x1 - x0) / (VP[0] - x0)


def _corners(spec):
    return " ".join(t if t.endswith("!") else t + "!" for t in spec.split())


# ----------------------------------------------------------------------------- the body of the fan
BODY = ("900,-30! 900,296! 893,297! 868,320! 884,338! 884,392! 922,384! 937,378! 949,378! 958,393! 999,394! 990,397! 1000,400! 978,455! 987,466! 981,475! "
        "978,481! 1005,478! 1034,466! 1040,472! 1052,469! 1088,472! 1104,478! 1110,494! 1160,500! 1250,495! 1350,480! "
        "1450,470! 1700,470! 1700,-30!")
# colour along the planks, five picks on the rows y 285 / 320: 900 / 1050 / 1200 / 1300 / 1400
BODY_COLS = ["#d6b591", "#c8aa85", "#a57d67", "#8a6259", "#473b48"]
BODY_POS = [0.0, 0.3, 0.6, 0.8, 1.0]
BODY_X = (900.0, 1400.0)
XJ, XE = 910.0, 1010.0           # the plank groups are typed up to XJ and run on to XE along their rays, fading out

# plank groups left of the body.
# (upper edge left -> right, lower edge right -> left, colours along x, x of the first colour, runs on into the body)
GROUPS = (
    # G0, the dark band along the top (700,12 / 840,25 / 900,30); G0b the pale wedge under it
    ("540,-30 910,-30", "910,56 882,56 882,46 816,44 771,44 762,27 740,25 680,22 640,22 600,20 560,18 540,14",
     ["#8f84a0", "#895f63", "#9b5b4e", "#b36e5c"], 540.0, True),
    ("773,47 816,47 880,49", "880,58 850,60 821,62 800,58", ["#b39aa2", "#ad9090"], 773.0, False),
    # G1a (850,75), G1b the darker plank under it (840,86 / 860,94)
    ("818,66 850,65 880,63 910,61", "910,75 880,78 820,80 796,83", ["#b08a78", "#a67c6c"], 800.0, True),
    ("796,84 820,82 880,79 910,75", "910,97 880,97 800,97 760,98 740,98", ["#b08878", "#a2715f"], 740.0, True),
    # G2, the long pink plank (520,133 / 600,130 / 700,128 / 820,120 / 930,160)
    ("504,121 560,120 600,118 642,115 680,108 720,102 740,99 800,98 880,98 910,97",
     "910,165 880,165 840,168 800,168 782,162 762,150 752,156 720,159 680,158 670,147 640,142 600,141 536,144 "
     "488,147 462,149 462,146 480,130", ["#dcd2d5", "#c8afac", "#cba9a0", "#c4ac9e", "#b8a195"], 470.0, True),
    # G2b, the pale plank between G2 and G3 (900,180)
    ("782,163 800,168 840,167 880,165 910,165", "910,196 880,200 864,206 840,210 800,214 780,219 772,200 774,180",
     ["#e9e3e6", "#e4dadc", "#d9c8c4"], 772.0, True),
    # G3 (840,215)
    ("780,219 800,214 840,210 864,206 880,200 910,196", "910,221 880,222 840,223 792,225", ["#c5adac", "#c9b0a6"],
     780.0, True),
    # G4 (600,290 / 760,262 / 840,250 / 950,240)
    ("612,277 628,266 680,260 720,256 752,250 780,246 816,240 840,232 880,229 910,221",
     "910,274 880,276 800,282 728,292 720,286 680,287 600,292 520,297 440,300 440,297 536,285 600,281 612,280",
     ["#e4dde2", "#e0d6d9", "#dccacb", "#cdae9e", "#c6ac8f"], 440.0, True),
    # G4b, the darker plank between G4 and G5
    ("728,293 800,283 880,277 910,275", "910,296 893,297 864,303 805,311 758,315 752,319 736,318 730,304",
     ["#cdb6aa", "#c9ad9c", "#c4a58c"], 728.0, True),
    # G5a, the wide plank with the tip at 676,347 (760,335 / 820,325); G5b the thin pale plank under it
    ("676,347 690,330 702,322 726,319 724,300 736,318 752,319 758,315 805,311 864,303 893,297 910,296",
     "910,316 866,321 816,331 740,340 699,349 664,357", ["#cdb9b4", "#d7c5be", "#d8cbc3", "#e0b8a4"], 664.0, True),
    ("652,369 664,357 699,349 740,340 816,331 866,321 884,330", "884,338 861,330 816,338 758,348 699,360",
     ["#e6dcdc", "#e2d4d2", "#dcc8c0"], 652.0, False),
    # G6, the pale lilac plank with the notch and the hook (800,375 / 850,365 / 900,360)
    ("743,372 772,369 816,361 846,352 864,346 884,340 905,338", "912,352 900,366 916,380 893,393 864,403 846,409 828,411 822,408 "
     "831,402 837,390 834,386 805,390 778,384 752,380 743,375", ["#c0a09c", "#d2b8b6", "#d4bdb4", "#d3b59d"], 743.0, False),
    # G7, the long group above the apple: four planks, stepped at the lower left (700,515 / 760,500 / 840,470)
    ("636,542 642,528 664,516 696,504 740,486 800,466 846,449 890,433 934,419 993,402 1052,384",
     "1052,469 1040,472 1034,466 1005,478 978,481 981,475 987,466 978,455 934,471 875,493 828,508 822,514 793,512 "
     "780,518 763,506 740,516 700,530 660,542 636,551", ["#e2cfc8", "#dcbfa8", "#d8b08a", "#dabdb4", "#d6b5aa"], 636.0, False),
    # its pale top plank (760,500 = #e6d1cd)
    ("636,542 642,528 664,516 696,504 740,486 800,466 846,449 890,433 934,419 993,402", "981,413 934,428 875,449 "
     "787,481 684,522", ["#efe6e6", "#ecdcd9", "#e8d6d0"], 636.0, False),
    # the loose splinter at the lower left
    ("500,586 540,572 576,556", "580,561 544,578 504,592", ["#d8c0c4", "#d2b4b4"], 500.0, False),
)


def _group(c, upper, lower, cols, x0, runs_on):
    up, lo = upper.split(), lower.split()
    if runs_on:
        yu, yl = float(up[-1].split(",")[1]), float(lo[0].split(",")[1])
        up = up + ["%g,%.1f" % (XE, ray(XJ, yu, XE))]
        lo = ["%g,%.1f" % (XE, ray(XJ, yl, XE))] + lo
        stops = [col(k) for k in cols] + [col(cols[-1], 0.0)]
        n = len(cols)
        pos = [i / (n - 1.0) * (XJ - x0) / (XE - x0) for i in range(n)] + [1.0]
        xr = (x0, XE)
    else:
        xs = [float(p.split(",")[0]) for p in up + lo]
        stops, pos, xr = [col(k) for k in cols], None, (x0, max(xs))
    (gx0, _), (gx1, _) = A(xr[0], 0, F4), A(xr[1], 0, F4)
    fill(c, P(_corners(" ".join(up + lo)), F4), shader=lin((gx0, 0), (gx1, 0), stops, pos), blur=0.8)


# ----------------------------------------------------------------------------- lines left of the body
# (points, width, alpha[, colour])
INK_LINES = (
    ("540,14 600,20 680,22 740,25 762,27 771,44 816,44 882,46 882,56 910,56", 2.6, 0.5),      # under the top band
    ("818,68 850,66 880,64 910,61", 2.8, 0.85), ("796,84 820,81 880,78 910,75", 2.8, 0.85),
    ("740,97 760,94 800,91 880,89 910,88", 2.2, 0.65),
    ("642,116 680,108 720,102 740,100 760,105 880,105 910,106", 2.4, 0.8),
    ("600,120 640,119 688,117 800,115 910,118", 2.4, 0.6), ("504,121 560,120 580,118 600,119", 2.0, 0.35),
    ("300,146 340,147 376,149 440,151 462,149", 2.6, 0.35), ("376,149 400,150 440,151 462,149", 2.2, 0.45),
    ("464,128 468,137 472,145", 2.4, 0.6),
    ("462,149 488,147 536,144 600,141 640,142 670,147 680,153 720,150 760,148", 2.8, 0.6),
    ("670,138 760,134 880,130 910,132", 2.4, 0.8),
    ("680,158 720,159 752,156 760,149 784,144 880,140 910,142", 2.6, 0.85),
    ("782,162 800,168 840,167 880,164 910,163", 2.6, 0.85),
    ("780,219 800,214 840,210 864,206 880,200 910,194", 2.4, 0.8), ("792,224 840,220 880,218 910,217", 2.2, 0.75),
    ("612,277 628,266 680,260 720,256 752,250 780,246 816,240 840,232 880,229 910,225", 2.6, 0.7),
    ("632,265 720,262 800,256 880,250 910,244", 2.0, 0.5),
    ("536,286 600,282 680,276 800,267 880,262 910,259", 2.4, 0.55),
    ("440,299 520,296 600,291 680,286 720,285 728,293", 2.4, 0.55), ("720,290 800,282 880,276 910,271", 2.6, 0.85),
    ("392,312 440,313 488,314", 2.6, 0.3),
    # G5: tip and top edge, the step tick, the top edge further right, the two long lower lines, the knot
    ("664,357 676,347 690,330 702,322 726,319", 2.6, 0.85), ("724,300 730,310 736,318", 2.6, 0.85),
    ("736,318 752,319 758,315 805,311 864,303 893,297", 2.6, 0.85),
    ("658,358 699,349 740,339 816,331 861,322", 2.4, 0.8), ("652,369 699,359 758,347 816,337 861,328 866,321", 2.8, 0.9),
    ("861,321 872,323 880,334 868,337", 2.6, 0.85),
    # G6: top edge; lower edge with the notch, on to the hook
    ("743,372 772,369 816,361 846,352 864,346 884,340", 2.6, 0.85),
    ("743,375 752,380 778,384 805,390 834,386 837,390 831,402 822,408 828,411 846,409 864,403 893,393 922,384 "
     "937,378 949,378 958,393 993,390 999,394 990,396 960,393", 2.8, 0.9),
    # the pale planks between G6 and G7 (lilac-grey outlines)
    ("890,428 905,425 934,416 964,408 981,402", 3.2, 0.5, INK3_PALE), ("890,431 899,437 911,438", 2.4, 0.5, INK3_PALE),
    # G7: top edge, three inner edges, the lowest edge with the stepped ends, the lower left end
    ("636,542 642,528 664,516 696,504 740,486 800,466 846,449 890,433 934,419 993,402 1052,384", 2.8, 0.9),
    ("684,522 787,481 875,449 934,428 981,413", 2.4, 0.8), ("763,502 846,472 934,440 993,419 1052,402", 2.6, 0.85),
    ("793,508 875,478 934,458 978,443", 2.4, 0.8),
    ("828,508 875,493 934,471 978,455 987,466 981,475 978,481 1005,478 1034,466 1040,472 1052,469 1088,472 1104,478",
     2.8, 0.9),
    ("636,551 660,540 700,528 740,516 763,506 780,518 793,512 822,514 828,508", 2.4, 0.8),
    ("500,586 540,572 576,556", 2.4, 0.65), ("504,592 544,578 580,561", 2.0, 0.55),
)

# lines that are outlines on paper (no plank under them): no shadow stripe / lit face
FLAT_LINES = (0, 6, 7, 8, 21)

# ----------------------------------------------------------------------------- lines inside the body (typed)
# (points, width, alpha)
BODY_LINES = (
    ("910,61 974,62 1067,59 1180,56 1300,60", 3.4, 0.6), ("910,75 958,73 999,70", 2.4, 0.75),
    ("790,12 900,14 1000,16 1100,12 1200,14 1300,12", 2.6, 0.5), ("800,28 900,30 1040,32 1180,28 1300,30", 3.0, 0.5),
    ("900,44 1000,46 1120,42 1240,44", 2.4, 0.45),
    ("910,88 942,90 983,87 1040,92 1100,100", 2.6, 0.8), ("910,106 927,110 974,107 1030,110 1090,112", 2.6, 0.8),
    ("910,118 974,123 1055,121 1099,128", 2.4, 0.8), ("910,132 974,135 1080,131", 2.4, 0.75),
    ("910,142 958,145 1024,143 1080,146", 2.2, 0.7),
    ("910,163 942,163 958,174 999,178 1030,170 1080,163", 2.4, 0.75), ("910,194 958,190 961,182", 2.2, 0.7),
    ("910,217 960,212 1020,204", 2.2, 0.6),
    ("910,204 942,202 1005,196 1055,190 1120,186", 2.4, 0.75), ("910,226 958,223 1030,213 1100,206", 2.6, 0.8),
    ("910,244 974,240 1049,231 1086,224 1150,214", 2.4, 0.75), ("910,259 974,252 1055,243 1130,232", 2.6, 0.8),
    ("910,271 958,266 1036,256 1086,249 1160,238", 2.4, 0.75), ("911,287 1005,274 1080,265 1160,252", 2.6, 0.8),
    ("893,311 934,305 1022,291 1100,272", 1.7, 0.65), ("899,321 964,313 1028,303 1114,282 1161,270", 1.9, 0.70),
    ("896,334 964,324 1031,313 1082,304 1151,282", 1.7, 0.65), ("899,343 964,334 1031,321 1100,300 1160,282", 1.9, 0.70),
    ("905,353 993,337 1060,320 1130,298", 1.7, 0.65), ("916,360 1008,344 1098,317 1208,282", 2.1, 0.75),
    ("934,369 1031,349 1100,330 1170,308", 1.7, 0.65), ("960,375 1031,358 1067,352 1145,329 1220,304", 1.9, 0.70),
    ("1002,378 1058,365 1145,343 1239,314 1301,292", 1.9, 0.70), ("1005,391 1064,375 1130,355 1200,333", 1.7, 0.65),
    ("1008,403 1066,387 1145,364 1220,339 1301,311", 2.8, 0.85), ("993,416 1072,396 1140,376 1210,354", 2.4, 0.75),
    ("1005,428 1075,408 1154,386 1239,357 1320,329", 2.6, 0.8), ("1022,443 1078,424 1176,401 1270,370 1332,348", 2.6, 0.8),
    ("1114,454 1207,423 1301,392 1364,373", 2.6, 0.8), ("1145,476 1239,445 1332,414 1392,395", 2.6, 0.8),
    ("1214,495 1301,464 1364,442 1395,429", 2.4, 0.75),
    # the red part between the boughs: the same edges run on, fainter
    ("1100,186 1180,176 1260,170", 2.2, 0.4), ("1150,214 1230,200 1300,190", 2.2, 0.4),
    ("1160,238 1240,224 1310,212", 2.2, 0.4), ("1160,252 1250,236 1320,222", 2.2, 0.4),
    ("1100,100 1180,96 1260,98", 2.2, 0.35), ("1099,128 1160,140 1240,150", 2.0, 0.3),
)
# bands between the edges that stand out in tone: (four corner points, colour, alpha)
BANDS3 = (
    ("910,144 1024,144 1030,170 999,177 958,173 942,163 910,163", "#e0d0cc", 0.4),          # pale (900,180)
    ("910,164 942,164 958,175 961,183 958,190 910,194", "#e6dadb", 0.5),
    ("910,227 1030,214 1100,207 1150,215 1049,232 974,241 910,243", "#d9b688", 0.5),         # gold (950,240)
    ("910,271 1036,257 1160,239 1160,252 1005,274 911,287", "#dab98c", 0.5),
    ("899,322 1028,304 1114,283 1151,283 1031,313 896,334", "#d2ac80", 0.4),                 # gold (1000,320)
    ("916,361 1008,345 1098,318 1100,330 1031,349 934,369", "#d8b488", 0.4),
    ("910,64 999,70 958,73 910,74", "#c98f72", 0.5), ("905,122 1055,122 1080,131 905,134", "#b88e78", 0.4),
    ("1008,404 1145,365 1154,386 1075,408 1005,428", "#dcbc9c", 0.4),                        # (1100,400)
    # dark planks (950,72 = #7c5445; 1000,72 = #6d432d; 1050,110 = #5a4436)
    ("910,60 974,63 1067,60 1067,69 999,71 910,66", "#6d432d", 0.55), ("910,80 983,82 1040,86 1040,92 983,88 910,88", "#7c5445", 0.5),
    ("905,113 974,115 1055,113 1099,121 1055,122 974,123 905,121", "#5a4436", 0.45),
    ("910,196 1005,190 1055,186 1055,190 1005,196 910,204", "#9b7c64", 0.4),
    ("910,250 1055,236 1130,226 1130,232 1055,243 910,258", "#a2805f", 0.4),
)

WARM3, WARM3_A = "#fff0d8", 0.2
FAN_SOFT = 0.4                   # extra softness of the fan (art px); the art cache adds 0.32 to everything

# ----------------------------------------------------------------------------- the dead boughs
# (points with widths "x,y,w"): few, thick, hanging like claws from one long bough
BOUGHS = (
    "1012,84,7 1040,98,8 1080,112,9 1100,123,10 1130,125,9 1180,122,7 1200,121,7 1240,119,5 1300,130,6 1330,122,5",
    "1012,84,7 985,90,7 960,100,6 930,112,5 912,125,4 903,140,3.5 900,160,2",
    "1200,124,9 1185,140,10 1170,160,10 1150,180,9 1130,195,9 1105,205,9 1090,212,9 1080,225,8 1072,250,8 1076,275,7 "
    "1085,292,6 1090,310,5 1110,335,4 1125,345,2",
    "1090,212,6 1104,218,5 1115,228,4 1108,242,3",
    "1300,130,9 1290,142,9 1270,165,9 1245,180,9 1225,190,8 1205,200,8 1180,215,8 1165,235,8 1160,260,7 1162,290,7 "
    "1155,320,7 1160,350,6 1172,364,3",
    "1302,136,7 1310,160,7 1290,200,7 1262,215,7 1250,240,6 1255,280,6 1250,330,4", "1262,262,5 1290,255,4",
    "1100,126,6 1090,140,6 1060,160,5 1030,175,4.5 1000,185,3",
    "1065,165,5 1040,180,5 1010,195,4.5 985,215,4 972,235,3.5 966,262,2", "1010,160,3.5 1000,170,3 990,185,2.5 985,192,1.5",
    "1068,165,5 1058,190,4.5 1050,220,4.5 1048,240,4.5 1052,265,5 1058,285,6 1052,320,6.5 1043,360,6.5 1046,390,6 "
    "1052,418,3",
    "1150,430,3.5 1160,470,3.5 1175,492,2", "1178,440,3 1165,465,3 1150,492,2", "1280,280,5 1290,300,3",
    "1130,195,5 1112,198,4 1096,196,3 1080,200,2", "1245,180,5 1235,200,4 1222,224,3 1218,250,2",
    "1170,160,4 1150,162,3 1132,170,2", "1060,160,4 1046,158,3 1030,162,2", "1205,200,4 1196,222,3 1200,246,2",
    "1270,165,4 1284,180,3 1300,186,2", "960,100,4 950,114,3 944,130,2", "1040,98,4 1030,110,3 1016,116,2",
)


def _ink(c, spec, w, color, a, seed, w0=0.55, w1=0.4, peak=0.3, blur=None):
    """One continuous ink line (frame-454 points): the width swells and thins slowly (seeded), the line wanders by
    under a pixel; a faint wide copy under it like the kit's lines."""
    P_, C, E = K(_corners(spec), F4)
    if len(P_) < 2:
        return
    xy, _ = spline_xy((P_, C, E), step=2.0)
    rg = rng_for("s08uf3ink", seed)
    seg = np.hypot(*np.diff(xy, axis=0).T)
    s = np.concatenate([[0.0], np.cumsum(seg)])
    n = int(s[-1] / 34.0) + 3
    swell = np.interp(s / 34.0, np.arange(n, dtype=float), rg.uniform(0.6, 1.45, n))
    off = np.interp(s / 26.0, np.arange(int(s[-1] / 26.0) + 3, dtype=float), rg.uniform(-0.8, 0.8, int(s[-1] / 26.0) + 3))
    d = np.gradient(xy, axis=0)
    ll = np.hypot(d[:, 0], d[:, 1]) + 1e-9
    fade = np.minimum(1.0, np.minimum(s, s[-1] - s) / 6.0)
    xy = xy + np.stack([-d[:, 1] / ll, d[:, 0] / ll], 1) * (off * fade)[:, None]
    wid = wprofile(xy, LW * w * LINE_W, w0, w1, peak) * swell
    p = skia.Path()
    ribbon(p, xy, wid)
    c.drawPath(p, paint(color, a * 0.3, None, None, 2.0))
    c.drawPath(p, paint(color, a * LINE_A, None, None, LINE_BLUR if blur is None else blur))


def _body_line(c, i, spec, w, a, light=0.0):
    P_, C, E = K(_corners(spec), F4)
    # the brown shadow stripe under the edge
    xy, _ = spline_xy((P_, C, E), step=3.0)
    d = np.gradient(xy, axis=0)
    ll = np.hypot(d[:, 0], d[:, 1]) + 1e-9
    below = xy + np.stack([-d[:, 1] / ll, d[:, 0] / ll], 1) * 3.6
    p = skia.Path()
    ribbon(p, below, wprofile(below, 7.5, 0.0, 0.2, 0.35))
    c.drawPath(p, paint(SHADOW3, 0.16 * a, None, None, 1.6))
    if light > 0:
        # the lit upper face of the plank under this edge's neighbour: a pale stripe above the line
        above = xy - np.stack([-d[:, 1] / ll, d[:, 0] / ll], 1) * 4.2
        p = skia.Path()
        ribbon(p, above, wprofile(above, 5.0, 0.0, 0.1, 0.45))
        c.drawPath(p, paint(LIGHT3, light * a, None, None, 1.8))
    _ink(c, spec, w, INK3, a, ("uf3b", i), w0=0.35, w1=0.25, peak=0.3)


def upper_fan3(c):
    with layer(c, blur=FAN_SOFT):
        _upper_fan3(c)
        with clip(c, P(BODY, F4)):
            with layer(c, blend="mul"):
                c.drawPaint(paint("#ffffff"))
                c.drawPaint(paint(WARM3, WARM3_A))


def _upper_fan3(c):
    body = P(BODY, F4)
    (bx0, _), (bx1, _) = A(BODY_X[0], 0, F4), A(BODY_X[1], 0, F4)
    fill(c, body, shader=lin((bx0, 0), (bx1, 0), [col(BODY_COLS[0], 0.0)] + [col(k) for k in BODY_COLS],
                             [0.0, 0.12] + BODY_POS[1:]), blur=0.6)
    with clip(c, P("860,298! 1700,298! 1700,500! 860,500!", F4)):
        fill(c, body, shader=lin((bx0, 0), (bx1, 0), BODY_COLS, BODY_POS), blur=0.6)
    with clip(c, body):
        # rows of the body by tone (5 x 5 medians along y 30 / 72 / 110 / 150 / 180 / 240 / 360 / 440, x 900..1400):
        # the dark red-brown band along the top, the red-brown rows under it, the rose-red part between the boughs,
        # the darkness towards Ryuk, the pale pink rows above the arm
        wash(c, "880,-40 1700,-40 1700,56 1400,58 1200,56 1040,54 880,50", "#7a4838", a=0.92, blur=8, **K4)
        wash(c, "880,18 1100,16 1300,20 1300,30 1100,26 880,28", "#b36e5c", a=0.35, blur=5, **K4)
        wash(c, "880,56 1700,56 1700,130 1300,134 1100,128 880,120", "#8a5849", a=0.6, blur=12, **K4)
        wash(c, "880,60 1010,62 1040,120 1030,168 880,168", "#c4a595", a=0.55, blur=16, **K4)       # as the groups
        wash(c, "880,196 1000,190 1010,300 880,300", "#c6ac8f", a=0.4, blur=16, **K4)
        wash(c, "1080,96 1340,96 1350,200 1240,214 1140,200 1080,170", "#7d4643", a=0.6, blur=22, **K4)
        wash(c, "1200,130 1300,136 1300,200 1220,210", "#743b3e", a=0.5, blur=14, **K4)
        wash(c, "1090,-40 1360,-40 1360,215 1230,225 1120,190 1090,120", "#4a2a26", a=0.42, blur=30, **K4)
        wash(c, "1000,140 1060,150 1050,200 990,190", "#9b887c", a=0.35, blur=14, **K4)
        wash(c, "1300,56 1700,50 1700,300 1560,280 1440,230 1320,190", "#3a2828", a=0.8, blur=26, **K4)
        wash(c, "1300,-40 1700,-40 1700,60 1300,60", "#4b3335", a=0.8, blur=24, **K4)
        wash(c, "960,424 1180,404 1200,470 1100,500 960,470", "#dabdb4", a=0.75, blur=14, **K4)
        wash(c, "1200,380 1340,360 1420,420 1380,480 1220,490", "#c09487", a=0.45, blur=26, **K4)
        wash(c, "1260,280 1340,270 1340,340 1270,350", "#9c7273", a=0.4, blur=20, **K4)
        for j, (spec, col_, a_) in enumerate(BANDS3):
            fill(c, P(_corners(spec), F4), col_, a=a_ * (0.7 if j < 2 else 1.0), blur=7.0 if j < 2 else 1.6)
    for g in GROUPS:
        _group(c, *g)
    fill(c, P("861,321 872,319 884,330 884,338 868,337", F4), "#8a6a5a", a=0.8, blur=1.2)
    # shaded parts of single planks (700,345 = #967e78; 820,142 = #81645d; 840,270 = #8a684e; 840,485 = #946861)
    wash(c, "686,340 700,330 740,326 750,336 730,342 690,350", "#967e78", a=0.3, blur=4, **K4)
    wash(c, "690,150! 760,140! 910,132! 910,140! 780,146! 700,156!", "#81645d", a=0.45, blur=3, **K4)
    wash(c, "740,270! 840,262! 910,254! 910,262! 840,272! 740,280!", "#8a684e", a=0.4, blur=3, **K4)
    wash(c, "799,482! 870,458! 934,436! 934,444! 875,466! 805,490!", "#a87860", a=0.28, blur=3, **K4)
    wash(c, "846,476! 934,446! 993,424! 993,432! 934,456! 850,484!", "#b48468", a=0.22, blur=3, **K4)
    # the lines left of the body, then the body's own lines with their shadow stripes
    for i, ln_ in enumerate(INK_LINES):
        spec, w, a = ln_[:3]
        if len(ln_) == 3 and i not in FLAT_LINES:
            P_, C, E = K(_corners(spec), F4)
            xy, _ = spline_xy((P_, C, E), step=3.0)
            d = np.gradient(xy, axis=0)
            ll = np.hypot(d[:, 0], d[:, 1]) + 1e-9
            below = xy + np.stack([-d[:, 1] / ll, d[:, 0] / ll], 1) * 3.0
            p = skia.Path()
            ribbon(p, below, wprofile(below, 6.5, 0.3, 0.3, 0.5))
            c.drawPath(p, paint(SHADE_G, 0.34 * a, None, None, 1.8))
        _ink(c, spec, w * 1.15, ln_[3] if len(ln_) > 3 else INK_G, min(1.0, a * 1.25), ("uf3", i), blur=0.45)
    with clip(c, body):
        for i, (spec, w, a) in enumerate(BODY_LINES):
            _body_line(c, i, spec, w, a, light=0.28 if 13 <= i <= 35 else 0.0)
        # grain: short thin dashes beside the typed edges (seeded places along them, the edge's own direction)
        rg = rng_for("s08uf3grain")
        for i, (spec, w, a) in enumerate(BODY_LINES[:32]):
            P_, C, E = K(_corners(spec), F4)
            xy, _ = spline_xy((P_, C, E), step=3.0)
            for _ in range(5):
                j = rg.randint(2, max(3, len(xy) - 12))
                seg = xy[j:j + rg.randint(8, 24)] + np.array([0.0, rg.uniform(4.0, 11.0)])
                if len(seg) > 3:
                    pencil(c, seg, rg.uniform(0.9, 1.5), INK3, a=rg.uniform(0.25, 0.5), w0=0.2, w1=0.2,
                           seed=("uf3g", i, j), blur=0.5)


def vines3(c):
    for i, spec in enumerate(BOUGHS):
        P_, C, E = K(spec, F4)
        xy, u = spline_xy((P_, C, E), step=2.0)
        rg = rng_for("s08bough3", i)
        seg = np.hypot(*np.diff(xy, axis=0).T)
        s = np.concatenate([[0.0], np.cumsum(seg)])
        n = int(s[-1] / 22.0) + 3
        knob = np.interp(s / 22.0, np.arange(n, dtype=float), rg.uniform(0.72, 1.35, n))
        wid = np.interp(u, np.arange(len(E), dtype=float), E) * 1.05 * knob
        for k_, col_, a_, bl in ((1.35, "#2a2020", 0.3, 2.2), (1.0, "#33282a", 0.92, 0.5), (0.6, "#5e5244", 0.85, 0.9)):
            p = skia.Path()
            ribbon(p, xy, wid * k_)
            c.drawPath(p, paint(col_, a_, None, None, bl))
        # a pale light along the upper side of the thick part
        d = np.gradient(xy, axis=0)
        ll = np.hypot(d[:, 0], d[:, 1]) + 1e-9
        up = xy + np.stack([d[:, 1] / ll, -d[:, 0] / ll], 1) * (wid * 0.16)[:, None]
        p = skia.Path()
        ribbon(p, up, wid * 0.2)
        c.drawPath(p, paint("#7c7464", 0.4, None, None, 0.8))


INK_L = "#4c2616"
LF_BASE = ("1100,612! 1150,566! 1300,530! 1460,540! 1450,760! 1400,880! 1340,900! 1280,850! 1200,810! 1130,790! "
           "1090,720! 1080,650!")
# (centre line with widths, colours free end -> far end, number of inner lines)
LPLANKS = (
    ("868,718,11 950,668,13 1045,612,14 1100,580,14", ["#dbbabd", "#d7aba3", "#cf9f96"], 0),                       # P1
    ("1016,656,12 1070,622,14 1130,584,14 1170,560,14", ["#c3a9b2", "#cd9b9a", "#c58679"], 0),                     # P3
    ("961,733,12 1040,684,13 1120,634,13 1200,586,13 1260,550,13", ["#e6d2c4", "#d8b49c", "#c58679"], 0),           # P2 upper
    ("949,760,12 1030,712,13 1068,688,13 1130,650,13 1200,606,13 1270,562,13", ["#dcb48c", "#a57a5c", "#6d3a28",
                                                                               "#8a5040"], 0),                    # P2 lower
    ("1057,728,11 1120,684,12 1200,628,12 1290,566,12", ["#cea294", "#cf927a", "#b97e60"], 0),                      # P5
    ("1045,756,13 1120,704,13 1200,648,13 1300,580,13", ["#e0c4a8", "#d1a18a", "#9a6250"], 0),                      # P6
    ("982,822,15 1060,766,15 1140,706,15 1200,664,14 1320,584,14", ["#c4a7a0", "#c7aa9c", "#b88068", "#652f1c"], 1),  # P7
    ("1075,790,12 1140,740,13 1200,683,13 1330,596,13", ["#d8b08a", "#875944", "#6d463a"], 0),
    ("1060,818,12 1130,764,13 1200,702,13 1340,606,13", ["#e2c08c", "#cda37a", "#8f5951"], 0),
    ("1090,812,12 1150,766,13 1200,720,13 1350,612,13", ["#b98060", "#975a51", "#7a4840"], 0),
    ("1110,824,12 1170,774,13 1200,740,13 1360,628,13", ["#e0b880", "#b88d6b", "#8a5c48"], 0),
    ("1128,834,12 1200,762,13 1280,700,13 1370,640,13", ["#875944", "#512410", "#4a2a20"], 0),
    ("1063,931,12 1120,884,13 1190,826,13 1260,770,13 1340,706,13", ["#cfb09a", "#9a6f5c", "#875944"], 0),          # P11
    ("1107,1015,13 1150,975,14 1200,920,14 1235,878,14 1290,810,14 1350,740,14", ["#dcbcb1", "#b28c82", "#8f5951"], 0),  # P12
    ("1018,1052,5 1045,1022,6 1068,996,5", ["#b8a0a0", "#c4acac"], 0),
    ("1126,1078,20 1170,1022,22 1215,965,22 1255,905,22 1300,836,20 1360,760,18", ["#e0a99b", "#a06a5a", "#6a4a3a",
                                                                                   "#684038"], 2),                # P14
    ("1205,1080,26 1250,1010,28 1290,948,28 1330,880,26 1380,800,22 1420,730,18", ["#b17369", "#976757", "#724c41",
                                                                                   "#4d302b"], 2),                # P15
    ("1278,918,12 1305,884,13 1335,850,13 1370,804,12", ["#d6ab8c", "#e2b070", "#b88d6b"], 0),
    ("1330,1078,16 1360,1010,17 1392,940,17 1425,870,16 1450,800,14", ["#a8705c", "#8f6d5c", "#735034", "#684038"], 1),
    ("1392,1072,17 1420,1000,18 1450,930,18 1475,860,16", ["#9b654f", "#735034", "#5a3a30"], 1),
    ("1460,1066,15 1478,1000,16 1496,930,16 1510,870,14", ["#8a5444", "#603e3e", "#4a3430"], 0),
    ("1538,1042,14 1548,980,15 1556,920,15", ["#5a3a34", "#3c2824"], 0),
    ("1576,1072,13 1584,1010,14 1590,950,14", ["#4a302c", "#342420"], 0),
    ("1640,1060,14 1642,1000,15 1640,940,14", ["#453030", "#2c2020"], 0),
    # D, the long golden board that lies across the others: drawn last
    ("832,1046,22 900,994,25 980,934,26 1060,874,26 1130,822,26 1200,772,24 1300,700,22 1380,650,20",
     ["#dda187", "#e8bc96", "#cfa27a", "#d8b598", "#b88d6b"], 2),
)


def _ink_xy(c, xy, w, color, a, seed, w0=0.55, w1=0.4, peak=0.3, blur=0.5):
    """As _ink, for a centre line already in art coordinates; w in art px."""
    rg = rng_for("s08lf3ink", seed)
    seg = np.hypot(*np.diff(xy, axis=0).T)
    s = np.concatenate([[0.0], np.cumsum(seg)])
    n = int(s[-1] / 34.0) + 3
    swell = np.interp(s / 34.0, np.arange(n, dtype=float), rg.uniform(0.6, 1.45, n))
    wid = wprofile(xy, w, w0, w1, peak) * swell
    p = skia.Path()
    ribbon(p, xy, wid)
    c.drawPath(p, paint(color, a * 0.25, None, None, 1.6))
    c.drawPath(p, paint(color, a, None, None, blur))


def _plank(c, i, spec, cols, inner):
    P_, C, E = K(spec, F4)
    xy, u = spline_xy((P_, C, E), step=3.0)
    _plank_xy(c, i, xy, np.interp(u, np.arange(len(E), dtype=float), E), cols, inner)


def _plank_xy(c, i, xy, wid, cols, inner):
    d = np.gradient(xy, axis=0)
    ll = np.hypot(d[:, 0], d[:, 1]) + 1e-9
    nrm = np.stack([-d[:, 1] / ll, d[:, 0] / ll], 1)
    rg = rng_for("s08lf3", i)
    hw = wid[:, None] * 0.5
    up, lo = xy - nrm * hw, xy + nrm * hw                 # upper / lower long edge
    # the blunt free end: cut on a slant, with one splinter step (seeded amounts, a few px)
    ax = (xy[0] - xy[min(3, len(xy) - 1)])
    ax = ax / (np.hypot(*ax) + 1e-9)
    sk = rg.uniform(-3.0, 3.0)
    up[0] = up[0] + ax * sk
    lo[0] = lo[0] - ax * sk
    step = (up[0] + lo[0]) * 0.5 + ax * rg.uniform(-4.0, 3.0)
    outline = np.concatenate([up, lo[::-1], step[None, :]])
    path_ = poly(outline)
    # the dark gap under the board, then the board
    c.drawPath(poly(np.concatenate([lo + nrm * 2.2, lo[::-1]])), paint(INK_L, 0.45, None, None, 1.0))
    far = xy[min(len(xy) - 1, int(260.0 / 3.0))] if len(cols) == 3 else xy[-1]          # the far tone 260 px up the board
    c.drawPath(path_, paint(shader=lin(tuple(xy[0]), tuple(far), cols), blur=0.4))
    with clip(c, path_):
        # a soft shade along the lower edge and a pale light along the upper one (the board's relief)
        p = skia.Path()
        ribbon(p, lo - nrm * (wid[:, None] * 0.16), wid * 0.36)
        c.drawPath(p, paint("#6a3a2a", 0.22, None, None, 1.4))
        p = skia.Path()
        ribbon(p, up + nrm * (wid[:, None] * 0.2), wid * 0.26)
        c.drawPath(p, paint("#fff0d0", 0.22, None, None, 1.2))
        for j in range(inner):
            f_ = (j + 1.0) / (inner + 1.0) + rg.uniform(-0.08, 0.08)
            mid = up + (lo - up) * f_
            i0, i1 = int(rg.uniform(0.02, 0.12) * len(mid)), int(rg.uniform(0.7, 0.98) * len(mid))
            if i1 - i0 > 4:
                _ink_xy(c, mid[i0:i1], 1.7, INK_L, 0.7, ("lfi", i, j), w0=0.6, w1=0.2)
    _ink_xy(c, up, 2.1, INK_L, 0.8, ("lfu", i), w0=0.8, w1=0.5, peak=0.2)
    _ink_xy(c, lo, 2.5, INK_L, 0.85, ("lfl", i), w0=0.8, w1=0.5, peak=0.2)
    _ink_xy(c, np.array([up[0], step, lo[0]]), 2.1, INK_L, 0.85, ("lfe", i), w0=0.9, w1=0.9)


# The boards lie PACKED (first try: only the 25 typed boards = loose sticks on paper, far too sparse).  So the mass
# is a family of boards 13.5 px apart along a typed cross line, each following the direction field of the typed
# centre lines (Flow), each with a typed tone letter and a typed length back to its free end (+- a seeded quarter);
# the 25 typed boards are drawn over the family with their exact ends.
LF_CROSS3 = ((1075, 600), (1140, 690), (1210, 790), (1290, 880), (1380, 950), (1480, 990), (1600, 1010), (1680, 1010))
LF_PITCH = 13.5
LF_TONES = "pccdogcr" "godggorgd" "ggrorrdrr" "rgrrdrrd" "rrdrddrd" "dkdkkkkkk" "kkkkkk"
# (free end, middle, far end: the far third of every board sinks into the dark under the arm; k = the near-black
# boards at the right, 1550,900 = #382820, 1500,650 = #32302e)
LF_PAL = {"p": ["#dbbabd", "#d7aba3", "#c09088"], "c": ["#e6d2c4", "#d8b49c", "#c89a84"], "g": ["#e2bc8c", "#d0a878", "#c0946c"],
          "o": ["#cf927a", "#b97e60", "#b07464"], "r": ["#b17369", "#975a51", "#9a5c56"], "d": ["#8a5a4c", "#724c41", "#6a3c34"],
          "k": ["#8a6458", "#70493e", "#553630"]}
# length from the cross line back to the free end: (position along the cross line 0..1, px)
# (second reading: the long free boards are the 25 typed ones; the family between them ends short, and paper shows
# between the long boards: box 1150,900 was 44 levels too dark with the first lengths)
LF_BACK3 = ((0.0, 60), (0.05, 90), (0.10, 80), (0.143, 100), (0.19, 110), (0.24, 100), (0.27, 130), (0.30, 110),
            (0.33, 120), (0.36, 100), (0.40, 70), (0.45, 90), (0.50, 80), (0.56, 60), (0.60, 90), (0.67, 70),
            (0.74, 60), (0.82, 45), (0.87, 50), (1.0, 45))
LF_CLIP3 = "760,548! 1040,560! 1101,548 1150,540 1300,528 1500,528! 1760,528! 1760,1130! 760,1130!"
_FLOW_L3 = []


def _flow_l3():
    if not _FLOW_L3:
        sp = [" ".join(",".join(q.split(",")[:2]) for q in s.split()) for s, _, _ in LPLANKS]
        sp += ["1200,586 1260,550 1340,500", "1380,650 1460,590 1540,540", "1450,800 1500,700 1560,600",
               "1510,870 1550,760 1590,640", "1556,920 1590,800 1620,660", "1640,940 1650,800 1650,680"]
        _FLOW_L3.append(Flow(sp, F=F4))
    return _FLOW_L3[0]


def lower_fan3(c):
    flow = _flow_l3()
    pts_ = np.array([A(x, y, F4) for x, y in LF_CROSS3])
    seg = np.hypot(*np.diff(pts_, axis=0).T)
    cum = np.concatenate([[0.0], np.cumsum(seg)])
    n = int(cum[-1] / LF_PITCH)
    s = (np.arange(n) + 0.5) * LF_PITCH
    sx, sy = np.interp(s, cum, pts_[:, 0]), np.interp(s, cum, pts_[:, 1])
    step = 6.0
    nb, nf = 48, 70
    lines_ = flow.lines(sx, sy, nb, nf, step)
    rg = rng_for("s08lf3fam")
    back = np.interp(s / cum[-1], [k[0] for k in LF_BACK3], [k[1] for k in LF_BACK3]) * rg.uniform(0.7, 1.15, n)
    with clip(c, P(LF_CLIP3, F4)):
        for i in range(n):
            j0 = max(0, nb - int(back[i] / step))
            xy = lines_[i][j0:]
            tone_ = LF_TONES[i] if i < len(LF_TONES) else "d"
            _plank_xy(c, 100 + i, xy, np.full(len(xy), LF_PITCH), LF_PAL[tone_], 1 if rg.rand() < 0.3 else 0)
        for i, (spec, cols, inner) in enumerate(LPLANKS):
            _plank(c, i, spec, cols, inner)
    # the grey chip on the paper (1016,730)
    fill(c, P("1009,727! 1018,722! 1023,729! 1014,736!", F4), "#8a7a78", a=0.85, blur=0.6)
