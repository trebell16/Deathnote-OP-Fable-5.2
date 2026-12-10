"""Shot 9, drawings 499..559: where things are on each drawing (numbers only, no art). city_h2(t)       3x3 transform of the far city, master space (frame 499) -> screen, for drawing time t <= 539 city_hb(t)       the same for the second city view (master = frame 549), drawing times 544..559 fig_m(t)         3x3 transform of Light's figure, frame-519 pixels -> screen draw_block(c, t) Light's rooftop block (two plain faces with a gradient) chained here from drawing to drawing. Between two drawings (the two blend frames after each hold) corner points are interpolated."""
import math

from dn import *
import numpy as np
import skia

from .s09_rooftop_cam import KEY_H, h_apply, pin4
from .s09_rooftop_city import Face, draw_sky, draw_city, draw_haze
from .s09_rooftop_util import h_of, hmat, seg_cam

__all__ = ["city_h2", "city_hb", "fig_m", "fig_h", "el_m", "draw_block", "BLOCKS", "CITY_H", "CITY_HB", "FIG_H", "EL_H", "blend_h", "draw_far", "sweep_m", "hang_m"]

_I = np.eye(3)
_inv = np.linalg.inv


def _a(v6):
    """affine (a, b, c, d, e, f) -> 3x3"""
    return np.array([[v6[0], v6[1], v6[2]], [v6[3], v6[4], v6[5]], [0, 0, 1.0]])


# ------------------------------------------------------------------------------------------- far city
_C = {  # (from drawing, to drawing): 8 numbers of the 3x3 transform
    (499, 504): (1.094552, 0.09456783, -119.486, -0.0294057, 1.085072, -40.86182, 3.691918e-05, 4.950524e-05),
    (509, 504): (0.957468, -0.0775942, 55.3036, 0.02729035, 0.9401422, 42.4011, -1.102483e-05, -4.69578e-05),
    (509, 514): (1.046549, 0.08942517, -53.46106, -0.01917349, 1.078367, -80.42776, 4.645999e-06, 7.313655e-05),
    (519, 514): (1.005079, -0.07523939, -12.34204, 0.005932267, 0.9284683, 108.4094, 2.249549e-05, -8.774196e-05),
    (519, 524): (0.9284124, 0.03245343, 96.21986, 0.005725541, 1.017756, -89.62988, -5.555895e-05, 6.702234e-05),
    (529, 524): (1.117389, 0.002472983, -139.2303, -0.00017088, 1.024153, 48.26578, 6.943283e-05, -3.611798e-05),
    (529, 534): (0.9281902, -0.01795906, 106.8575, 0.01900327, 0.9601097, -35.94988, -3.869056e-05, 1.100981e-05),
    (539, 534): (1.039063, -0.002544569, -91.61245, -0.03095717, 0.9897068, 29.90822, 6.970764e-06, -3.463416e-05),
    (549, 544): (1.03198, 0.02479866, -65.79863, 0.01481474, 1.01502, -24.99725, 2.765436e-05, 1.34779e-06),
    (549, 554): (1.04189, -0.1390255, 45.69936, 0.03199746, 0.971467, -67.00518, -4.733691e-07, -6.829315e-05),
    (559, 554): (1.038827, -0.007182447, -25.27783, 0.02280135, 1.057496, -42.34146, -8.443265e-09, -1.586933e-09),
}


def _c(a, b):
    return h_of(_C[(a, b)])


CITY_H = {k: KEY_H[k] for k in KEY_H}
CITY_H[504] = _c(499, 504) @ CITY_H[499]
CITY_H[509] = _inv(_c(509, 504)) @ CITY_H[504]
CITY_H[514] = _c(509, 514) @ CITY_H[509]
CITY_H[519] = _inv(_c(519, 514)) @ CITY_H[514]
CITY_H[524] = _c(519, 524) @ CITY_H[519]
CITY_H[529] = _inv(_c(529, 524)) @ CITY_H[524]
CITY_H[534] = _c(529, 534) @ CITY_H[529]
CITY_H[539] = _inv(_c(539, 534)) @ CITY_H[534]
# second view (the towers at the upper left behind L's head): master = frame 549
CITY_HB = {549: _I.copy()}
CITY_HB[544] = _c(549, 544)
CITY_HB[554] = _c(549, 554)
CITY_HB[559] = _inv(_c(559, 554)) @ CITY_HB[554]

