"""Shot 9, frames 455..507: ONE drawing of Light (head, hair, bust) under ONE continuous camera. A shape may have several typed keys (same point count): it is tweened between them in head space, so the eye narrows, the lit plane changes and the hair swings without any drawing being swapped. See NOTES in"""
import math

from dn import *
import numpy as np
import skia

from .s09_rooftop_eye import draw_reflection
from .s09_rooftop_zoom_locks import LOCKS, SEAMS, HIGHLIGHTS
from .s09_rooftop_zoom_fringe import STRANDS

__all__ = ["draw_light", "head_h", "head_m", "CAMK"]


# =====================================================================================
# CAMERA  head space (frame-484 pixels) -> screen, one similarity per drawing time
# =====================================================================================
def _sim(s, rot, tx, ty):
    r = math.radians(rot)
    cs, sn = math.cos(r) * s, math.sin(r) * s
    return np.array([[cs, -sn, tx], [sn, cs, ty], [0, 0, 1.0]])


def _fit(src, dst):
    a, b = np.asarray(src, float), np.asarray(dst, float)
    ca, cb = a.mean(0), b.mean(0)
    za = (a - ca)[:, 0] + 1j * (a - ca)[:, 1]
    zb = (b - cb)[:, 0] + 1j * (b - cb)[:, 1]
    k = (zb * za.conj()).sum() / (abs(za) ** 2).sum()
    M = np.array([[k.real, -k.imag, 0], [k.imag, k.real, 0], [0, 0, 1.0]])
    M[:2, 2] = cb - M[:2, :2] @ ca
    return M


# landmarks of the head in head space (read on frame 484): iris centre of the screen-right eye, of the
# screen-left eye, bottom of the chin
LM = [(826, 462), (540, 481), (712, 890)]
LM_OBS = {489: [(793, 447), (533, 466), None],
          494: [(741, 418), (517, 447), (641, 743)],
          499: [(652, 389), (482, 412), (597, 646)],
          504: [(547, 312), (414, 329), (535, 500)],
          509: [(469, 202), (381, 206), (446, 327)]}

CAMK = {484.0: np.eye(3)}
for _f, _v in {470: (2.5182, 3.518, -1061.8, -768.5), 473: (1.9143, 3.174, -571.8, -432.7),
               475: (1.6861, 2.536, -435.8, -324.8), 478: (1.4500, 1.298, -295.4, -199.9),
               480: (1.2308, 1.479, -142.7, -113.9)}.items():
    CAMK[float(_f)] = _sim(*_v)
_C465 = {460: (1.1894, -0.281, -128.6, -115.0), 462: (1.0339, -0.443, -39.6, -11.2), 463: (1.0078, -0.160, -8.4, -2.7),
         464: (1.0033, -0.056, -3.5, -1.5), 465: (1.0, 0.0, 0.0, 0.0), 466: (0.9954, -0.101, 3.0, 2.4),
         467: (0.7592, 0.003, 209.3, 139.0), 468: (0.7341, 0.869, 249.6, 135.7), 469: (0.6436, 0.323, 314.8, 197.8),
         470: (0.6033, -0.002, 368.0, 217.2)}
_L465 = np.linalg.inv(_sim(*_C465[470])) @ CAMK[470.0]          # head space -> pixels of frame 465
for _f, _v in _C465.items():
    if _f != 470:
        CAMK[float(_f)] = _sim(*_v) @ _L465
for _f, _v in {455: (1.4562, -3.636, -482.3, -171.2), 456: (1.2976, -0.552, -283.3, -161.3),
               457: (1.1077, -1.364, -115.7, -38.4), 458: (1.0897, -0.845, -96.1, -38.7),
               459: (1.0375, -0.451, -41.3, -14.2)}.items():
    CAMK[float(_f)] = _sim(*_v) @ CAMK[460.0]
for _f, _obs in LM_OBS.items():
    _ok = [i for i, v in enumerate(_obs) if v is not None]
    CAMK[float(_f)] = _fit([LM[i] for i in _ok], [_obs[i] for i in _ok])

_CK = sorted(CAMK)
_PIV = np.array([800.0, 470.0])            # head-space point whose screen path is interpolated (between the eyes)


def _decomp(M):
    return math.log(math.hypot(M[0, 0], M[1, 0])), math.atan2(M[1, 0], M[0, 0]), M[:2, :2] @ _PIV + M[:2, 2]


_CD = {k: _decomp(CAMK[k]) for k in _CK}


def head_h(t):
    """3x3 similarity head space -> screen at drawing time t (log scale, angle and the screen place of the
    point between the eyes run linearly between the keys)."""
    t = min(max(float(t), _CK[0]), _CK[-1])
    i = max(1, min(len(_CK) - 1, int(np.searchsorted(_CK, t, side="left"))))
    k0, k1 = _CK[i - 1], _CK[i]
    u = (t - k0) / (k1 - k0)
    (l0, r0, p0), (l1, r1, p1) = _CD[k0], _CD[k1]
    s, r = math.exp(l0 + (l1 - l0) * u), r0 + (r1 - r0) * u
    cs, sn = math.cos(r) * s, math.sin(r) * s
    A = np.array([[cs, -sn], [sn, cs]])
    M = np.eye(3)
    M[:2, :2] = A
    M[:2, 2] = (p0 + (p1 - p0) * u) - A @ _PIV
    return M


def head_m(t):
    return skia.Matrix.MakeAll(*[float(v) for v in head_h(t).ravel()])


# =====================================================================================
# KEYED SHAPES
# =====================================================================================
_SH = {}


def K(name, frame, spec):
    P, C, E = pts(spec)
    Mi = np.linalg.inv(head_h(frame))
    P = P @ Mi[:2, :2].T + Mi[:2, 2]
    if E is not None:
        E = E * math.hypot(Mi[0, 0], Mi[1, 0])
    _SH.setdefault(name, []).append((float(frame), P, C, E))
    _SH[name].sort(key=lambda k: k[0])


def K_from(name, src, frame, over):
    """Register a key of `name` on `frame` that is its key of `src` carried by the camera, except for the points
    typed in `over` ({index: "x,y"} in the screen pixels of `frame`): for shapes that are partly off screen there."""
    k = [k for k in _SH[name] if k[0] == float(src)][0]
    M = head_h(frame)
    P = k[1] @ M[:2, :2].T + M[:2, 2]
    for i, v in over.items():
        P[i] = [float(x) for x in v.split(",")]
    E = None if k[3] is None else k[3] * math.hypot(M[0, 0], M[1, 0])
    K(name, frame, (P, k[2], E))


def K_carry(name, src, frame, wk=0.0):
    """Register a key of `name` on `frame` that is its key of `src` carried by the camera (the same head-space
    points) with its stroke widths times wk: wk = 0 lets a strand grow in from / thin out to nothing."""
    k = [k for k in _SH[name] if k[0] == float(src)][0]
    E = None if k[3] is None else k[3] * wk
    _SH[name].append((float(frame), k[1].copy(), k[2], E))
    _SH[name].sort(key=lambda q: q[0])


def _st(t):
    if t <= 461.0:
        return min(t, 460.0)
    if t < 464.0:
        return 460.0 + (t - 461.0) * (5.0 / 3.0)
    if t <= 466.0:
        return 465.0
    if t < 470.0:
        return 465.0 + (t - 466.0) * (5.0 / 4.0)
    return t


