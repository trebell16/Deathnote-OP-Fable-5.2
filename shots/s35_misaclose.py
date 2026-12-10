"""Shot 35 (frames 3798..3892): close-up of Misa in the rain at night; her head slides in from the right, then she lifts it, her eyes rise and her lips part. (hair, eyes), pose B from 3880."""
import math
import os

from dn import *
import numpy as np
import skia

from .s35_misaclose_keys import Pose, BAD, PT, to_b, OFF4, tps, TM
from .s35_misaclose_face import draw_skin, draw_features, draw_collar
from .s35_misaclose_locks2 import draw_back, draw_front    # old hair: from .s35_misaclose_locks import draw_back, draw_front


F0, F1 = 3798, 3892
HOLDS = [(3798, 3801), (3804, 3806), (3809, 3813), (3816, 3821), (3824, 3826), (3829, 3831), (3834, 3836), (3839, 3841),
         (3844, 3846), (3849, 3851), (3854, 3856), (3859, 3861), (3864, 3866), (3869, 3871), (3874, 3892)]
FRAC = {3814: 0.15, 3815: 0.40, 3822: 0.10, 3823: 0.60}      # every other in-between frame sits at 0.25 / 0.75
SMEAR35 = (12, 2.0)                                           # sub-frames, shutter in frames
# head position per drawing against drawing 2 (frame 3812)
HEAD = [(141, 18), (68, 9), (0, 0), (-118, -5), (-249, -6), (-250, -11), (-252, -17), (-258, -27), (-262, -38),
        (-267, -50), (-284, -78), (-298, -107), (-314, -136), (-321, -151), (-329, -167)]


def _u_frame(F):
    for k, (a, b) in enumerate(HOLDS):
        if F <= b:
            if F >= a:
                return float(k)
            a0 = HOLDS[k - 1][1]
            n, i = a - a0 - 1, F - a0
            return k - 1 + FRAC.get(F, (0.25, 0.75)[i - 1] if n == 2 else i / (n + 1.0))
    return float(len(HOLDS) - 1)


_U = {F: _u_frame(F) for F in range(F0, F1 + 1)}


def drawing_time(f):
    f = clamp(f, F0, F1)
    fa = int(math.floor(f))
    t = f - fa
    if t < 1e-6:
        return _U[fa]
    return lerp(_U[fa], _U[min(fa + 1, F1)], t)


def _head(u):
    k = min(int(math.floor(u + 1e-9)), len(HEAD) - 2)
    t = u - k
    a, b = np.array(HEAD[k], float), np.array(HEAD[k + 1], float)
    return a + (b - a) * t


def _lift(u):
    if u <= 4.0:
        return 0.0
    y = _head(u)[1]
    return clamp((y - HEAD[4][1]) / float(HEAD[14][1] - HEAD[4][1]))


def pose_at(f):
    u = drawing_time(f)
    if u <= 4.0:
        return Pose(off=OFF4, t=0.0)             # the slide itself is a canvas transform, see head_matrix
    p = Pose(off=OFF4, t=_table(_T_FACE, u), tl=_table(_T_FACE, max(4.0, u - 0.8)))
    p.eyeL, p.eyeR = _table(_T_LEYE, u), _table(_T_REYE, u)
    p.tmL, p.tmR = _T_LEYE[6], _T_REYE[6]          # the eyes' progress on the breakdown drawing (10)
    return p


_HALF_A = [0.0, 0.04, 0.12, 0.25, 0.39, 0.56, 1.0]          # drawings 4..10: share of the way A -> breakdown
_HALF_B = [0.35, 0.68, 0.85, 1.0]                             # drawings 11..14: share of the way breakdown -> B
_T_FACE = [TM * v for v in _HALF_A] + [TM + (1.0 - TM) * v for v in _HALF_B]
_T_LEYE = [0.0, 0.04, 0.09, 0.18, 0.27, 0.37, 0.54, 0.705, 0.85, 0.92, 1.0]
_T_REYE = [0.0, 0.02, 0.05, 0.09, 0.14, 0.19, 0.38, 0.57, 0.745, 0.89, 1.0]


def _table(T, u):
    v = clamp(u - 4.0, 0.0, 10.0)
    k = min(int(math.floor(v + 1e-9)), 9)
    return T[k] + (T[k + 1] - T[k]) * (v - k)


_FEAT = np.array([(1065, 455), (820, 540), (1000, 755), (925, 670), (1150, 120), (895, 185), (560, 300),
                  (1355, 185), (1295, 595), (1070, 855)], float)