_G4 = np.array([(200.0, 100.0), (1720.0, 100.0), (1720.0, 980.0), (200.0, 980.0)])


def blend_h(Ha, Hb, u, pts=_G4):
    """In-between of two transforms: blend where they send four points, then pin (stays a proper 2D pin)."""
    if u <= 0.0:
        return Ha
    if u >= 1.0:
        return Hb
    return pin4(pts, h_apply(Ha, pts) * (1 - u) + h_apply(Hb, pts) * u)


def _at(table, t, pts=_G4):
    ks = sorted(table)
    if t <= ks[0]:
        return table[ks[0]]
    if t >= ks[-1]:
        return table[ks[-1]]
    i = int(np.searchsorted(ks, t, side="right") - 1)
    a, b = ks[i], ks[i + 1]
    return blend_h(table[a], table[b], (t - a) / float(b - a), pts)


def city_h2(t):
    return _at(CITY_H, t)


def city_hb(t):
    return _at(CITY_HB, t)


# ------------------------------------------------------------------------------------------- Light's figure
_L = {  # (from drawing, to drawing): affine of the figure
    (519, 514): (1.26378, 0.07594578, -158.5645, -0.1417592, 1.544096, 61.86724),
    (519, 524): (0.7498852, 0.02563691, 172.9827, -0.0004359536, 0.8145675, 12.65045),
    (509, 504): (1.343816, 0.07768339, -93.06184, -0.07768339, 1.343816, 77.72317),
    (509, 514): (0.9205045, 0.04180287, 59.87518, -0.03382247, 1.030725, -45.82911),
    (529, 524): (1.272542, 0.05739697, -218.5832, -0.1165799, 1.273656, 50.36156),
    (529, 534): (0.6524583, 0.004822939, 259.4872, 0.02539167, 0.6899336, 4.84798),
    (539, 534): (1.213256, -0.06554719, -206.3023, -0.0669345, 1.097358, 46.14697),
    (539, 544): (1.057104, 0.1723916, 31.74773, -0.1723916, 1.057104, 114.281),
    (549, 544): (1.080141, 0.0009964341, -131.5588, -0.0009964341, 1.080141, 0.4611234),
    (549, 554): (0.7674336, -0.0002000064, 242.9374, 0.0002000064, 0.7674336, 7.879379),
    (559, 554): (1.065121, -0.02804228, -97.40848, 0.02804228, 1.065121, -20.26913),
}


def _l(a, b):
    return _a(_L[(a, b)])


FIG_H = {519: _I.copy()}
FIG_H[514] = _l(519, 514)
FIG_H[509] = _inv(_l(509, 514)) @ FIG_H[514]
FIG_H[504] = _l(509, 504) @ FIG_H[509]
FIG_H[524] = _l(519, 524)
FIG_H[529] = _inv(_l(529, 524)) @ FIG_H[524]
FIG_H[534] = _l(529, 534) @ FIG_H[529]
FIG_H[539] = _inv(_l(539, 534)) @ FIG_H[534]
FIG_H[544] = _l(539, 544) @ FIG_H[539]
FIG_H[549] = _inv(_l(549, 544)) @ FIG_H[544]
FIG_H[554] = _l(549, 554) @ FIG_H[549]
FIG_H[559] = _inv(_l(559, 554)) @ FIG_H[554]

def _fit_sim(src, dst):
    """Least-squares similarity (3x3) carrying the art points src onto the screen points dst."""
    A, b = [], []
    for (x, y), (u, v) in zip(src, dst):
        A.append([x, -y, 1.0, 0.0])
        b.append(u)
        A.append([y, x, 0.0, 1.0])
        b.append(v)
    p, q, tx, ty = np.linalg.lstsq(np.array(A, float), np.array(b, float), rcond=None)[0]
    return np.array([[p, -q, tx], [q, p, ty], [0, 0, 1.0]])


