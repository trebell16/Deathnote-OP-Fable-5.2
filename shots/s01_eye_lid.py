"""Shot 1, the eye itself: key drawings of the lids, lashes, eyeball and iris for the six poses of the opening (Z closed, A, B, C, D, E) and the code that in-betweens them. Used by s01_eye.py. B and C are in-betweens of"""
import math

from dn import *
import numpy as np
import skia

from .s01_eye_under import UE_W

INK = "#231f20"
POSES = "ZABCDE"

POSE_T = Track([(92.5, 0.0), (95.0, 1.0), (97.5, 2.0), (100.0, 3.0), (102.5, 4.0), (105.0, 4.0), (107.5, 5.0)])


def _a(spec):
    """point string -> float array (n, 2) or (n, 3)"""
    P, _, E = pts(spec)
    return P if E is None else np.column_stack([P, E])


def _yat(L, x):
    """height of a lid line (point array, x rising) at x"""
    return np.interp(x, L[:, 0], L[:, 1])


def _ride(arr, La, Lb):
    """a drawing made for the pose in which the lid line is Lb, carried to the pose in which the line is La:
    every point moves up or down as far as the line did at its x"""
    out = np.array(arr, float)
    out[:, 1] += _yat(La, out[:, 0]) - _yat(Lb, out[:, 0])
    return out


L1_A = _a("397,307,2 404,309,2.6 425,312.5,3 455,320.5,3 490,333,3 530,348,3 570,364.5,3 610,382,3 650,400,3 "
          "690,422,3 730,448,3 765,471.5,3.4 795,494.5,3.6 822,518,3.6 845,540,3.2 860,555,2")
L1_D = _a("395,297,2 404,299.5,2.6 425,305.5,3 455,313.5,3 490,323.5,3 530,337.5,3 570,352,3 610,365.5,3 650,384,3 "
          "690,409.5,3 730,434,3 765,460.5,3.4 795,487,3.6 822,511,3.6 845,532.5,3.2 862,551,2")
L1_E = _a("395,295,2 404,297.5,2.6 425,301.5,3 455,308,3 490,319,3 530,333,3 570,346,3 610,360,3 650,380.5,3 "
          "690,404,3 730,429.5,3 765,455,3.4 795,479.5,3.6 822,504.5,3.6 845,528,3.2 862,546,2")
L2_A = _a("394,326,3 404,328.5,4.2 425,332.5,3.8 455,339,3.4 490,348.5,3.2 530,359.5,3.2 570,373,3.2 610,389.5,3.4 "
          "650,409,3.4 690,432.5,3.4 730,454,3.5 765,478.5,4 795,504.5,4.4 822,529.5,4.2 845,547,3.8 860,555.5,2")
L2_D = _a("392,320,3 404,324,4.2 425,328,3.8 455,334,3.4 490,341.5,3.2 530,351,3.2 570,362.5,3.2 610,376,3.4 "
          "650,391,3.4 690,416,3.4 730,441.5,3.5 765,467,4 795,496,4.4 822,522.5,4.2 845,541.5,3.8 862,552,2")
L2_E = _a("392,320.5,3 404,323,4.2 425,326,3.8 455,331,3.4 490,338,3.2 530,346,3.2 570,355.5,3.2 610,368,3.4 "
          "650,387,3.4 690,412,3.4 730,439,3.5 765,465,4 795,490.5,4.4 822,519.5,4.2 845,540,3.8 862,548,2")