def S(name, t):
    """The shape at drawing time t (head space): (P, C, E), tweened between its typed keys."""
    ks = _SH[name]
    t = _st(t)
    if t <= ks[0][0] or len(ks) == 1:
        return ks[0][1:]
    if t >= ks[-1][0]:
        return ks[-1][1:]
    for a, b in zip(ks, ks[1:]):
        if a[0] <= t <= b[0]:
            u = (t - a[0]) / (b[0] - a[0])
            if len(a[1]) != len(b[1]):
                return a[1:] if u < 0.5 else b[1:]
            E = None if a[3] is None or b[3] is None else a[3] + (b[3] - a[3]) * u
            return a[1] + (b[1] - a[1]) * u, a[2], E
    return ks[-1][1:]


def _unify_corners():
    for n, ks in _SH.items():
        if len({len(k[1]) for k in ks}) == 1 and len(ks) > 1:
            C = np.any([k[2] for k in ks], axis=0)
            _SH[n] = [(k[0], k[1], C, k[3]) for k in ks]


def check_counts():
    """Names whose typed keys do not have the same number of points (they would snap instead of tween)."""
    return [(n, [(k[0], len(k[1])) for k in ks]) for n, ks in _SH.items() if len({len(k[1]) for k in ks}) > 1]


def _circ(name, t):
    """A circle typed as two points: centre and a point on the rim."""
    P = S(name, t)[0]
    return float(P[0, 0]), float(P[0, 1]), float(np.hypot(*(P[1] - P[0])))


_PAL = {
    "skin":   [(460, "#726568"), (470, "#746868"), (484, "#968988"), (499, "#a3979a"), (504, "#aa9ea0")],     # the shadowed face
    "lit":    [(460, "#a3989b"), (470, "#a39a9c"), (484, "#cbc1c2"), (499, "#e4d9da"), (504, "#eaddde")],     # the lit plane
    "hair":   [(456, "#6a0017"), (460, "#7a001a"), (465, "#7c021b"), (470, "#801d2d"), (484, "#8f423e"), (499, "#93503f"), (504, "#9a5544")],     # red base
    "hairb":  [(460, "#4a0513"), (470, "#5e0a1a"), (484, "#7a4d3c"), (499, "#86644a"), (504, "#8c6149")],     # brown shadowed left
    "hairl":  [(460, "#2c000a"), (470, "#590514"), (484, "#50141b"), (499, "#6d2d33"), (504, "#7a4038")],     # deep lower right
    "hairk":  [(460, "#320311"), (470, "#3c0a12"), (484, "#3d2b2b"), (499, "#4a3a36")],     # left lock, darkest
    "red":    [(460, "#9c1230"), (470, "#b02a3c"), (484, "#b24a47"), (499, "#b8564c")],     # bright strands
    "pink":   [(460, "#e25d78"), (470, "#e8788a"), (484, "#e4969a"), (499, "#ecb0a8")],     # highlight lines
    "ink":    [(460, "#2a1e24"), (470, "#2e2024"), (484, "#544847"), (499, "#62585a")],     # lashes, lines
    "white":  [(460, "#d5c9cf"), (465, "#d2c4cb"), (470, "#cbc0c6"), (484, "#9c9494"), (499, "#a79c9e")],     # eye white
    "wsh":    [(460, "#7d7a79"), (465, "#6f6368"), (470, "#7a7076"), (484, "#7d736f"), (499, "#8f8587")],     # eye white in shade
    "iris":   [(460, "#1a0a10"), (470, "#2e2026"), (484, "#5a3c3c"), (499, "#6a5252")],
    "irisr":  [(460, "#7a1024"), (470, "#8c1a28"), (484, "#7a4a48"), (499, "#7e5c5a")],     # red glow low in the iris
    "hi":     [(460, "#e5dbde"), (465, "#ddd2d8"), (470, "#d6ccd2"), (484, "#978d8d"), (499, "#b0a6a8")],     # the glint
    "rim":    [(460, "#8a0c26"), (470, "#b03044"), (484, "#d26d74"), (499, "#d88c84")],     # lit rim at the right
    "shirt":  [(484, "#a8a3a2"), (499, "#bcb3b7"), (504, "#d2cad0")],
    "shirtd": [(484, "#857f80"), (499, "#938c8f"), (504, "#a39ca1")],
    "neck":   [(484, "#665d5c"), (499, "#7a6f70"), (504, "#8a797b")],
    "line":   [(484, "#4e4648"), (499, "#5a5254")],
}
def _hex(v):
    v = v.lstrip("#")
    return np.array([int(v[0:2], 16), int(v[2:4], 16), int(v[4:6], 16)], float)


_PALT = {n: Track([(f, _hex(v)) for f, v in ks]) for n, ks in _PAL.items()}


def pal(t):
    out = {}
    for n, tr in _PALT.items():
        v = np.asarray(tr(t), float)
        out[n] = (int(round(v[0])), int(round(v[1])), int(round(v[2])))
    return out


HAIR_SEGS = ["dome 9", "right wisp 5", "right edge + small spike 11", "lower right tips R1 C6 C5 8",
             "left lock tips D C B A 8", "left lock outer edge 7", "L1b + sky triangle 4", "L1 8", "S5 8", "S4 6", "S3 8",
             "S2 9", "S1 11", "top wisp W0 4", "crown left 3"]
_H484 = [
    "700,-160 830,-150 940,-112 1012,-55 1075,30 1114,100 1136,174 1141,260 1139,340",
    "1139,410 1142,475 1140,522! 1132,470 1120,416!",
    "1107,481 1095,515 1080,570 1067,612 1059,660! 1054,612! 1050,640 1040,680 1030,720 1017,765 1000,847!",
    "990,800! 976,820! 975,760 977,720 979,686! 960,720 940,760 922,797!",
    "668,905! 660,975! 605,869! 578,956! 549,840! 536,928! 517,755! 505,915!",
    "512,833 497,792 480,758 451,700 418,625 400,585 387,542!",
    "360,552! 337,500 335,445 330,432!",
    "305,465 292,486 278,545! 272,486 274,444 282,402 292,345 309,315!",
    "290,333 270,352 247,380 220,403! 242,367 263,333 280,300 293,273!",
    "276,292 258,310! 280,279 290,250 301,217 307,193!",
    "292,208 274,233 253,271 238,304 231,324! 236,300 242,271 247,244!",
    "226,267 206,283! 230,262 247,240 259,221 274,196 288,167 299,137 303,118!",
    "280,127 251,140 222,151 203,155! 226,146 255,125 280,106 301,95 317,81 338,62 359,44",
    "363,31! 353,34! 376,17 397,2",
    "440,-60 520,-120 610,-150"]
K("hair", 484, " ".join(_H484))
# two lens-shaped gaps between the locks at the right, where the buildings show through
K("hole0", 484, "1054,487! 1040,515 1025,555 1014,590! 1040,565 1052,530")
K("hole1", 484, "998,580! 990,598 986,615! 996,598")
def _seg_over(start, spec):
    """{index: "x,y"} for K_from: the points of one outline segment typed on another frame."""
    return {start + i: tok.rstrip("!") for i, tok in enumerate(spec.split())}