_FIG_LM = [(480, -28), (497, 156), (715, 548), (870, 1150)]        # top of the hair, chin, right hem corner, ankle
_FIG_LM2 = [(497, 156), (441, 204), (641, 174), (790, 545)]        # chin, left and right shoulder, right cuff
FIG_H[509] = _fit_sim(_FIG_LM2, [(437, 316), (347, 408), (747, 383), (991, 978)])
FIG_H[514] = _fit_sim(_FIG_LM2, [(460, 248), (398, 318), (657, 265), (895, 823)])
FIG_H[504] = _l(509, 504) @ FIG_H[509]
FIG_H[549] = _fit_sim(_FIG_LM, [(821, 26), (840, 75), (912, 222), (967, 421)])
FIG_H[554] = _fit_sim(_FIG_LM, [(882, 21), (891, 62), (938, 203), (994, 376)])
FIG_H[559] = _fit_sim(_FIG_LM, [(931, 15), (936, 56), (986, 191), (1031, 344)])
# 544: only the top of his hair shows above L's head (766,28): scale and tilt half way between 539 and 549
_s0, _s1 = [math.sqrt(abs(np.linalg.det(FIG_H[k][:2, :2]))) for k in (539, 549)]
_r0, _r1 = [math.atan2(FIG_H[k][1, 0], FIG_H[k][0, 0]) for k in (539, 549)]
_s, _r = math.sqrt(_s0 * _s1), 0.5 * (_r0 + _r1)
_p, _q = _s * math.cos(_r), _s * math.sin(_r)
FIG_H[544] = np.array([[_p, -_q, 766.0 - (_p * 480.0 - _q * -28.0)], [_q, _p, 28.0 - (_q * 480.0 + _p * -28.0)], [0, 0, 1.0]])

_FIGPTS = np.array([(430.0, 0.0), (900.0, 100.0), (950.0, 1200.0), (480.0, 1000.0)])


def fig_h(t):
    return _at(FIG_H, t, _FIGPTS)


def fig_m(t):
    return hmat(fig_h(t))


# ------------------------------------------------------------------------------------------- L from behind
_E = {  # (from drawing, to drawing): affine of L's head and shoulders
    (539, 534): (1.254686, 0.1725921, 484.5087, -0.1725921, 1.254686, 156.1959),
    (539, 544): (1.12009, -0.0410026, -651.1965, 0.0410026, 1.12009, 1.148783),
    (549, 544): (1.148, -0.1971144, 193.5844, 0.09045019, 1.262554, -1.397834),
    (549, 554): (0.7758187, -0.00998392, 15.98781, 0.02460711, 1.008487, -12.94512),
    (559, 554): (1.013885, -0.03228234, 88.29188, 0.03228234, 1.013885, -18.65733),
}
EL_H = {549: _I.copy()}
EL_H[544] = _a(_E[(549, 544)])
EL_H[539] = _inv(_a(_E[(539, 544)])) @ EL_H[544]
EL_H[534] = _a(_E[(539, 534)]) @ EL_H[539]
EL_H[554] = seg_cam((562, 106), (550, 631), (472, 122), (465, 522))
EL_H[559] = seg_cam((562, 106), (550, 631), (384, 122), (392, 440))
EL_H[539] = seg_cam((20, 340), (636, 650), (740, 400), (1650, 650))
EL_H[534] = seg_cam((20, 340), (636, 650), (1460, 330), (2370, 580))
# before 534 L is out of frame at the right: he comes in along the move 534 <- 539 continued one step back
EL_H[529] = EL_H[534] @ _inv(EL_H[539]) @ EL_H[534]
_ELPTS = np.array([(0.0, 0.0), (700.0, 0.0), (1000.0, 1000.0), (0.0, 900.0)])


def el_m(t):
    return hmat(_at(EL_H, t, _ELPTS))


def sweep_m(t):
    """Matrix for art typed on drawing 539 that travels with L (frame-539 pixels -> screen at time t)."""
    return hmat(_at(EL_H, t, _ELPTS) @ _inv(EL_H[539]))


def hang_m(t):
    """Matrix for art typed on drawing 534 that travels with L (frame-534 pixels -> screen at time t)."""
    return hmat(_at(EL_H, t, _ELPTS) @ _inv(EL_H[534]))