LID_W = {"B": 0.28, "C": 0.75}
WT_Z = _a("414,253 430,261 452,271 476,283 504,293.5 530,303 556,316 580,334 606,353.5 632,372 655,388 672,400")
WT_D = _a("424,240 438,247 458,256 482,265 514,276 545,286 568,296 590,310 613,327 636,345 648,354 657,360")
BT_Z = _a("672,400 656,395 630,386 602,374 572,361 540,350 508,341 482,335 460,328 442,323 420,316 395,306")
BT_D = _a("657,360 642,351 614,341 585,332 556,323.5 528,315 499,308 471,303.5 448,301.5 428,300 410,298 395,296")
# light sliver between the two lid lines at the outer end (frame 104)
D2_D = _a("388,309.5 404,312 422,316 442,320.5 462,325.5 482,330.5 508,338.5 484,336.5 447,328.5 410,320.5 393,317.5")
# grey leaf right of the lid: frame 90 (closed) and frame 104
LEAF_Z = _a("740,440 768,448 792,457 818,472 838,498 858,527 882,556 866,552 842,532 820,507 797,480 766,454")
LEAF_D = _a("748,413 770,421 790,430 820,450 850,480 872,508 886,530 860,525 830,505 800,478 780,455 760,430")
SPUR_D = _a("820,523 840,540 862,552 845,559 827,557.5 815,552 812,545")
CLIGHT_D = _a("821,511 835,522 848,533 859,541 846,540 832,533 822,523")
TLINE_D = _a("647,373,0.5 667,382,1.6 687,390,1.8 707,400,1.8 723,413,1.6 737,423,1.2 752,436,0.4")
# short lashes on the upper-right lid: base x,y  tip x,y  width
TICKS_D = np.array([
    (423, 298, 421, 294, 2.0), (440, 300.5, 424, 285, 3.4), (461, 308, 449.5, 294, 3.4), (483, 317, 467.5, 296, 3.8),
    (510, 326, 498.5, 305, 3.8), (524.5, 330, 519, 319, 3.4), (551, 336.5, 545.5, 324, 3.4),
    (562.5, 341.5, 559.5, 331, 3.2), (585, 349.5, 581, 334, 3.4), (601, 358, 597, 346, 3.2),
    (619, 364.5, 615, 352.5, 3.2), (639, 373, 630, 363, 3.2), (649, 380.5, 643, 371, 3.0),
    (673, 397.5, 685, 390, 3.0), (692.5, 406.5, 708, 401, 3.0), (708, 417.5, 725, 412.5, 3.0),
    (732, 430, 744, 426, 2.8), (741, 441, 757.5, 438, 2.8), (763, 454, 770, 452, 2.4),
    (782.5, 469, 792.5, 467.5, 2.6), (796, 481, 811, 479, 2.8), (815.5, 496, 832.5, 496, 2.8)], float)
# upper edge of the white of the eye on frame 104 (a soft edge: the lid's shadow band lies between L2 and it)
SCL_TOP_D = _a("455,372 480,372 520,375.5 560,382 600,392 640,406 690,426 730,455 765,479 795,506 820,528")
# the same edge as (x, how far below L2 the white starts)
SCL_BAND = [(float(x), float(y - _yat(L2_D, x))) for x, y in SCL_TOP_D]

# ------------------------------------------------------------------------------------------------------
# the travelling lid: centre line of its thick lash line (x, y, width), 26 points in every pose
M_Z = _a("352,319,3 366,323,9 380,328,14 394,333,20 408,338,24 422,342,26 436,346,27 452,350,27 468,355,27 "
         "484,360,27 500,366,27 516,373,26 532,380,25 548,387,24 566,395,23 586,403.5,21 606,413.5,19 "
         "628,424,17.5 652,436.5,17 676,449,16.5 704,466.5,16 734,486,16 762,506.5,16 790,531,16 818,556,13 846,577,8")
M_A = _a("400,347,3 408,355,5 418,365,7 430,377,9 440,386,10 452,398,10 466,411,10 480,424,10 494,437,10 "
         "508,450,10 520,461,10.5 534,474,11 548,486,11 562,498,11 580,512,11.5 600,527,12 620,541,12 640,553,12 "
         "660,563,11.5 680,570,11 720,576,10 760,573.5,9.5 785,569,9 800,566,8 815,561,6.5 830,556,4")