_H499 = {}
_H499.update(_seg_over(0, "620,35 680,50 730,75 765,108 792,144 815,185 835,235 852,290 866,345"))       # dome
_H499.update(_seg_over(9, "870,360 890,405 902,428 880,425 862,430"))                                   # right wisp
_H499.update(_seg_over(14, "858,445 852,470 843,500 834,528 826,550 822,528 818,540 812,556 806,572 800,590 790,612"))
_H499.update(_seg_over(41, "455,600 440,560 425,520 405,470 385,435 368,412 357,400"))                  # left lock
_H499.update(_seg_over(102, "361,148 340,147 362,138 380,131"))                                         # W0
_H499.update(_seg_over(106, "417,112 470,72 540,42"))                                                   # crown left
_H499.update(_seg_over(48, "341,470 336,440 334,415 334,400"))                                           # L1b
_H499.update(_seg_over(52, "330,400 300,418 276,431 296,414 312,402 322,394 326,388 326,385"))           # L1
_H499.update(_seg_over(60, "318,388 300,397 284,404 268,408 280,395 290,382 297,370 299,361"))           # S5
_H499.update(_seg_over(68, "300,345 298,352 301,335 302,320 303,305 304,292"))                           # S4
_H499.update(_seg_over(74, "306,282 308,272 310,262 312,255 313,250 316,243 322,232 336,206"))           # S3
_H499.update(_seg_over(82, "310,222 297,223 306,217 312,212 317,207 321,202 324,198 326,195 328,192"))   # S2
_H499.update(_seg_over(91, "312,197 288,203 270,204 257,204 275,197 295,192 312,185 326,179 335,172 345,165 355,155"))
K_from("hair", 484, 499, _H499)
WIN_SEGS = ["left lock's inner edge 11", "gap A over the left eye + strand T0 9", "centre lock FC 11", "thin lock T1 7",
            "lock F3 7", "lock F4 6", "lock F5 + wedge 7", "right edge, C5, bottom 9"]
_W484 = [
    "660,890 640,868 622,846 589,800 555,750 522,700 493,658 470,610 464,535 463,490 464,445!",
    "490,436 515,430! 530,400 545,370! 558,392 572,420 590,445 608,466 617,473!",
    "632,481 647,490 649,510 651,534! 655,505 658,468 665,440 675,420 695,390 720,365 740,357!",
    "728,385 718,408 711,423! 725,400 745,372 765,348 781,335!",
    "785,375 792,415 796,441! 807,415 820,385 830,355 837,337!",
    "847,365 858,395 866,420! 871,395 877,355 882,320!",
    "892,350 900,400 908,440! 930,436 950,432! 908,490 867,545!",
    "944,482! 944,545 952,590 955,640 945,676 930,740 922,797! 922,1080! 668,1080!"]
K("win", 484, " ".join(_W484))
K("spk1", 484, "940,548,12 910,566,10 872,585,0.5")
K("spk2", 484, "920,580,8 895,592,6 872,601,0.5")
K("spk3", 484, "950,588,14 906,622,12 876,663,0.5")
K("spk4", 484, "985,680,20 940,716,15 903,745,0.5")
K("spk5", 484, "472,400,5 478,440,7 488,482,6 499,521,0.5")
# ---- face
K("face", 484, "462,440 470,380 520,340 640,320 780,315 900,335 950,400 956,470 950,560 954,640 946,680 931,697 918,725 902,750 877,783 835,823 793,855 750,880 727,889 710,891 693,891 668,888 640,872 618,846 585,800 551,750 518,700 489,658 466,610 462,535")
K("lit", 484, "650,550! 667,538 690,528 730,520 790,523 835,528 880,524 932,502! 944,560 954,640 946,680 931,697 902,750 857,803 815,838 773,866 732,887 711,890 700,890 683,877 670,860 665,833 663,800 662,786! 647,767 634,754! 642,746! 648,727! 646,690 646,657 648,620 649,585")
K("tri", 484, "531,556! 566,551 601,549! 578,596 549,646! 539,600")
K("fsh", 484, "470,610 540,640 600,690 640,760 664,847 693,891 668,888 640,872 618,846 585,800 551,750 518,700 489,658")
K("fsh2", 484, "600,455 640,470 650,535 640,600 628,560 612,520 600,490")
K("fsh3", 484, "462,440 500,450 506,500 500,540 475,600 462,535")
K("nose", 484, "637,608,1 634,640,4 631,660,9 636,680,9 645,690,1")
K("nostril", 484, "645,672! 652,680 673,672 690,668 702,670 705,678! 697,687 687,697 670,707 657,717 648,727! 644,700")
K("mouth", 484, "613,745,1 650,736,6 690,735,8 723,733,8 750,735,6 777,742,1")
K("lip", 484, "648,771,3 670,775,8 700,777,7 724,778,1")
K("lipsh", 484, "655,781 690,785 725,781 718,794 690,798 664,794")
K("neck", 484, "600,812 662,882 710,890 835,818 931,700 990,830 1019,890 928,1000 800,1090 620,1090 640,1000 610,900")
# the shadow under the jaw and down the left of the neck, the tendon lines
K("nsh", 484, "931,697 918,725 902,750 877,783 835,823 793,855 750,880 710,891 662,886 640,872 618,846 600,812 590,840 620,900 650,950 664,974 690,960 700,930 740,915 790,893 835,862 880,824 915,781 940,740")
K("nlit", 484, "902,760 931,700 990,830 1019,890 960,974 928,1000 880,1040 850,1000 870,930 880,870 890,810")
K("tn0", 484, "877,897,1 845,960,3.5 810,1030,3 800,1080,1")
K("tn1", 484, "690,987,1 705,1030,3 722,1080,1")
K("tn2", 484, "664,974,1 630,1030,3 593,1080,1")
K("r_lash", 484, "742,475! 762,457 790,444 822,437 856,435 884,439 906,447! 899,461 868,454 834,453 800,457 768,468")
K("r_white", 484, "746,476! 768,468 800,457 834,453 868,454 892,458 903,462! 886,473 854,484 817,486 781,482")
K("r_wl", 484, "768,468! 790,461 812,460 815,478 800,480 785,477")
K("r_wr", 484, "866,458! 895,460 905,466 880,476 870,476 866,468")
K("r_iris", 484, "839,462 866,462")
K("r_hi", 484, "852,456 859,456")
K("r_low", 484, "746,474,1 781,481,2.5 817,485,3 854,483,2.5 886,472,1")
K("r_fold", 484, "770,440,1 800,430,2 835,426,2.5 870,428,2 900,436,1")
K("r_bag", 484, "762,496,1 800,502,2.5 845,502,3 888,494,1")
K("r_brow", 484, "692,451,2 723,436,8 752,427,9 781,421,8 835,413,4.5 897,404,1.5")
# ---- screen-left eye (his right), foreshortened
K("l_lash", 484, "506,477! 521,463 544,456 567,459 586,471 598,484! 583,483 565,475 544,472 524,476")
K("l_white", 484, "511,479! 524,476 544,472 565,475 583,483 596,486! 584,494 563,500 534,498 516,490")
K("l_wl", 484, "516,482! 526,476 536,477 538,490 530,492 522,488")
K("l_wr", 484, "567,476! 582,480 590,484 580,492 572,492 568,486")
K("l_iris", 484, "550,476 566,476")
K("l_hi", 484, "559,471 564,471")
K("l_low", 484, "511,487,1 534,498,2.5 563,500,2.5 590,490,1")
K("l_fold", 484, "514,446,1 545,451,4 592,471,1.5")
K("l_bag", 484, "512,500,1 545,507,2.5 585,502,1")
K("l_brow", 484, "524,433,2 552,440,8 581,454,7 600,469,1.5")
# ---- hair tones inside the silhouette (soft-edged areas), then the typed locks, seams and highlight lines of
#   s09_rooftop_zoom_locks.py
K("h_brown", 484,
  "380,-60 540,-130 630,-130 640,40 650,180 640,300 628,400 620,470 580,440 540,400 500,440 470,540 400,570 330,570 "
  "180,420 180,130 300,40")
K("h_fr", 484, "470,300 560,280 640,300 650,400 648,500 617,473 590,445 545,370 515,430 464,445 440,400")
K("h_left", 484, "420,-20 330,60 190,150 190,420 270,560 390,560 372,430 350,330 362,220 400,110 450,20")
K("h_rim", 484, "1050,0 1100,80 1130,180 1142,300 1140,420 1142,520 1120,480 1100,400 1104,300 1090,190 1050,90")
K("h_low", 484, "1070,470 1075,560 1062,640 1040,720 1009,800 1000,850 960,830 920,800 930,700 950,600 935,500 965,470 "
                "1010,455 1040,460")