BLOCKS = {
    509: {"top": (((1320, 678), (2400, 1024), (900, 2600), (-600, 1408)), (1320, 678, 1880, 678, (125, 122, 125), (44, 43, 45)))},
    514: {"top": (((1143, 573), (2400, 913), (900, 2500), (-600, 1277)), (1143, 573, 1823, 573, (144, 140, 144), (54, 52, 55)))},
    519: {"top": (((998, 477), (2350, 811), (800, 2300), (-200, 982)), (998, 477, 1778, 477, (164, 160, 165), (66, 64, 67)))},
    524: {"top": (((972, 438), (2139, 752), (5, 1875), (60, 795)), (972, 438, 1802, 438, (168, 165, 171), (76, 73, 77))),
          "f1": (((5, 1875), (2139, 752), (2200, 1500), (5, 2400)), (1900, 1080, 1700, 930, (14, 14, 14), (28, 27, 29)))},
    529: {"top": (((948, 398), (1975, 696), (173, 1420), (225, 652)), (948, 398, 1768, 398, (182, 178, 186), (76, 73, 77))),
          "f1": (((173, 1420), (1975, 696), (2000, 1500), (173, 2200)), (1800, 1080, 1500, 880, (16, 16, 16), (34, 33, 35)))},
    534: {"top": (((915, 354), (1790, 655), (352, 1313), (402, 520)), (915, 354, 1765, 354, (192, 187, 195), (64, 62, 65))),
          "f1": (((352, 1313), (1790, 655), (1800, 1400), (352, 2400)), (1700, 1080, 1500, 780, (20, 20, 21), (34, 33, 35)))},
    539: {"top": (((727, 398), (1650, 595), (402, 1025), (525, 465)), (727, 398, 1427, 398, (152, 149, 155), (48, 47, 50))),
          "f1": (((402, 1025), (1650, 595), (1700, 1300), (397, 1300)), (900, 1080, 1000, 820, (18, 17, 20), (60, 59, 62)))},
    544: {"top": (((1090, 290), (1518, 537), (304, 923), (600, 440)), (1050, 330, 1650, 330, (190, 185, 194), (120, 117, 123))),
          "f1": (((304, 923), (1518, 537), (1570, 1300), (313, 1300)), (1500, 1050, 1100, 650, (21, 21, 21), (62, 62, 64)))},
    549: {"top": (((1173, 252), (1372, 507), (497, 743), (757, 372)), (1040, 330, 1490, 330, (188, 183, 191), (146, 143, 149))),
          "f1": (((497, 743), (1372, 507), (1519, 1300), (350, 1300)), (1400, 1060, 950, 620, (22, 22, 22), (68, 68, 71)))},
    554: {"top": (((1204, 237), (1357, 472), (470, 696), (805, 345)), (1080, 310, 1600, 310, (188, 183, 192), (132, 130, 136))),
          "f1": (((470, 696), (1357, 472), (1600, 1300), (400, 1300)), (1400, 1080, 900, 600, (21, 21, 21), (68, 67, 70)))},
    559: {"top": (((1235, 228), (1332, 438), (590, 618), (849, 324)), (1060, 350, 1660, 350, (188, 183, 191), (140, 137, 144))),
          "f1": (((590, 618), (1332, 438), (1740, 1290), (815, 1295)), (1250, 1100, 950, 540, (26, 26, 26), (68, 67, 71)))},
}
# 504: the block is just entering at the lower right; continue the move 514 -> 509 one step back
_S504 = (BLOCKS[509]["top"][0][0][0] - BLOCKS[514]["top"][0][0][0], BLOCKS[509]["top"][0][0][1] - BLOCKS[514]["top"][0][0][1])
_G509 = BLOCKS[509]["top"][1]
BLOCKS[504] = {"top": (tuple((2 * a[0] - b[0], 2 * a[1] - b[1]) for a, b in zip(BLOCKS[509]["top"][0], BLOCKS[514]["top"][0])),
                       (_G509[0] + _S504[0], _G509[1] + _S504[1], _G509[2] + _S504[0], _G509[3] + _S504[1], _G509[4], _G509[5]))}
_BK = sorted(BLOCKS)


def _face_at(name, t):
    """(corners (4, 2), gradient tuple) of a face at drawing time t, or None."""
    if t <= _BK[0]:
        a = b = _BK[0]
    elif t >= _BK[-1]:
        a = b = _BK[-1]
    else:
        i = int(np.searchsorted(_BK, t, side="right") - 1)
        a, b = _BK[i], _BK[i + 1]
    fa, fb = BLOCKS[a].get(name), BLOCKS[b].get(name)
    if fa is None and fb is None:
        return None
    if fa is None or fb is None or a == b:
        f_ = fa or fb
        return np.array(f_[0], float), f_[1]
    u = (t - a) / float(b - a)
    P = np.array(fa[0], float) * (1 - u) + np.array(fb[0], float) * u
    ga, gb = fa[1], fb[1]
    g = tuple(ga[k] * (1 - u) + gb[k] * u for k in range(4)) + (tuple(np.array(ga[4]) * (1 - u) + np.array(gb[4]) * u),
                                                              tuple(np.array(ga[5]) * (1 - u) + np.array(gb[5]) * u))
    return P, g