M_D = _a("392,326,4 385,338,9 386,356,12 390,380,12 396,410,12 402,440,12 418,458,11 437,467,10 458,476,10 "
         "467,489,10 478.5,506,10.5 489,523,11 503,541,11 516,556,11 531,569,11 546,582,10.5 565,592.5,10 "
         "586,600,10 611,607,10 636,612,10 660,613,10 700,609,9 740,599,8 780,578,8 805,558,7.5 824,538,4")
M_E_DELTA = np.array([(-2, 2)] * 8 + [(-2, 5), (-3, 7), (-4, 7), (-4, 7), (-4, 7), (-4, 7), (-3, 7), (-2, 6), (-1, 5),
                                      (0, 4), (0, 4), (0, 3), (0, 2), (0, 2), (0, 1), (0, -1), (0, -2.5), (0, -2)], float)
# outer outline of the lit skin under the lash line (the "teeth" of the lash comb end on it)
OUT_A = _a("400,349 398,362 402,380 410,396 420,408 432,420 446,432 460,444 470,458 482,470 495,485 505,500 "
           "518,520 535,545 560,578 600,613 640,628 680,634 715,634 745,628 770,618 790,606 806,592 816,582 "
           "824,572 832,560")
OUT_D = _a("388,322 350,330 350,352 357,381 376,410 397,441 418,460 437,470 450,490 450,507 458,520 470,534 "
           "486,550 508,566 524,583 546,597 560,608 590,620 609,622 636,637 662,637 704,630 745,625 790,607 "
           "815,575 826,540")
W_B = np.linspace(0.35, 0.62, 26)
W_C = np.linspace(0.79, 1.0, 26)

# lashes of the travelling lid, 35 in every pose: base x,y  tip x,y  width.  1-7 sit at the outer corner.
LASH_Z = [(397, 331, 352.5, 306, 3), (417.5, 335, 385, 312.5, 3.5), (435, 337.5, 409, 312.5, 4), (445, 342.5, 422.5, 304, 5),
          (460, 344, 442.5, 324, 4), (485, 352.5, 467.5, 325, 5), (505, 360, 490, 334, 5), (520, 362.5, 515, 349, 4),
          (530, 367, 522, 352, 3.5), (545, 372.5, 529, 345, 5), (555, 376, 545, 362, 3.5), (565, 380, 552.5, 360, 4.5),
          (576, 385, 564, 366, 3.5), (587.5, 390, 569, 355, 5), (600, 392.5, 594, 372.5, 4), (608, 396, 602, 382, 3.5),
          (617, 400, 610, 387.5, 4), (626, 405, 622, 392, 3.5), (642, 412, 636, 390, 4.5), (652.5, 422.5, 654, 405, 4),
          (662.5, 425, 682.5, 406, 5), (682.5, 437.5, 700, 432.5, 4), (692, 442, 708, 436, 3.5),
          (700, 447.5, 717.5, 440.5, 4.5), (712.5, 455, 735, 446, 5), (722, 459, 748, 451, 3.5),
          (730, 462.5, 770, 454.5, 5), (740, 477.5, 792.5, 472.5, 5), (760, 492.5, 805, 494, 5), (775, 505, 807.5, 506, 5),
          (795, 515, 827.5, 516, 5), (807.5, 530, 850, 532.5, 5), (825, 540, 870, 566, 6), (832, 556, 872, 574, 5),
          (840, 572.5, 867.5, 596, 6)]