K("h_lock", 484, "387,542 400,585 418,625 451,700 480,758 497,792 512,833 505,915 536,928 578,956 660,975 640,868 589,800 522,700 470,610 430,500")
for _n, _tone, _af, _au, _al, _s in LOCKS:
    K(_n, 484, _s)
for _i, _s in enumerate(SEAMS):
    K("sm%d" % _i, 484, _s)
for _i, _s in enumerate(HIGHLIGHTS):
    K("hl%d" % _i, 484, _s)

_W470 = [
    "0,1150 0,900 0,680! 60,730 123,781! 91,721 57,636 20,500! 22,440 29,380 37,339!",
    "70,400 103,484! 88,380 76,276! 143,350 206,430 303,579 366,664 429,724!",
    "366,521 330,290! 600,545 851,659! 789,573 714,470 657,379 620,300 600,264 588,215 577,173!",
    "700,215 851,281 909,484! 916,440 905,390 895,340 925,315!",
    "940,330 965,370 994,401! 1000,380 1006,355 1014,325 1030,300!",
    "1057,321 1097,436 1133,650! 1129,493 1118,430 1114,387!",
    "1140,420 1160,450 1183,481! 1190,600 1196,760! 1160,880 1130,976!",
    "1215,900! 1220,960 1226,1020 1232,1080 1236,1150 1240,1250 1245,1400! 1245,1900! 300,1900!"]
K("win", 470, " ".join(_W470))
K_from("hair", 484, 470, {5: "1560,-345", 6: "1600,-155", 7: "1636,61", 8: "1655,262", 9: "1655,438", 10: "1648,560",
                           11: "1645,630", 12: "1628,540", 13: "1620,490", 14: "1600,540", 15: "1585,600",
                           16: "1570,700", 17: "1555,790", 18: "1535,900", 19: "1530,800", 20: "1522,860",
                           21: "1512,960", 22: "1490,1200"})
K_from("lit", 484, 470, {0: "470,650", 1: "500,625", 2: "600,612", 3: "700,610", 4: "800,625", 5: "900,640",
                          6: "1010,640", 7: "1130,628", 8: "1138,700", 9: "1140,850", 31: "467,720", 30: "462,800"})
K("tri", 470, "138,692! 250,676 358,666! 320,800 235,970! 170,820")
K("r_lash", 470, "738,518! 786,496 844,486 905,478 965,477 1040,481 1118,510! 1100,512 1040,497 965,500 880,503 800,514")
K("r_white", 470, "742,522! 800,514 880,503 965,500 1040,497 1100,512 1116,516! 1085,572 1000,597 900,598 800,584")
K("r_wl", 470, "832,558! 875,540 900,543 921,581 898,582 860,570")
K("r_wr", 470, "1030,529! 1063,540 1040,558 1002,570 1012,556 1022,542")
K("r_iris", 470, "962,540 1020,540")
K("r_hi", 470, "1010,514 1034,514")
K("r_low", 470, "760,570,1 844,592,6 940,601,7 1055,585,6 1112,540,1")
K("r_fold", 470, "732,490,1 800,473,7 860,462,8 960,458,6 1075,470,1")
K("r_bag", 470, "850,610,1 930,614,4 1000,612,4 1050,606,1")
K("r_brow", 470, "700,462,3 745,446,13 800,432,15 875,423,12 960,436,7 1067,442,2")
K("l_lash", 470, "18,500! 66,489 115,484 164,488 213,496 300,540! 262,516 213,508 150,500 80,503")
K("l_white", 470, "28,505! 80,503 150,500 213,508 262,516 302,545! 280,576 210,590 150,584 80,560")
K("l_wl", 470, "138,553! 161,551 197,578 184,581 168,574 154,568")
K("l_wr", 470, "280,548! 292,550 296,560 290,568 284,566 281,556")
K("l_iris", 470, "222,528 280,528")
K("l_hi", 470, "275,537 287,537")
K("l_low", 470, "60,556,1 150,584,5 215,592,6 300,568,1")
K("l_fold", 470, "80,425,1 160,440,7 232,458,1")
K("l_bag", 470, "98,594,1 164,601,4 262,597,1")
K("l_brow", 470, "0,385,3 70,395,12 140,405,12 195,412,2")

_W460 = [
    "200,1200 175,1080 140,1000 110,900 85,800 60,700 30,560 0,470 -30,330 -50,250 -60,200!",
    "-50,250 -40,300! -25,220 0,128! 150,250 345,388 545,530 750,700 858,852!",
    "805,700 742,500! 748,495 752,490! 745,455 735,420 680,345 640,290 545,195 450,50 430,-30!",
    "640,95 900,250 1185,375! 1186,374 1188,373 1190,372 1192,371!",
    "1240,386 1290,386 1338,398! 1339,397 1340,396 1341,395 1342,394!",
    "1345,430 1388,560 1435,726! 1420,570 1414,480 1415,442!",
    "1450,436 1510,443 1575,446! 1590,520 1610,610! 1640,700 1665,780!",
    "1670,800! 1700,870 1730,960 1760,1040 1790,1090 1800,1100 1810,1110! 1850,1900! 300,1900!"]
K("win", 460, " ".join(_W460))
K_from("lit", 484, 460, {0: "95,772", 1: "182,735", 2: "303,735", 3: "455,773", 4: "682,826", 5: "909,864",
                          6: "1152,871", 7: "1462,788", 8: "1500,900", 9: "1530,1100", 31: "70,860", 30: "55,1000"})
K("r_lash", 460, "742,436! 840,400 950,386 1050,378 1176,377 1305,386 1368,434! 1290,442 1170,424 1050,420 950,426 850,447")
K("r_white", 460, "738,565! 850,447 950,426 1050,420 1170,424 1290,442 1366,436! 1300,532 1180,668 1040,700 850,680")
K("r_iris", 460, "972,507 1155,507")
K("r_hi", 460, "1105,457 1160,457")
K("r_refl", 460, "985,530 1165,530")          # L's reflection: anchor and scale (radius 180 = the size it was typed at)
K("r_low", 460, "770,622,2 900,692,5 1060,700,6 1230,618,5 1362,440,2")
K("r_fold", 460, "700,395,4 840,378,20 1000,368,24 1120,368,20 1185,376,3")
K("r_bag", 460, "1050,728,1 1180,690,4 1270,632,5 1345,565,1")
K("r_brow", 460, "640,312,6 730,296,30 840,272,34 940,256,26 1030,262,12 1090,275,3")
K("r_wl", 460, "745,522! 790,530 815,580 822,640 790,655 752,610")
K("r_wr", 460, "1165,495! 1265,497 1245,555 1195,605 1120,645 1150,560")
# fine lower lashes at the outer end (460 only: they thin out to nothing by 465)
_LASHES = ["1190,683,1 1195,694,3 1198,704,0.5", "1215,672,1 1222,684,3 1226,694,0.5", "1240,660,1 1249,672,3 1254,682,0.5",
           "1264,645,1 1274,657,3 1280,667,0.5", "1287,628,1 1297,640,3 1303,649,0.5"]
for _i, _s in enumerate(_LASHES):
    K("ll%d" % _i, 460, _s)
    K_carry("ll%d" % _i, 460, 465, 0.0)