def _poly(P):
    p = skia.Path()
    p.moveTo(float(P[0][0]), float(P[0][1]))
    for q in P[1:]:
        p.lineTo(float(q[0]), float(q[1]))
    p.close()
    return p


def draw_block(c, t):
    """Light's block at drawing time t: dark side face, lit top with its gradient and a soft sheen."""
    if t < 501.5:
        return
    for name in ("f1", "top"):
        fc = _face_at(name, t)
        if fc is None:
            continue
        P, g = fc
        pth = _poly(P)
        c0 = tuple(int(round(v)) for v in g[4])
        c1 = tuple(int(round(v)) for v in g[5])
        if name == "top":      # round gradient: tone 0 at the centre, tone 1 at the distance of (x1, y1) and beyond
            sh = rad((g[0], g[1]), max(1.0, math.hypot(g[2] - g[0], g[3] - g[1])), [c0, c1])
        else:
            sh = lin((g[0], g[1]), (g[2], g[3]), [c0, c1])
        fill(c, pth, shader=sh, blur=1.2)
        if name == "top":
            with clip(c, pth):
                # sheen: a little lighter toward the far corner, and faint streaks running to the near edge
                A, B, C_, D = P
                fill(c, _poly([A, A + (B - A) * 0.45, A + (C_ - A) * 0.3, A + (D - A) * 0.6]), "#ffffff", a=0.06, blur=40)
                for k in range(9):
                    u = (k + 0.5) / 9.0
                    p0 = D + (A - D) * u if k % 2 else A + (B - A) * u
                    p1 = D + (C_ - D) * u if k % 2 else D + (C_ - D) * (0.3 + 0.7 * u)
                    q0 = p0 + (p1 - p0) * 0.15
                    q1 = p0 + (p1 - p0) * 0.9
                    w = 10.0 + 14.0 * rnd("s09streak", k)
                    stroke(c, line(q0[0], q0[1], q1[0], q1[1]), "#ffffff" if k % 3 else "#000000", w, a=0.035, blur=8)


def _row(tag, x0, x1, ytop, wid, pitch, lit, dark, rows, tall=0.18, prof=None, p=(0.78, 0.92)):
    rg = rng_for("s09field", tag)
    out = []
    x = float(x0)
    i = 0
    while x < x1:
        w = rg.uniform(*wid)
        y = rg.uniform(*ytop) - (rg.uniform(120, 320) if rg.rand() < tall else 0.0)
        if prof is not None:
            y = float(np.interp(x + 0.5 * w, [q[0] for q in prof], [q[1] for q in prof])) + rg.uniform(-22, 22)
        tilt = rg.uniform(-0.05, 0.05)
        pt = rg.uniform(*pitch)
        cols = max(3, int(w / (pt * 1.5)))
        sw = w * rg.uniform(0.16, 0.26)                       # shaded side wall at the left of the lit one
        out.append(Face("%s_s%d" % (tag, i), 499, (x, y + rg.uniform(4, 14)), (x + sw, y), pt, 2, rows, mix(dark, "#000000", 0.25),
                        mix(dark, "#000000", 0.55), seed=i, p=0.5, run=0.9, specks=0))
        out.append(Face("%s_%d" % (tag, i), 499, (x + sw, y), (x + sw + w, y + tilt * w), pt, cols, rows, mix(lit, "#ffffff", rg.uniform(-0.04, 0.05)),
                        dark, seed=i, p=rg.uniform(*p), run=rg.uniform(0.25, 0.5), thick=rg.uniform(0.40, 0.48),
                        strips=tuple(range(3, cols, 4)) if rg.rand() < 0.4 else (), specks=int(rg.uniform(2, 14))))
        x += sw + w + rg.uniform(-20, -3)         # walls overlap: no sky slits between them
        i += 1
    return out


SKY_A = [(-2300, 700), (-1100, 730), (-500, 700), (-430, 570), (240, 560), (300, 470), (600, 460), (640, 400), (780, 380)]
FIELD_A = (_row("a1", -2300, 780, (250, 430), (150, 300), (11, 14), "#8d887c", "#57524a", 150, tall=0.0, prof=SKY_A, p=(0.6, 0.8))
           + _row("a2", -2200, 2300, (700, 980), (240, 430), (10, 13), "#6c675d", "#4a453e", 170, tall=0.0, p=(0.55, 0.75))
           + _row("a3", -2100, 2400, (1350, 1750), (340, 600), (12, 15), "#5a554c", "#3b3731", 150, p=(0.55, 0.75)))