_DISP = {3: [(129, 3), (129, 0), (128, 2), (127, 2), (137, 10), (131, 6), (125, 10), (140, 15), (146, -9), (125, -5)],
         2: [(243, 11), (247, 4), (244, 7), (244, 8), (260, 25), (249, 17), (249, 12), (268, 32), (278, -6), (239, -8)],
         1: [(314, 19), (319, 12), (314, 15), (316, 16), (329, 32), (322, 22), (321, 20), (333, 44), (343, -5), (307, -2)],
         0: [(390, 30), (395, 22), (388, 24), (390, 25), (400, 32), (402, 34), (398, 27), (404, 52), (409, 3), (384, 3)]}
_COLLAR = {4: (0, 0), 3: (112, 2), 2: (210, 8), 1: (281, 9), 0: (355, 13)}
_SLIDE = {k: tps(_FEAT, _FEAT + np.array(_DISP[k], float), lam=2.0e3) for k in _DISP}
_SLIDE[4] = lambda Q: np.asarray(Q, float)


def slide_warp(u):
    """Point map that carries the pose-A head (frame-3825 coordinates) to its place on drawing u (0..4)."""
    u = clamp(u, 0.0, 4.0)
    k = min(int(math.floor(u + 1e-9)), 3)
    t = u - k
    fa, fb = _SLIDE[k], _SLIDE[k + 1]
    return lambda Q: fa(Q) * (1 - t) + fb(Q) * t


def collar_offset(u):
    u = clamp(u, 0.0, 4.0)
    k = min(int(math.floor(u + 1e-9)), 3)
    t = u - k
    a, b = np.array(_COLLAR[k], float), np.array(_COLLAR[k + 1], float)
    return a + (b - a) * t


def _bg(c):
    c.drawPaint(paint("#090a10"))
    # teal haze, lighter to the right (seen while the head is still at the right, 3798..3820)
    fill(c, rect(520, -100, 1500, 1300), shader=lin((560, 0), (1300, 0), ["#0d151a00", "#16302f", "#1b3a3a"], [0, 0.45, 1]), blur=60)
    fill(c, ellipse(690, 335, 95, 80), "#1c3e40", a=0.85, blur=45)
    fill(c, ellipse(880, 560, 190, 150), "#1a3a3c", a=0.6, blur=70)
    fill(c, ellipse(430, 110, 170, 90), "#0d0b16", a=0.9, blur=50)
    fill(c, ellipse(75, 250, 80, 62), "#11293a", a=0.95, blur=30)
    fill(c, "20,200 60,180 110,200 150,250 180,310 165,340 120,320 70,330 30,300", "#0f2431", a=0.8, blur=22)
    fill(c, ellipse(330, 290, 150, 60), "#0b0f17", a=0.8, blur=40)
    fill(c, ellipse(110, 480, 190, 110), "#08090d", a=0.95, blur=45)
    fill(c, ellipse(300, 400, 120, 50), "#0d131b", a=0.7, blur=35)
    fill(c, "300,560 360,520 420,440 450,470 470,560 460,650 420,700 350,690 310,640", "#132838", a=0.9, blur=28)
    fill(c, ellipse(540, 480, 120, 90), "#101a22", a=0.7, blur=50)
    fill(c, ellipse(160, 640, 150, 50), "#0d1820", a=0.7, blur=35)
    # dark band above the bright bottom
    fill(c, ellipse(260, 770, 430, 55), "#0d1217", a=0.9, blur=38)
    # bright blue band along the bottom, cyan-teal towards the right
    fill(c, rect(-100, 860, 2200, 320), shader=lin((0, 840), (0, 1080), ["#14303f00", "#153447", "#193d52"], [0, 0.35, 1]), blur=26)
    fill(c, ellipse(120, 1010, 260, 70), "#17364f", a=0.7, blur=40)
    fill(c, ellipse(840, 960, 330, 190), "#2d5660", a=0.9, blur=80)
    fill(c, ellipse(700, 1040, 260, 80), "#2a5366", a=0.8, blur=50)
    # pale cloud at the right edge
    fill(c, rect(1560, -100, 500, 1300), blur=90,
         shader=lin((0, 0), (0, 1080), ["#96a5a7", "#7d8d8f", "#496060", "#3e687a", "#284758"],
                    [0, 0.19, 0.42, 0.83, 1.0]))
    fill(c, ellipse(1860, 470, 90, 60), "#43595b", a=0.6, blur=40)
    fill(c, ellipse(1790, 880, 110, 70), "#42708a", a=0.5, blur=45)
    full = rect(0, 0, 1920, 1080)
    tex_fill(c, full, noise(0.0030, 0.0045, 4, seed=7, gain=1.5), a=0.34, blend="soft")
    tex_fill(c, full, noise(0.011, 0.016, 3, seed=23, gain=1.3), a=0.12, blend="soft")