# the dark smudge under the inner corner of the eye (centre, a point on its rim; it is 0.4 as high as wide)
K("smudge", 460, "565,680 622,680")
K("smudge", 465, "670,655 740,655")
K("smudge", 470, "735,610 770,610")
K("st0", 460, "600,100,2 640,160,6 680,220,1")
K("st1", 460, "300,500,2 420,560,8 540,620,1")
K("st2", 460, "1400,420,2 1425,540,8 1440,650,1")
# the two triangles of skin between the blades beside the eye's outer end on 460 (a gap that "win" does not hold;
# it closes 461..464.5)
K("w2b", 460, "1400,225! 1445,270 1500,320 1540,360 1570,437! 1530,432! 1490,390 1400,386! 1362,265!")
_W465 = {}
_W465.update(_seg_over(15, "0,332 150,460 350,595 490,700 515,730"))
_W465.update(_seg_over(20, "330,450 215,318 745,405 945,685 932,625 905,540 880,440 820,362 740,280 670,220 630,180"))
_W465.update(_seg_over(31, "800,255 1085,440 1228,663 1180,520 1125,430 1080,370 1045,335"))
_W465.update(_seg_over(38, "1098,345 1100,385 1104,432 1110,385 1109,355 1108,340 1112,322"))
_W465.update(_seg_over(45, "1185,345 1250,520 1300,690 1305,540 1295,430 1290,370"))
_W465.update(_seg_over(51, "1300,385 1320,410 1340,435 1370,500 1395,570 1420,640 1435,730"))
_W465.update(_seg_over(58, "1438,740 1445,805 1450,870 1455,950 1460,1100 1470,1250 1480,1400 1480,1900 300,1900"))
K_from("win", 470, 465, _W465)
# the eye of 465: NARROW.  The lid's band is 30 px thick and its shadow hides the top third of the iris (r 112); the
# visible eye is a low wide shape: the bright inner patch, the foot of the iris with L, a bright sliver at the
# right; the lid's line runs on past the outer corner as a tail.
K("r_lash", 465, "738,585! 800,510 860,462 940,438 1060,436 1200,437 1290,442! 1230,468 1140,462 1040,460 940,464 850,505")
K("r_white", 465, "738,585! 850,505 940,464 1040,460 1140,462 1230,468 1285,455! 1255,560 1100,645 950,653 830,638")
K("r_iris", 465, "990,538 1094,538")
K("r_hi", 465, "1053,491 1081,491")
K("r_refl", 465, "961,539 1101,539")
K("r_low", 465, "740,600,1 842,641,4 950,654,5 1100,646,4 1262,548,1")
K("r_fold", 465, "850,408,1 930,402,4 1020,396,5 1110,390,5 1200,385,1")
K("r_bag", 465, "853,651,1 1009,665,3 1153,660,3 1205,638,1")
K("r_brow", 465, "700,385,4 780,368,24 870,355,30 960,342,26 1050,326,18 1130,308,3")
K("r_wl", 465, "753,566! 806,537 842,549 873,574 909,636 830,605")
K("r_wr", 465, "1109,541! 1140,545 1146,585 1122,615 1092,628 1108,585")
K("r_tail", 465, "1250,446,12 1295,441,9 1335,437,1")
K_carry("r_tail", 465, 460, 0.0)
K_carry("r_tail", 465, 470, 0.0)
# the darker band between the lower lid and the lit cheek (only the close-up shows it: its strength is keyed)
K("under", 460, "300,735 455,773 682,826 909,864 1152,871 1364,826 1462,788! 1540,600! 1440,640 1330,700 1180,745 1000,752 820,725 640,690 470,680")
# the typed strands of the close-up (s09_rooftop_zoom_fringe.py): keys on 460 / 465 / 470; a strand that is not typed
# on one of them is carried there by the camera with width 0
def _root(spec, e0, e1):
    P, C, E = pts(spec)
    if e0:
        d = P[0] - P[1]
        P = np.vstack([P[0] + d / (np.hypot(*d) + 1e-9) * max(160.0, 2.5 * E[0]), P])
        E, C = np.concatenate([[0.0], E]), np.concatenate([[False], C])
    if e1:
        d = P[-1] - P[-2]
        P = np.vstack([P, P[-1] + d / (np.hypot(*d) + 1e-9) * max(160.0, 2.5 * E[-1])])
        E, C = np.concatenate([E, [0.0]]), np.concatenate([C, [False]])
    return P, C, E


for _n, _tone, _side, _keys in STRANDS:
    _w = [pts(_v)[2] for _v in _keys.values()]
    _e0, _e1 = any(w[0] > 8.0 for w in _w), any(w[-1] > 8.0 for w in _w)
    for _f in sorted(_keys):
        K(_n, _f, _root(_keys[_f], _e0, _e1))
    for _f in (460, 465, 470):
        if _f not in _keys:
            K_carry(_n, min(_keys, key=lambda g: abs(g - _f)), _f, 0.0)
# thin dark strands that hang over the skin (typed on 470 and on 484)
K("st0", 470, "622,202,2 690,290,8 762,372,1")
K("st0", 484, "618,348,1 640,305,5 662,268,1")
K("st1", 470, "492,362,2 570,480,10 665,605,1")
K("st1", 484, "668,430,1 664,470,4 658,500,1")
K("st2", 470, "1042,380,2 1062,500,9 1076,622,1")
K("st2", 484, "948,436,1 940,490,5 928,545,1")

K("torso", 484,
  "540,848 421,860 263,884 100,958! 190,1000 240,1040 280,1080 300,1120 310,1160! 1400,1160! 1400,1100! 1330,1020 "
  "1290,985 1253,949 1210,900! 1158,844 1120,810 1095,792! 1060,830 1032,865 930,930")
K("wing", 484, "540,848! 421,860 263,884 100,958! 263,981 347,1023 453,1076! 520,1000 580,930")
K("gap", 484, "580,930! 640,950 700,1080 680,1120 560,1160! 500,1130 470,1100 453,1076")
K("collar", 484, "916,939! 975,900 1032,865 1065,828 1095,792! 1125,815 1158,844 1253,949! 1210,975 1158,1002 1053,1034 990,1060 940,1000")
K("fold0", 484, "1290,1010,1 1180,1050,9 1080,1100,1")
K("fold1", 484, "1300,1200,1 1250,1260,10 1220,1320,1")
K("fold2", 484, "1000,1260,1 980,1290,7 960,1320,1")
K("fold3", 484, "1100,1270,1 1090,1300,6 1080,1330,1")
K("torso", 499,
  "572,659 504,720 469,752 387,809! 427,830 433,894 459,959 491,1036 501,1090! 1150,1090! 1150,880! 1046,797 975,743 "
  "917,681 885,646! 865,617 846,578 820,572! 782,581 743,604 665,662")
K("wing", 499, "572,659! 504,720 469,752 387,809! 478,794 524,785 530,804! 560,760 595,707")
K("gap", 499, "595,707! 614,714 614,823 575,868 549,1030! 524,972 485,920 530,804")
K("collar", 499, "614,714! 665,662 743,604 782,581 820,572! 846,578 865,617 885,646! 859,649 807,659 749,688 691,733 640,749")
K("fold0", 499, "898,678,1 795,714,9 698,778,1")
K("fold1", 499, "1033,904,1 949,985,10 911,1075,1")
K("fold2", 499, "743,985,1 715,1020,7 691,1049,1")
K("fold3", 499, "846,996,1 830,1030,6 820,1066,1")

K("torso", 504,
  "481,508 460,542 439,583 410,642! 400,660 418,740 448,860 462,980 468,1100! 1100,1100! 1160,820! 1010,667 927,583 "
  "843,533 752,498! 735,470 715,440 710,421! 690,440 650,480 590,520")