# second view: the sky stays open at the upper left as far as master x about 900 (559: yellow over x 250..900)
SKY_B = [(-500, 250), (240, 230), (300, 170), (860, 200), (900, 120)]
FIELD_B = (_row("b0", -500, 900, (150, 330), (150, 280), (11, 14), "#857f73", "#57524a", 150, tall=0.0, prof=SKY_B, p=(0.6, 0.8))
           + _row("b1", 880, 2300, (-260, -40), (150, 300), (11, 14), "#7b766b", "#4e4942", 160, p=(0.6, 0.8))
           + _row("b2", -500, 2400, (300, 560), (260, 460), (11, 14), "#676258", "#433f38", 160, tall=0.0, p=(0.55, 0.75)))


def _ground(c, H, y_top, x0=-6000):
    """Everything below the skyline is city: a dark ground behind the towers so that no sky shows between them."""
    c.save()
    c.concat(hmat(H))
    c.drawRect(skia.Rect.MakeLTRB(x0, y_top, 8000, 9000), paint("#57524a"))
    c.restore()


def _veil(c):
    """Dusk haze over the city: a warm veil, strongest toward the top of the frame where the sun is behind it, and
    a few wide soft dark bands (the shaded sides of towers) so that the walls do not read as one flat pattern."""
    c.drawPaint(paint(shader=lin((0, 0), (0, 1080), ["#c8b89a40", "#b0a48c2c", "#8a826f18", "#6a645600"], [0, 0.35, 0.7, 1.0]),
                      blend="srcatop"))
    c.drawPaint(paint("#1c1915", a=0.16, blend="srcatop"))


def _bands(c, H, tag, x0, x1, n):
    """Wide soft dark vertical bands in master space (they converge with the towers)."""
    rg = rng_for("s09bands", tag)
    c.save()
    c.concat(hmat(H))
    for i in range(n):
        x = x0 + (x1 - x0) * (i + rg.uniform(0.2, 0.8)) / n
        w = rg.uniform(30, 80)
        c.drawRect(skia.Rect.MakeLTRB(x, -400, x + w, 2600), paint("#1a1714", a=rg.uniform(0.18, 0.34), blur=14, blend="srcatop"))
    c.restore()


def draw_far(c, t, H=None):
    if t < 541.5:
        H = city_h2(t) if H is None else H
        draw_sky(c, H)
        with layer(c, blur=2.8):
            _ground(c, H, 770.0)
            _ground(c, H, 430.0, 850)
            _ground(c, H, 215.0, 1245)
            for fc in FIELD_A:
                fc.draw(c, H)
            draw_city(c, H)
            _bands(c, H, "a", -2200, 2300, 26)
            _veil(c)
            draw_haze(c)
            c.drawPaint(paint(shader=lin((0, 0), (0, 1080), ["#a0988200", "#a0988226", "#a098822e"], [0, 0.5, 1.0]), blend="srcatop"))
            c.drawPaint(paint(shader=lin((0, 0), (1300, 0), ["#b4a88e2a", "#b4a88e00"]), blend="srcatop"))
            k = ramp(t, 499.0, 514.0, 0.0, 1.0)            # from 504 on the right half lies in shade (519: 15 levels)
            if k > 0.0:
                c.drawPaint(paint(shader=lin((1000, 0), (1920, 0), ["#14110e00", col("#14110e", 0.17 * k)]), blend="srcatop"))
    else:
        H = city_hb(t)
        c.drawPaint(paint(shader=lin((0, 0), (0, 420), ["#fddca8", "#fed67f", "#fdcf86"], [0, 0.55, 1.0])))
        with layer(c, a=0.8, blur=30.0):
            for fc in FIELD_B[1::2]:
                c.drawPath(_poly(fc.outline(H)), paint("#ffe9a0"))
        with layer(c, blur=2.8):
            _ground(c, H, 420.0)
            for fc in FIELD_B:
                fc.draw(c, H)
            _bands(c, H, "b", -500, 2400, 18)
            _veil(c)
            draw_haze(c)