LASH_A = [(425, 372, 411, 376, 3), (440, 386, 422, 392, 3.5), (455, 401, 435, 409, 3.5), (470, 415, 448, 425, 3.5),
          (485, 429, 465, 441, 3.5), (500, 443, 484, 457, 3.5), (510, 452, 498, 466, 3), (516, 457.5, 506, 469.5, 3),
          (526, 467, 516, 480, 3), (536, 476, 526, 490, 3), (545, 484, 533, 502, 3), (554, 491, 540, 515, 3.5),
          (572, 506, 552, 538, 3.5), (588, 518, 578, 540, 3.5), (608, 533, 592, 565, 3.5), (624, 543.5, 622, 575.5, 3.5),
          (644, 555, 640, 575, 3.5), (662, 564, 656, 608, 3.5), (676, 568.5, 674, 598.5, 3.5), (696, 572.5, 686, 616.5, 3.5),
          (704, 573.5, 704, 595.5, 3.5), (716, 575.5, 718, 595.5, 3), (728, 575.5, 732, 599.5, 3.5), (740, 575, 746, 597, 3),
          (752, 574, 760, 602, 3.5), (764, 573, 774, 597, 3), (776, 570.5, 788, 598.5, 3.5), (788, 568.5, 802, 592.5, 3),
          (800, 566, 816, 592, 3.5), (808, 563.5, 824, 587.5, 3), (814, 561.5, 830, 587.5, 3), (820, 559, 836, 587, 3.5),
          (826, 557, 844, 583, 3), (831, 555.5, 851, 583.5, 3), (836, 554, 856, 584, 3.5)]
LASH_D = [(390, 336, 344, 323, 5), (384, 348, 343, 352, 3.2), (387, 363, 364, 364, 3.2), (392, 378, 358, 380, 3.6),
          (397, 394, 375, 397, 3.2), (400, 411, 378, 411, 3.2), (402, 428, 387, 428, 3), (459, 490, 450, 493, 3),
          (461, 503, 451, 507.5, 3), (472.7, 520, 462.7, 526, 3.5), (482, 532.5, 472, 546, 3.5), (493.5, 546.7, 467.7, 574, 3),
          (505, 558, 500, 572, 4), (523, 572, 524, 586, 4), (537, 585, 538, 598, 4), (551, 594, 552, 607, 4),
          (559, 600, 555, 631, 3.5), (564, 602, 565, 615, 4), (576, 607, 577, 620, 4), (592, 612, 584, 649, 4),
          (606, 614, 607.5, 640, 4), (624, 618, 626, 657.5, 4), (640, 619, 637.5, 655, 4), (662, 620, 662, 637, 4.5),
          (679, 619, 679, 636, 4), (693, 618, 694, 634, 4), (707, 616, 708, 631, 4), (726, 611, 730, 628, 4),
          (740, 606, 749, 617.5, 4), (756, 601, 766, 612.5, 4), (770, 596, 780, 606, 4), (782.5, 590, 801, 607.5, 4),
          (792.5, 586, 802.5, 595, 3), (800, 572, 822.5, 574, 3.4), (806, 580, 822.5, 584, 3.4)]
IRIS_RX, IRIS_RY, IRIS_ROT = 103, 73, 6
SCL_LEFT_D = np.array([(462, 395), (476, 421), (491, 446), (506, 469), (521, 489)], float)
# how far inside the travelling lid's line the white of the eye starts, along the lid from the outer corner
# (u = 0) to the inner corner (u = 1). Five values I chose, eased from one to the next: a rim about 20 px wide
# along the outer quarter, a bump to 40 where the white's edge leaves the outer diagonal and comes back to the
# lid under the iris, then a narrow rim of 10 that thins to 8 at the inner corner.
SCL_INSET = [(0.0, 20.0), (0.24, 20.0), (0.3, 40.0), (0.55, 10.0), (1.0, 8.0)]


def _scl_inset(u):
    for (u0, v0), (u1, v1) in zip(SCL_INSET, SCL_INSET[1:]):
        if u <= u1:
            t = (u - u0) / (u1 - u0)
            return v0 + (v1 - v0) * t * t * (3.0 - 2.0 * t)
    return SCL_INSET[-1][1]


UNDER_D = path("430,600! 470,598 500,622 530,645 570,660 600,668! 585,684 540,678 500,668 465,650 440,628")
IRIS_C = {"Z": (663, 512), "A": (660, 514), "B": (651, 520), "C": (648, 528), "D": (644, 530), "E": (642, 533)}
# angles (degrees, y down, in the iris' own round space) of the pink radial dashes: five clusters with gaps
DASHES = [-152, -141, -130, -119, -108, -97, -74, -63, -52, -41, -30, -13, -3, 7, 17, 27, 38, 54, 64, 74, 84, 94,
          104, 114, 158, 170, 182, 194]