K("wing", 504, "481,508! 460,542 439,583 410,642! 445,628 468,615 474,640! 490,590 500,540")
K("gap", 504, "500,540! 593,533 575,640 548,740 527,840! 500,790 470,700 474,640")
K("collar", 504, "593,533! 650,480 690,440 705,425 710,421! 735,470 745,490 752,498! 720,540 690,590 660,640 639,679 610,600")
K("fold0", 504, "860,658,1 793,733,9 727,833,1")
K("fold1", 504, "1010,833,1 927,883,10 900,925,1")
K("fold2", 504, "693,750,1 618,833,8 577,900,1")
K("fold3", 504, "760,958,1 720,1000,6 693,1025,1")
K("neck", 504, "505,470 535,502 575,490 610,450 620,470 615,500 593,533 575,580 548,640 520,600 500,540 490,500")
_H504 = {}
_H504.update(_seg_over(0, "505,8 570,22 625,55 665,100 692,150 710,200 719,245 720,280 716,305"))
_H504.update(_seg_over(9, "714,312 735,322 752,329 730,326 712,322"))
_H504.update(_seg_over(14, "708,345 705,360 702,372 699,384 696,396 694,384 692,390 690,396 688,402 687,406 685,410"))
_H504.update(_seg_over(25, "680,385 668,415 666,402 664,394 662,388 659,402 656,418 652,433"))
_H504.update(_seg_over(33, "450,468 446,486 438,470 432,480 426,462 420,470 416,452 410,458"))
_H504.update(_seg_over(41, "424,440 414,422 402,402 390,384 376,366 362,350 352,338"))
_H504.update(_seg_over(48, "350,372 347,355 345,340 344,330"))
_H504.update(_seg_over(52, "338,322 322,322 310,320 318,310 322,302 322,297 320,294 318,292"))
_H504.update(_seg_over(60, "318,292 305,288 295,283 287,280 298,274 306,270 310,266 312,264"))
_H504.update(_seg_over(68, "312,262 308,266 311,258 313,254 315,250 316,248"))
_H504.update(_seg_over(74, "316,246 312,240 309,234 307,230 306,226 310,222 316,218 322,214"))
_H504.update(_seg_over(82, "290,214 270,210 285,204 298,200 308,196 314,193 318,191 320,190 322,189"))
_H504.update(_seg_over(91, "318,188 298,180 280,174 265,170 285,160 305,150 322,140 336,130 346,122 354,114 360,108"))
_H504.update(_seg_over(102, "330,118 302,122 330,106 356,92"))
_H504.update(_seg_over(106, "390,60 430,32 468,14"))
K_from("hair", 499, 504, _H504)


_unify_corners()


# =====================================================================================
# DRAWING
# =====================================================================================
def _p(name, t, closed=True):
    return path(S(name, t), closed)


# how far down the lid's shadow reaches on the eyeball, as a fraction of the iris radius (keyed over the drawing time)
_LIDSH = Track([(455, 1.10), (460, 1.10), (465, 1.00), (470, 0.70), (484, 1.00), (509, 1.00)])


def _eye(c, t, P, side, refl=0.0):
    """One eye.  The opening is the SHADED white; the bright white is two typed patches low beside the iris
    (side + "_wl" / "_wr"); the iris is a disc that the lid's band and its soft shadow cut from above; the glint is
    a small soft oval."""
    wh = _p(side + "_white", t)
    fill(c, wh, P["wsh"])
    cx, cy, r = _circ(side + "_iris", t)
    with clip(c, wh):
        fill(c, circle(cx, cy, r), mix(P["iris"], "#000000", 0.15))
        # the dull red glow low in the iris: strong in the shadowed screen-left eye, faint in the other
        fill(c, circle(cx, cy, r), a=0.8 if side == "l" else ramp(t, 472.0, 480.0, 0.0, 0.45),
             shader=rad((cx - 0.2 * r, cy + 0.45 * r), r * (0.48 if side == "l" else 0.6),
                        [P["irisr"], P["irisr"] + (0,)]))
        fill(c, circle(cx, cy, r * 0.42), mix(P["iris"], "#000000", 0.4), blur=r * 0.08)
        refl = min(1.0, refl * 1.6)                  # L stays clear until 465 and is gone by 469
        if refl > 0.0 and (side + "_refl") in _SH:
            ax, ay, ar = _circ(side + "_refl", t)
            with clip(c, circle(cx, cy, r)):
                with layer(c, a=refl):
                    with xf(c, ax - 985.0 * ar / 180.0, ay - 530.0 * ar / 180.0, s=ar / 180.0):
                        draw_reflection(c)
        # the upper lid's shadow on the eyeball: a soft dark band under the lash (the first points of the opening
        # are its upper edge)
        Pw, Cw, _ = S(side + "_white", t)
        n = 7 if side == "r" else 6
        stroke(c, path((Pw[:n], Cw[:n], None), closed=False), mix(P["ink"], "#000000", 0.3), r * float(_LIDSH(t)),
               a=0.8, blur=r * 0.10)
        with clip(c, circle(cx, cy, r), diff_=True):
            for n in ("_wl", "_wr"):
                if (side + n) in _SH:
                    fill(c, _p(side + n, t), P["white"], blur=r * 0.008)
        # the glint: a small soft oval, over the shadow
        hx, hy, hr = _circ(side + "_hi", t)
        fill(c, ellipse(hx, hy, hr, hr * 0.74), P["hi"], blur=hr * 0.16)
    lk = mix(P["ink"], "#000000", 0.45 * ramp(t, 466.0, 472.0, 1.0, 0.0))     # the close-up's lid is black
    fill(c, _p(side + "_lash", t), lk)
    if (side + "_tail") in _SH:
        taper(c, S(side + "_tail", t), color=lk)
    # the crease above the lid: a soft grey line in the close-up, an inked line from 465 on
    fk = ramp(t, 460.0, 465.0, 0.0, 1.0) if side == "r" else 1.0
    taper(c, S(side + "_fold", t), color=mix(mix(P["skin"], P["ink"], 0.6), P["ink"], fk), a=0.8,
          blur=(1.0 - fk) * r * 0.012)
    for n in ("_low", "_bag"):
        taper(c, S(side + n, t), color=P["ink"], a={"_low": 0.85, "_bag": 0.3}[n])
    taper(c, S(side + "_brow", t), color=lk)
    if side == "r" and t < 465.0:
        for i in range(len(_LASHES)):
            taper(c, S("ll%d" % i, t), color=P["ink"], a=0.8)


def _tone(P, k):
    if k == "b":
        return P["hairb"]
    if k == "bd":
        return mix(P["hairb"], P["hairl"], 0.6)
    if k == "rr":
        return P["red"]
    if k == "d":
        return P["hairl"]
    if k == "dr":
        return mix(P["red"], P["hairl"], 0.6)
    if k == "k":
        return P["hairk"]
    if k == "m":
        return P["rim"]
    return P["hair"]


