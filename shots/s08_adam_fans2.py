"""and lower edge (blunt, stepped ends, an ink outline, a dark gap under each) and the gold / dark red-brown boards that alternate inside the mass. board is TWO typed points (the middle of its blunt lower-left end, a point further up the board), a typed width and"""
import math

from dn import *
import numpy as np
import skia

from .s08_adam_base import *
from .s08_adam_wc import pencil

F4 = 440
INKF = "#2e1c18"
# (end x, end y, far x, far y, width, colour, skew of the blunt end, fade: 1 = melts into the fan at the far end)
BOARDS = (
    (1109, 716, 1200, 650, 12, "#8a4c3c", 2, 1), (1160, 738, 1250, 668, 11, "#96543e", -2, 1),
    (1209, 866, 1290, 798, 12, "#8c4e40", 2, 1), (1225, 935, 1320, 850, 13, "#84483a", -3, 1),
    (1209, 1005, 1300, 918, 12, "#7c4438", 2, 1), (1180, 1060, 1290, 960, 12, "#8a5040", -2, 1),
    (1086, 812, 1200, 738, 10, "#dcb878", 2, 1), (1148, 835, 1240, 762, 10, "#d8b270", -2, 1),
    (1232, 828, 1290, 778, 9, "#d4aa68", 2, 1), (1286, 866, 1340, 818, 9, "#d0a468", 2, 1),
    (1010, 700, 1090, 645, 8, "#d8b494", -2, 1), (1040, 760, 1130, 694, 9, "#c8946c", 2, 1),
    (865, 724, 960, 662, 9, "#e2c0a8", 3, 1), (950, 765, 1060, 684, 11, "#dcb486", -3, 1),
    (983, 839, 1090, 760, 11, "#d8b088", 3, 1),
    (826, 1058, 1210, 714, 13, "#d8a878", 0, 1), (848, 1062, 1036, 902, 11, "#dcb87c", 0, 0),
    (1036, 890, 1215, 735, 9, "#d8b07c", -2, 1),
    (1071, 951, 1150, 884, 11, "#d8a060", 3, 1), (1148, 989, 1230, 910, 10, "#a87058", -2, 1),
    (1117, 1037, 1215, 935, 9, "#9a6050", 2, 1), (1025, 1070, 1072, 1018, 7, "#b08070", 2, 0),
)


def board(c, x0, y0, x1, y1, w, col_, skew, fade, i):
    a0 = np.array(A(x0, y0, F4))
    a1 = np.array(A(x1, y1, F4))
    d = a1 - a0
    ll = float(np.hypot(*d))
    d = d / ll
    n = np.array([-d[1], d[0]])
    hw = D(w, F4) * 0.5
    sk = D(skew, F4)
    q = [a0 + n * hw + d * sk, a0 - n * hw - d * sk, a1 - n * hw, a1 + n * hw]
    p = skia.Path()
    p.moveTo(*q[0])
    for pt in q[1:]:
        p.lineTo(*pt)
    p.close()
    # the dark gap under the board, then the board (melting into the fan at its far end)
    g = skia.Path()
    g.moveTo(*(q[0] + n * 2.2))
    g.lineTo(*(q[3] + n * 2.2))
    g.lineTo(*q[3])
    g.lineTo(*q[0])
    g.close()
    far = col(col_, 0.0) if fade else col(col_, 1.0)
    c.drawPath(g, paint(shader=lin(tuple(a0), tuple(a1), [col(INKF, 0.75), col(INKF, 0.6), col(INKF, 0.0)]), blur=0.8))
    c.drawPath(p, paint(shader=lin(tuple(a0), tuple(a1), [col(col_, 1.0), col(col_, 0.95), far]), blur=0.5))
    rg = rng_for("s08board", i)
    # a paler streak of grain and the pencil outline: the two long edges and the blunt end
    m0, m1 = a0 + d * ll * 0.08 + n * hw * rg.uniform(-0.4, 0.4), a0 + d * ll * rg.uniform(0.5, 0.8) + n * hw * rg.uniform(-0.4, 0.4)
    c.drawPath(stroke_path(np.array([m0, m1]), hw * 0.5, 0.2, 0.2), paint("#fff0d0", 0.22, None, None, 1.0))
    k = 0.72 if fade else 1.0
    for e0, e1, w_ in ((q[0], q[0] + d * ll * k, 2.0), (q[1], q[1] + d * ll * k * rg.uniform(0.8, 1.0), 2.3)):
        pencil(c, np.array([e0, (e0 + e1) * 0.5, e1]), w_, INKF, a=0.85, w0=0.9, w1=0.1, peak=0.15, seed=("bd", i, w_))
    pencil(c, np.array([q[0], q[1]]), 2.2, INKF, a=0.95, w0=0.8, w1=0.8, seed=("be", i))
    if not fade:
        pencil(c, np.array([q[2], q[3]]), 1.5, INKF, a=0.85, w0=0.8, w1=0.8, seed=("bf", i))


def fan_boards(c):
    for i, b in enumerate(BOARDS):
        board(c, *b, i)


UF_INK = (
    ("640,85 694,81 733,76 783,69 794,61", 1.8, 0.8), ("640,99 711,97 783,94 869,94 961,90 1060,94", 1.8, 0.8),
    ("640,117 694,115 736,135", 1.8, 0.85), ("744,135 758,124 811,120 901,120", 1.8, 0.8),
    ("776,142 794,149 840,147 911,144 947,147 961,158 997,158", 2.0, 0.85),
    ("790,197 826,197 861,190 876,181 919,176 961,169", 1.8, 0.8), ("781,204 811,208 869,204 897,208", 1.6, 0.75),
    ("722,240 747,233 783,235 819,229 840,219 890,215", 2.0, 0.85), ("640,247 711,244 783,238", 1.6, 0.75),
    ("640,278 694,272 711,276 722,297 729,304", 2.0, 0.9), ("729,304 747,301 790,290 854,286", 1.6, 0.75),
    ("640,351 669,333 686,315 729,308", 1.8, 0.85), ("640,358 747,336 861,311 869,326 879,322 872,308", 2.0, 0.85),
    ("733,365 769,370 833,372 840,394 819,399", 1.8, 0.85), ("819,401 854,397 926,372 954,374 961,383 997,385", 1.8, 0.85),
    ("833,460 883,429 897,433 911,426 997,401", 1.8, 0.8),
    ("900,128 960,124 1020,126 1060,122", 1.3, 0.6), ("880,250 940,240 1000,236 1060,226", 1.3, 0.6),
    ("870,270 930,262 1000,254 1060,246", 1.3, 0.55), ("880,300 950,288 1020,280 1060,274", 1.3, 0.55),
    ("900,340 960,326 1020,318 1060,310", 1.3, 0.55), ("700,262 760,256 820,250 870,246", 1.2, 0.5),
)


def fan_ink(c):
    for spec, w, a in UF_INK:
        pencil(c, spec, w, "#3a2a26", a=a, F=F4, restate=0.25)