def _nearest_u(M, p):
    """fractional index of the point of polyline M nearest to p, and that point"""
    best = (1e18, 0.0, M[0, :2])
    for i in range(len(M) - 1):
        a, b = M[i, :2], M[i + 1, :2]
        d = b - a
        t = float(np.clip(np.dot(p - a, d) / (np.dot(d, d) + 1e-9), 0.0, 1.0))
        q = a + d * t
        dist = float(np.hypot(*(p - q)))
        if dist < best[0]:
            best = (dist, i + t, q)
    return best[1], best[2]


def _lashes(M, rows):
    """(base, tip, width) rows -> array (n, 4): index along M, tip offset x, y from the centre line, width"""
    out = []
    for bx, by, tx, ty, w in rows:
        u, q = _nearest_u(M, np.array([bx, by], float))
        out.append((u, tx - q[0], ty - q[1], w))
    return np.array(out, float)


def _mixw(A, B, w):
    return A + (B - A) * (w[:, None] if np.ndim(w) else w)


def _build():
    K = {}
    # closed pose: both lid lines lie on the centre line of the lash band, which hides them (they end where it ends)
    xz = np.minimum(L1_D[:, 0], M_Z[-1, 0])
    l_z = np.column_stack([xz, _yat(M_Z, xz), L1_D[:, 2]])
    line1 = {"Z": l_z, "A": L1_A, "D": L1_D, "E": L1_E}
    line2 = {"Z": l_z.copy(), "A": L2_A, "D": L2_D, "E": L2_E}
    for p in "BC":
        line1[p], line2[p] = _mixw(L1_A, L1_D, LID_W[p]), _mixw(L2_A, L2_D, LID_W[p])
    for p in POSES:
        l1, l2 = line1[p], line2[p]
        # the small shapes ride on the line they belong to: the wedge, the leaf, the ticks and the thin line on L1,
        # the sliver and the corner shapes on L2
        k = {"L1": l1, "L2": l2, "WT": _ride(WT_D, l1, L1_D), "BT": _ride(BT_D, l1, L1_D),
             "D2": _ride(D2_D, l2, L2_D), "LEAF": _ride(LEAF_D, l1, L1_D), "SPUR": _ride(SPUR_D, l2, L2_D),
             "CLIGHT": _ride(CLIGHT_D, l2, L2_D), "TLINE": _ride(TLINE_D, l1, L1_D)}
        if p == "Z":      # the closed pose has its own drawing of the wedge and the leaf
            k["WT"], k["BT"], k["LEAF"] = WT_Z, BT_Z, LEAF_Z
        tk = TICKS_D.copy()
        d = _yat(l1, tk[:, 0]) - _yat(L1_D, tk[:, 0])
        tk[:, 1] += d
        tk[:, 3] += d
        k["TICKS"] = tk
        k["IRIS"] = np.array(IRIS_C[p], float)
        K[p] = k
    ma = M_A.copy()
    ma[4:, 2] *= 1.3
    mz = M_Z.copy()
    mz[:, 2] *= 0.6
    K["Z"]["M"], K["A"]["M"], K["D"]["M"] = mz, ma, M_D
    K["B"]["M"], K["C"]["M"] = _mixw(ma, M_D, W_B), _mixw(ma, M_D, W_C)
    me = M_D.copy()
    me[:, :2] += M_E_DELTA
    K["E"]["M"] = me
    K["Z"]["OUT"], K["A"]["OUT"], K["D"]["OUT"] = M_Z[:, :2].copy(), OUT_A, OUT_D
    K["B"]["OUT"], K["C"]["OUT"] = _mixw(OUT_A, OUT_D, W_B), _mixw(OUT_A, OUT_D, W_C)
    K["E"]["OUT"] = OUT_D + M_E_DELTA
    lz, la, ld = _lashes(M_Z, LASH_Z), _lashes(M_A, LASH_A), _lashes(M_D, LASH_D)
    la[:, 3] *= 1.3
    lz[:, 1:3] *= 1.22               # the closed lashes are longer and finer than first typed
    lz[:, 3] *= 0.85
    global LASHX_Z
    LASHX_Z = np.column_stack([(lz[:-1, 0] + lz[1:, 0]) / 2.0, (lz[:-1, 1] + lz[1:, 1]) * 0.42,
                               (lz[:-1, 2] + lz[1:, 2]) * 0.42, np.full(len(lz) - 1, 2.6)])
    assert len(lz) == len(la) == len(ld) == 35
    K["Z"]["LASH"], K["A"]["LASH"], K["D"]["LASH"], K["E"]["LASH"] = lz, la, ld, ld.copy()
    wl = np.linspace(0.35, 0.62, 35)
    K["B"]["LASH"] = _mixw(la, ld, wl)
    K["C"]["LASH"] = _mixw(la, ld, np.linspace(0.79, 1.0, 35))
    #        eye open  highlight  lid-shadow band  comb outline
    scal = {"Z": (0.0, 0.0, 0.6, 0.0), "A": (1.0, 0.0, 1.0, 0.0), "B": (1.0, 0.8, 1.0, 0.3),
            "C": (1.0, 1.0, 0.95, 0.8), "D": (1.0, 1.0, 1.0, 1.0), "E": (1.0, 1.0, 1.0, 1.0)}
    for p in POSES:
        K[p]["S"] = np.array(scal[p], float)
        # how far the skin under the eye (brow, forehead wedges; s01_eye_under.py) has moved in this pose
        K[p]["UE"] = np.array(UE_W[p], float)
    return K