def _lock(c, t, P, name, tone, a_fill, a_under, a_lit):
    """One typed lock: root .. lit side .. TIP .. dark side .. root.  Fill, the dark underside along the second
    side (a soft band from that side 0.42 of the way to the first) and a lit edge along the first side.  The lock
    grows out of the mass: its tone fades in from the root over the first third of its length."""
    Q = S(name, t)[0]
    n = len(Q)
    m = (n - 1) // 2
    C = np.zeros(n, bool)
    C[m] = True
    col = _tone(P, tone)
    lock = path((Q, C, None), True)
    root = (Q[0] + Q[-1]) * 0.5
    tip = Q[m]
    p0, p1 = (float(root[0]), float(root[1])), (float(tip[0]), float(tip[1]))
    wid = float(np.hypot(*(Q[0] - Q[-1])))
    fill(c, lock, a=a_fill, shader=lin(p0, p1, [tuple(col[:3]) + (0,), col, col], [0.0, 0.35, 1.0]))
    A, B = Q[:m], Q[m + 1:]
    Ar = A[::-1]
    if a_under > 0.0:
        inner = B + (Ar - B) * 0.42
        U = np.vstack([tip[None], B, inner[::-1]])
        Cu = np.zeros(len(U), bool)
        Cu[0] = True
        dk = mix(col, P["hairk"], 0.6)
        with clip(c, lock):
            fill(c, path((U, Cu, None), True), a=a_under * a_fill, blur=max(1.0, wid * 0.06),
                 shader=lin(p0, p1, [tuple(dk[:3]) + (0,), dk, dk], [0.0, 0.4, 1.0]))
    if a_lit > 0.0:
        Br = B[::-1]
        L = np.vstack([A + (Br - A) * 0.14, tip[None]])[1:]
        wd = np.concatenate([np.hypot(*(Br - A).T) * 0.12, [0.6]])[1:]
        wd[0] = 0.5
        taper(c, (L, np.zeros(len(L), bool), wd), color=mix(col, P["pink"], 0.5), a=a_lit)


_TINT = Track([(455, [230.0, 620.0, 255.0, 255.0, 255.0]), (470, [230.0, 620.0, 255.0, 255.0, 255.0]),
               (484, [290.0, 620.0, 214.0, 128.0, 133.0]), (499, [180.0, 430.0, 240.0, 196.0, 192.0]),
               (509, [180.0, 430.0, 240.0, 196.0, 192.0])])


def _hair(c, t, P, sil, Mi):
    fill(c, sil, P["hair"])
    # the locks, seams and highlight lines typed on 484 belong to the bust: in the eye close-up the hair's interior
    # is the typed strands of s09_rooftop_zoom_fringe.py; the bust's interior comes in 467 .. 475
    kc = ramp(t, 467.0, 475.0, 0.0, 1.0)
    with clip(c, sil):
        if kc >= 1.0:
            _hair_in(c, t, P)
        elif kc > 0.0:
            with layer(c, a=kc):
                _hair_in(c, t, P)
        # the haze tint multiplies the whole hair (NOT inside the layer: a multiply over a layer's empty pixels
        # would paint them)
        tv = [float(v) for v in _TINT(t)]
        if min(tv[2:]) < 254.0:
            q0, q1 = Mi.mapXY(960.0, tv[0]), Mi.mapXY(960.0, tv[1])
            c.drawPaint(paint(shader=lin((q0.x(), q0.y()), (q1.x(), q1.y()),
                                         ["#ffffff", (int(tv[2]), int(tv[3]), int(tv[4]))]), blend="mul"))
        if kc > 0.0:
            for i in range(len(HIGHLIGHTS)):
                taper(c, S("hl%d" % i, t), color=P["pink"], a=kc)
    stroke(c, sil, mix(P["hairk"], P["hairl"], 0.3), 1.6, a=0.55, closed=True)


def _hair_in(c, t, P):
    fill(c, _p("h_rim", t), P["rim"], blur=8, a=0.7)
    fill(c, _p("h_brown", t), P["hairb"], blur=30)
    fill(c, _p("h_left", t), mix(P["hairb"], P["hairl"], 0.5), blur=22, a=0.4)
    fill(c, _p("h_fr", t), mix(P["hairb"], P["hairl"], 0.7), blur=14, a=0.7)
    for n, tone, af, au, al, _s in LOCKS:
        _lock(c, t, P, n, tone, af, au, al)
    fill(c, _p("h_low", t), P["hairl"], blur=14, a=0.55)       # the locks sink into dark tips at the lower right
    Lk = S("h_lock", t)[0]                                   # the left lock sinks into black-brown tips
    g0, g1 = (Lk[0] + Lk[14]) * 0.5, (Lk[4] + Lk[12]) * 0.5
    dk = mix(P["hairk"], "#1c1012", 0.4)
    fill(c, _p("h_lock", t), shader=lin((float(g0[0]), float(g0[1])), (float(g1[0]), float(g1[1])),
                                         [tuple(dk[:3]) + (0,), dk, dk], [0.0, 0.75, 1.0]))
    for i in range(len(SEAMS)):
        taper(c, S("sm%d" % i, t), color=mix(P["hairk"], P["hairl"], 0.3), a=0.6)


# screen height (px) at which the picture starts to darken downwards, keyed over the drawing time
_FALL_Y = Track([(455, 760.0), (470, 760.0), (484, 545.0), (499, 470.0), (509, 470.0)])


def _body(c, t, P, Mi, neck=None):
    tor, wing, collar = _p("torso", t), _p("wing", t), _p("collar", t)
    p0, p1 = Mi.mapXY(960.0, 640.0), Mi.mapXY(960.0, 1090.0)
    fall = lin((p0.x(), p0.y()), (p1.x(), p1.y()), ["#ffffff", "#7a7a7a"])
    q0, q1 = Mi.mapXY(960.0, _FALL_Y(t)), Mi.mapXY(960.0, _FALL_Y(t) + 500.0)
    ffall = lin((q0.x(), q0.y()), (q1.x(), q1.y()), ["#ffffff", "#666666"])
    fill(c, tor, P["shirt"])
    with clip(c, tor):
        fill(c, _p("gap", t), P["neck"])
        for i in range(4):
            taper(c, S("fold%d" % i, t), color=mix(P["shirtd"], P["line"], ramp(t, 484.0, 499.0, 0.2, 0.75)), a=0.9)
        c.drawPaint(paint(shader=fall, blend="mul"))
    # the neck is skin: shadowed, lit at the right, darkest under the chin; it darkens downwards like the face
    if neck is not None:                     # the bust's own neck (s09_rooftop_zoom_bust.py, 472 on)
        neck(c, t, P, Mi)
    else:
        neck = _p("neck", t)
        fill(c, neck, P["skin"])
        with clip(c, neck):
            fill(c, _p("nlit", t), P["lit"], blur=2.0)
            fill(c, _p("nsh", t), mix(P["skin"], P["ink"], 0.6), blur=3.0)
            for n in ("tn0", "tn1", "tn2"):
                taper(c, S(n, t), color=P["ink"], a=0.8)
            c.drawPaint(paint(shader=ffall, blend="mul"))
    fill(c, wing, mix(P["shirt"], "#ffffff", ramp(t, 484.0, 499.0, 0.45, 0.0)))
    fill(c, collar, mix(P["shirt"], "#ffffff", 0.12))
    with clip(c, union(wing, collar)):
        c.drawPaint(paint(shader=fall, blend="mul"))
    for n in (tor, wing, collar):
        stroke(c, n, P["line"], 2.2, closed=True)


def _offset(Q, E, k):
    """The centre line Q moved sideways by k times its width E (k > 0: to the right-hand side of the stroke)."""
    T = np.gradient(Q, axis=0)
    L = np.hypot(T[:, 0], T[:, 1]) + 1e-9
    N = np.stack([-T[:, 1] / L, T[:, 0] / L], 1)
    return Q + N * (k * E)[:, None]