def background(c, f, ctx):
    img, ppa = ctx.cache("s35_bg", 1920, 1080, _bg)
    draw_image(c, img, 0, 0, 1920, 1080)


# ---------------------------------------------------------------------------------------------- rain
# faint and sparse (difference of two held frames: about 30 short streaks, a few bright ticks, mean change 0.2..0.4)
def rain(c, f):
    if os.environ.get("DN_NORAIN"):
        return
    r = rng_for("s35rain", int(f))
    n = 34
    xs = r.uniform(-20, 1940, n)
    ys = r.uniform(-60, 1080, n)
    ls = r.uniform(28, 75, n)
    al = r.uniform(0.04, 0.13, n)
    for x, y, l, a in zip(xs, ys, ls, al):
        taper(c, "%.1f,%.1f %.1f,%.1f %.1f,%.1f" % (x, y, x - 0.05 * l, y + 0.5 * l, x - 0.1 * l, y + l), 2.6,
              color="#c9d6da", a=a, blur=0.8)
    for i in range(3):
        x, y = r.uniform(100, 1820), r.uniform(60, 1000)
        taper(c, "%.1f,%.1f %.1f,%.1f %.1f,%.1f" % (x, y, x - 0.8, y + 7, x - 1.6, y + 14), 3.2, color="#e6eef0", a=0.35, blur=0.6)


DROPS = [(887.5, 137.5, 4.5), (913.5, 167.5, 3.5), (865.5, 229.5, 4), (1098, 411, 3.5), (1098, 452, 3), (903, 648, 4), (922, 656, 3),
         (955, 762, 3), (966, 806, 4.5), (1513, 45, 5), (1892, 206, 5), (1768, 386, 4.5), (1740, 571, 5), (1770, 598, 3)]
_DROPS_B = to_b(np.array([(d[0], d[1]) for d in DROPS], float))


def drops(c, pose):
    for i, (x, y, r) in enumerate(DROPS):
        q = PT((x, y), _DROPS_B[i], pose)
        fill(c, circle(q[0], q[1], r), "#8f8f8d", blur=0.9)


# ---------------------------------------------------------------------------------------------- frame
def figure(c, pose, u=14.0):
    co = (0.0, 0.0)
    if u < 4.0:
        pose.warp = slide_warp(u)
        co = collar_offset(u)
    draw_back(c, pose)
    draw_skin(c, pose)
    draw_features(c, pose)
    head_warp, pose.warp = pose.warp, None
    with xf(c, co[0], co[1]):
        draw_collar(c, pose)
    pose.warp = head_warp
    draw_front(c, pose)
    drops(c, pose)


_FIG = {}


def _figure_image(ctx, u, pose):
    """The figure only changes when the drawing time changes: keep the last two pictures per output size."""
    key = (ctx.w, ctx.h, round(u, 4))
    if key not in _FIG:
        if len(_FIG) > 2:
            _FIG.pop(next(iter(_FIG)))
        surf = new_surface(ctx.w, ctx.h)
        cv = surf.getCanvas()
        cv.clear(0)
        cv.scale(ctx.w / 1920.0, ctx.h / 1080.0)
        figure(cv, pose, u)
        _FIG[key] = surf.makeImageSnapshot()
    return _FIG[key]


_GLOW = [1.175, 1.09, 1.07, 1.035, 1.0]


def _gain(g):
    return skia.ColorFilters.Matrix([g, 0, 0, 0, 0, 0, g, 0, 0, 0, 0, 0, g, 0, 0, 0, 0, 0, 1, 0])


def draw(c, f, ctx):
    background(c, f, ctx)
    u = drawing_time(f)
    img = _figure_image(ctx, u, pose_at(f))
    p = skia.Paint()
    if u < 4.0:                                   # afterglow of the lightning: it fades over the whole slide
        k = min(int(u), 3)
        p.setColorFilter(_gain(lerp(_GLOW[k], _GLOW[k + 1], u - k)))
    c.drawImageRect(img, skia.Rect.MakeWH(ctx.w, ctx.h), skia.Rect.MakeWH(1920, 1080),
                    skia.SamplingOptions(skia.FilterMode.kNearest), p)
    rain(c, f)


def mblur(f):
    if f == int(f) and int(f) in FRAC:
        return SMEAR35
    return None


def post(rgb, f, ctx):
    return fx.soften(rgb, ctx, 0.9)