LASHX_Z = None
KEYS = _build()


def pose(f):
    """in-between of the key drawings for (fractional) frame f"""
    tau = POSE_T(f)
    i = min(int(tau), 4)
    t = tau - i
    A, B = KEYS[POSES[i]], KEYS[POSES[i + 1]]
    if t <= 0.0:
        return A
    if t >= 1.0:
        return B
    return {k: A[k] + (B[k] - A[k]) * t for k in A}


def _on(M, u):
    """point of polyline M at fractional index u, and the unit tangent there"""
    i = int(min(max(math.floor(u), 0), len(M) - 2))
    t = u - i
    a, b = M[i, :2], M[i + 1, :2]
    d = b - a
    return a + d * t, d / (np.hypot(*d) + 1e-9)


def _smooth(P, closed=False):
    return path((np.array(P, float)[:, :2], np.zeros(len(P), bool), None), closed=closed)


def _taper(c, arr, color, a=None, blur=0.0):
    A = np.array(arr, float)
    c.drawPath(taper_path((A[:, :2], np.zeros(len(A), bool), A[:, 2])), paint(color, a, blur=blur))


def iris(c, cx, cy, hl):
    """red iris: dark rim, pink radial dashes in clusters, dark pupil; hl = opacity of the highlight"""
    with xf(c, rot=IRIS_ROT, about=(cx, cy)):
        with xf(c, sy=IRIS_RY / IRIS_RX, about=(cx, cy)):
            r = IRIS_RX
            body = circle(cx, cy, r)
            fill(c, body, shader=rad((cx, cy), r, ["#78021c", "#690e1d", "#a40b2e", "#8e0928", "#3a0d18"],
                                     [0.30, 0.45, 0.78, 0.88, 1.0]))
            fill(c, circle(cx, cy, r * 0.27), "#37151e", blur=2.5)
            with clip(c, body):
                rg = rng_for("iris-dash")
                for ang in DASHES:
                    a = math.radians(ang)
                    top = -160 < ang < -90                      # the upper-left cluster is the shortest
                    r0 = r * (0.43 + 0.05 * rg.rand())
                    r1 = r * ((0.57 if top else 0.63) + 0.11 * rg.rand())
                    p0 = (cx + math.cos(a) * r0, cy + math.sin(a) * r0)
                    p1 = (cx + math.cos(a) * r1, cy + math.sin(a) * r1)
                    taper(c, [p0, p1], 3.8, "#ee8597", a=0.74, w0=0.55, w1=0.4, blur=0.8)
            stroke(c, body, "#1f070c", 3.2, closed=True, a=0.85)
    if hl > 0.01:
        with glow_layer(c, 20, a=0.95 * hl):
            taper(c, [(cx - 121, cy - 69), (cx - 92, cy - 50), (cx - 56, cy - 24)], 40, "#ff8fae", w0=0.15, w1=0.45, peak=0.7)
        taper(c, [(cx - 127, cy - 72), (cx - 111, cy - 67), (cx - 95, cy - 57)], 4.5, "#f7a9bf", a=0.9 * hl, w0=0.3, w1=0.9, peak=0.8, blur=0.8)
        taper(c, [(cx - 117, cy - 63), (cx - 96, cy - 52), (cx - 73, cy - 37), (cx - 55, cy - 23)], 27, "#fde6ee", a=hl,
              w0=0.12, w1=0.5, peak=0.66, blur=0.7)