def _strands(c, t, P, win, sil, ps):
    """The typed strands of the close-up (s09_rooftop_zoom_fringe.STRANDS): undersides and highlight lines inside
    the hair, then shadow wedges, dark strands and crimson blades over the skin.  ps = one screen pixel in head
    space.  After 470 every strand thins out (the fringe of 484 is the window's own)."""
    kf = ramp(t, 470.0, 477.0, 1.0, 0.0)
    if kf <= 0.0:
        return
    step = max(0.25, 1.5 * ps)
    crim = P["hair"]
    dark = mix(P["hair"], "#200006", 0.7)

    def get(name):
        Q, Cq, Eq = S(name, t)
        Eq = Eq * kf
        return (Q, Cq, Eq) if float(Eq.max()) > 0.5 * ps else None

    with clip(c, sil):
        with clip(c, win, diff_=True):
            for name, tone, side, _k in STRANDS:
                if tone == "u":
                    g = get(name)
                    if g is not None:
                        c.drawPath(taper_path(g, step=step), paint(dark, 0.85, blur=3.0 * ps))
            for name, tone, side, _k in STRANDS:
                if tone == "p":
                    g = get(name)
                    if g is not None:
                        c.drawPath(taper_path(g, step=step), paint(P["pink"], 0.95, blur=0.6 * ps))
            for name, tone, side, _k in STRANDS:
                if tone == "s":
                    g = get(name)
                    if g is not None:
                        c.drawPath(taper_path(g, step=step), paint(P["skin"], 1.0, blur=0.8 * ps))
    with clip(c, win):
        for name, tone, side, _k in STRANDS:
            if tone in ("g", "w"):
                g = get(name)
                if g is not None:
                    colg = mix(P["skin"], P["ink"], 0.3) if tone == "g" else mix(P["skin"], P["lit"], 0.55)
                    c.drawPath(taper_path(g, step=step), paint(colg, 0.9, blur=2.0 * ps))
    for name, tone, side, _k in STRANDS:
        if tone == "k":
            g = get(name)
            if g is not None:
                c.drawPath(taper_path(g, step=step), paint(P["hairk"], 0.95))
    for name, tone, side, _k in STRANDS:
        if tone in ("r", "rd"):
            g = get(name)
            if g is None:
                continue
            Q, Cq, Eq = g
            body = taper_path(g, step=step)
            c.drawPath(body, paint(crim if tone == "r" else mix(crim, dark, 0.45)))
            with clip(c, body):
                c.drawPath(taper_path((_offset(Q, Eq, 0.31 * side), Cq, Eq * 0.38), step=step),
                           paint(dark, 0.9, blur=1.0 * ps))
                c.drawPath(taper_path((_offset(Q, Eq, -0.40 * side), Cq, Eq * 0.07), step=step),
                           paint(mix(crim, P["pink"], 0.4), 0.7))


def draw_light(c, t, ctx=None, refl=0.0, body=1.0, patch=None):
    if t >= _bust.T0 + 1.0:
        _bust.draw_bust(c, t, ctx, body=body, patch=patch)
        return
    _draw_closeup(c, t, ctx, refl, body, patch)
    if t >= _bust.T0:
        with layer(c, a=0.65):
            _bust.draw_bust(c, t, ctx, body=body, patch=None)


def _draw_closeup(c, t, ctx=None, refl=0.0, body=1.0, patch=None):
    """The eye close-up's drawing (455 .. 471, and under the bust on the hand-over frame 472)."""
    P = pal(t)
    M = head_m(t)
    inv = skia.Matrix()
    M.invert(inv)
    with xf(c, m=M):
        sil0 = _p("hair", t)
        kh = ramp(t, 466.0, 470.0, 0.0, 1.0)                # the gaps between the right locks open 466 .. 470
        sil = sil0
        if kh > 0.0:
            for n in ("hole0", "hole1"):
                Q, Cq, _e = S(n, t)
                ctr = Q.mean(0)
                sil = diff(sil, path((ctr + (Q - ctr) * kh, Cq, None), True))
        if patch is not None:
            zone = skia.Path()
            pt = skia.Paint(Style=skia.Paint.kStroke_Style, StrokeWidth=110.0)
            pt.setStrokeJoin(skia.Paint.kRound_Join)
            pt.getFillPath(sil0, zone)
            with clip(c, union(zone, sil0)):
                with xf(c, m=inv):
                    patch()
        fill(c, sil, P["hairl"])                                   # the hair behind the neck
        if body >= 1.0:
            _body(c, t, P, inv)
        elif body > 0.0:
            with layer(c, a=body):
                _body(c, t, P, inv)
        face = _p("face", t)
        fill(c, face, P["skin"])
        with clip(c, face):
            fill(c, _p("fsh", t), mix(P["skin"], P["ink"], 0.6), blur=16.0, a=ramp(t, 468.0, 478.0, 0.0, 0.55))
            for n in ("fsh2", "fsh3"):
                fill(c, _p(n, t), mix(P["skin"], P["ink"], 0.6), blur=6.0, a=ramp(t, 468.0, 478.0, 0.0, 0.8))
            ua = ramp(t, 462.0, 475.0, 0.6, 0.0)
            if ua > 0.0:
                fill(c, _p("under", t), "#463c40", a=ua, blur=3.0)
            fill(c, _p("lit", t), P["lit"])
            fill(c, _p("tri", t), P["lit"])
            fill(c, _p("nostril", t), P["skin"], blur=0.7)
            fill(c, _p("lipsh", t), mix(P["skin"], P["lit"], 0.45), blur=2.5)
            taper(c, S("nose", t), color=P["ink"], a=0.8)
            taper(c, S("mouth", t), color=P["ink"], a=0.85)
            taper(c, S("lip", t), color=P["ink"], a=0.6)
            sk = ramp(t, 470.0, 478.0, 1.0, 0.0)             # the dark smudge under the eye's inner corner
            if sk > 0.0:
                mx, my, mr = _circ("smudge", t)
                fill(c, ellipse(mx, my, mr, mr * 0.4), mix(P["skin"], P["ink"], 0.55), a=0.5 * sk, blur=mr * 0.16)
            _eye(c, t, P, "l")
            _eye(c, t, P, "r", refl)
        q0, q1 = inv.mapXY(960.0, _FALL_Y(t)), inv.mapXY(960.0, _FALL_Y(t) + 500.0)
        with clip(c, face):
            c.drawPaint(paint(shader=lin((q0.x(), q0.y()), (q1.x(), q1.y()), ["#ffffff", "#666666"]), blend="mul"))
        stroke(c, face, P["ink"], 2.0, a=0.6, closed=True)
        kb = ramp(t, 461.0, 464.5, 1.0, 0.0)                # the close-up's own gap of skin closes by 464
        win = _p("win", t)
        if kb > 0.0:
            Q, Cq, _e = S("w2b", t)
            ctr = Q.mean(0)
            win = union(win, path((ctr + (Q - ctr) * kb, Cq, None), True))
        with clip(c, win, diff_=True):
            _hair(c, t, P, sil, inv)
        _strands(c, t, P, win, sil, 1.0 / math.hypot(M.getScaleX(), M.getSkewY()))
        ka = ramp(t, 476.0, 483.0, 0.0, 0.9) * ramp(t, 487.0, 496.0, 1.0, 0.0)
        if ka > 0.0:
            for n in ("spk1", "spk2", "spk3", "spk4"):
                taper(c, S(n, t), color=mix(P["hairk"], P["hairl"], 0.4), a=ka)
        taper(c, S("spk5", t), color=mix(P["hairl"], P["hair"], 0.25),
              a=ramp(t, 468.0, 474.0, 0.0, 0.85) * ramp(t, 487.0, 496.0, 1.0, 0.0))
        ks = ramp(t, 465.0, 469.0, 0.0, 1.0)                # the bust's thin strands come in after the close-up
        if ks > 0.0:
            for n in ("st0", "st1", "st2"):
                taper(c, S(n, t), color=mix(P["hairk"], P["hairl"], 0.5), a=ks)


from . import s09_rooftop_zoom_bust9 as _bust
_eye6 = _eye; from .s09_rooftop_zoom_eye9 import eye as _eye