def draw_eye(c, f):
    """the whole eye for frame f, drawn over the static picture"""
    K = pose(f)
    L1, L2, M, OUT = K["L1"], K["L2"], K["M"], K["OUT"]
    opn, hl, hsc, teeth = [float(v) for v in K["S"]]
    cx, cy = float(K["IRIS"][0]), float(K["IRIS"][1])

    # shadow wedge above the lid (continuous with the dark band at the far left)
    wedge = np.concatenate([K["WT"], K["BT"], np.array([[380.0, 300.0], [380.0, 236.0]])])
    fill(c, poly(wedge), shader=lin((430, 280), (656, 365), ["#5f5a5a", "#6e6968", "#7b7675"]))
    fill(c, poly(K["LEAF"]), "#8c8789")

    if teeth > 0.01:
        fill(c, UNDER_D, "#787375", a=teeth, blur=1.5)
    # lit skin between the lash line and its outer outline (the bright "teeth" between the lashes)
    strip = np.concatenate([M[:, :2], OUT[::-1]])
    if opn > 0.01:
        fill(c, poly(strip), a=opn, shader=lin((402, 0), (750, 0), ["#625c5c", "#d2cfd0", "#d2cfd0", "#8f8a89", "#c8c1c8"],
                                               [0.0, 0.19, 0.684, 0.828, 1.0]))

    # the eyeball shows between the upper-right lid line and the travelling lid
    ball = np.concatenate([L2[:, :2], M[::-1, :2]])
    if opn > 0.01:
        with clip(c, poly(ball)):
            c.drawPaint(paint(shader=lin((385, 340), (640, 600), ["#231e1d", "#3a3434", "#5e5759", "#6a6466"], [0, 0.12, 0.38, 1.0])))
            rimp = []
            for k in range(8, 26):
                p, tg = _on(M, min(k, 24.999))
                n = np.array([-tg[1], tg[0]])
                if np.dot(n, np.array([cx, cy]) - p) < 0:
                    n = -n
                rimp.append(tuple(p + n * (M[k, 2] * 0.5 + 4.0)))
            stroke(c, _smooth(rimp), "#8a8287", 9, a=0.9, blur=1.2)
            # white of the eye: under the lid-shadow band, inside the grey rim of the travelling lid
            top = [(x, float(_yat(L2, x)) + band * hsc) for x, band in SCL_BAND]
            bot = []
            for j, k in enumerate(range(8, 26)):
                p, tg = _on(M, min(k, 24.999))
                n = np.array([-tg[1], tg[0]])
                if np.dot(n, np.array([cx, cy]) - p) < 0:
                    n = -n
                q = p + n * _scl_inset(j / 17.0)
                if j < 5:      # open eye: the white ends on a straight diagonal from the outer corner to the iris
                    q = q + (SCL_LEFT_D[j] - q) * teeth
                bot.append(tuple(q))
            ring = top + bot[::-1]
            crn = np.zeros(len(ring), bool)
            crn[0] = crn[len(top) - 1] = True          # sharp outer and inner corners
            scl = path((np.array(ring, float), crn, None), closed=True)
            fill(c, scl, shader=lin((455, 420), (815, 560), ["#d3cad2", "#ddd2da", "#e3dee0"]))
            with clip(c, scl):
                sh = np.concatenate([L2[:, :2], L2[::-1, :2] + np.array([0.0, 30.0])])
                fill(c, poly(sh), "#7d797b", a=0.8, blur=11)
                edge = np.array(bot)
                stroke(c, _smooth(edge), "#8b8689", 16, a=0.45, blur=7)
                stroke(c, _smooth(edge[:10]), "#6b656b", 30, a=0.6, blur=11)    # the corner shade fades into the white
            # the iris runs right up to the grey rim of the travelling lid (it is cut by the lid, not by the white)
            inner = []
            for k in range(0, 26):
                p, tg = _on(M, min(k, 24.999))
                n = np.array([-tg[1], tg[0]])
                if np.dot(n, np.array([cx, cy]) - p) < 0:
                    n = -n
                inner.append(tuple(p + n * (M[k, 2] * 0.5 + 5.0)))
            with clip(c, poly(top + inner[::-1])):
                iris(c, cx, cy, hl)
                if teeth < 0.99:      # half-open poses: the lid still shades the lower left of the iris
                    stroke(c, _smooth(inner[4:22]), "#2a0810", 76, a=0.8 * (1.0 - teeth), blur=18)
            # light rim and darker line just under the lid line
            rim = L2[4:11, :2] + np.array([0.0, 4.2])
            stroke(c, _smooth(rim), "#9a9698", 2.6, a=0.75 * hsc)
            l3 = L2[3:12, :2] + np.array([0.0, 8.5])
            stroke(c, _smooth(l3), "#4d4a4b", 2.4, a=0.55, blur=0.8)

    # grey between the two lid lines, with the light sliver at the outer end
    gap = np.concatenate([L1[:, :2], L2[::-1, :2]])
    fill(c, poly(gap), "#6d686b")
    fill(c, _smooth(K["D2"], closed=True), "#9b9695", a=opn)
    fill(c, poly(K["SPUR"]), "#696262", a=opn)
    fill(c, _smooth(K["CLIGHT"], closed=True), "#d3c9cf", a=opn)
    _taper(c, K["TLINE"], "#4a4648", a=opn)
    if opn > 0.01:
        for bx, by, tx, ty, w in K["TICKS"]:
            taper(c, [(bx, by), (tx, ty)], w, INK, a=opn, w0=0.9, w1=0.25, peak=0.3)
    _taper(c, L2, INK)
    _taper(c, L1, INK)

    # comb outline (thin line the teeth end on), only once the lid is nearly open
    if teeth > 0.01:
        stroke(c, _smooth(OUT[3:19]), "#2b2728", 2.4, a=0.9 * teeth)
    # lashes of the travelling lid, then its thick lash line on top
    for u, ox, oy, w in K["LASH"]:
        p, tg = _on(M, min(max(u, 0.0), 24.999))
        tip = p + np.array([ox, oy])
        mid = p + np.array([ox, oy]) * 0.55 + np.array([-oy, ox]) * 0.04
        taper(c, [tuple(p), tuple(mid), tuple(tip)], w * 1.25, "#2a2527", w0=1.0, w1=0.12, peak=0.3)
    tau = POSE_T(f)
    if tau < 1.0:
        for u, ox, oy, w in LASHX_Z:
            p, tg = _on(M, min(max(u, 0.0), 24.999))
            taper(c, [tuple(p), tuple(p + np.array([ox, oy]))], w * 1.25, "#2a2527", a=1.0 - tau, w0=1.0, w1=0.12, peak=0.3)
    _taper(c, M, "#2f292c")
