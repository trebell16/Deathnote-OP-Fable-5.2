"""Shot 11 (frames 768-1545): the DEATH NOTE title. Logo typed from the hold (frame 1070), see s11_title_logo.py."""
import math

from dn import *
import numpy as np
import skia

from . import s11_title_logo as LG
from . import s11_title_glow as GL
from . import s11_title_apple as AP
from . import s11_title_hand as HD
from . import s11_title_open as OP

CX, CY = 960.0, 540.0
WHITE = (0xfd, 0xf7, 0xfe)

# ----------------------------------------------------------------------------- camera
ZEND = 990.6                 # frame at which the pull-back stops
# scale of the cross layer relative to its final size (bar top edge half-height / 156.4, every 10 frames)
CROSS = Track([(997.5, 1.2434), (1010, 1.2212), (1020, 1.2033), (1030, 1.1854), (1040, 1.1662), (1050, 1.1496),
               (1060, 1.1355), (1070, 1.1189), (1080, 1.1036), (1090, 1.0876), (1100, 1.0729), (1110, 1.0550),
               (1120, 1.0512), (1130, 1.0460), (1140, 1.0396), (1150, 1.0345), (1160, 1.0307), (1170, 1.0249),
               (1180, 1.0217), (1190, 1.0200), (1200, 1.0173), (1210, 1.0128), (1220, 1.0000), (1250, 1.0000),
               (1260, 1.0038), (1270, 1.0077), (1280, 1.0083), (1290, 1.0090), (1300, 1.0077), (1310, 1.0038),
               (1320, 1.0006), (1330, 1.0000)])
_CEN = Track([(768, (957.8, 539.2)), (960, (957.8, 539.2)), (990.6, (959.4, 539.8)), (1004, (960.0, 540.0))])


def cam_params(f):
    """(s, cx, cy): logo scale and the logo point seen at the screen centre"""
    if f < ZEND:
        fj = f if f <= 770.0 else (judder(f, 1) if f <= 879.0 else judder(f, 3))
        s = 1.0468 + 0.039892 * (ZEND - min(fj, ZEND))
    elif f < 997.5:
        s = 1.0468
    else:
        s = 1.0 + (CROSS(f) - 1.0) / 5.2
    cx, cy = _CEN(f)
    return s, float(cx), float(cy)


def cam(f):
    s, cx, cy = cam_params(f)
    return skia.Matrix.MakeAll(s, 0, CX - s * cx, 0, s, CY - s * cy, 0, 0, 1)


# ----------------------------------------------------------------------------- logo paths
def _speck_path(sp):
    if isinstance(sp[0], str):
        return path(sp[0]), sp[1]
    x, y, rx, ry, rot, a = sp
    return ellipse(x, y, rx, ry, rot), a


def _build():
    out = {}
    for name, L in LG.LETTERS.items():
        p = skia.Path()
        for spec in L["outer"]:
            p.addPath(path(spec))
        for spec in L.get("holes", []):
            p.addPath(path(spec))
        p.setFillType(skia.PathFillType.kEvenOdd)
        out[name] = dict(shape=p, specks=[_speck_path(s) for s in L.get("specks", [])], box=bbox(p))
    return out


LOGO = _build()
ORDER = ["D", "E1", "A", "T1", "H", "N", "O", "T2", "E2"]
KANA = [path(s) for s in LG.KANA]
SIG_WIDE = 14.0
SIG_TIGHT = 3.5


def _glow_img(ctx, name, sigma):
    """blurred white letter on black (logo space), cached at low resolution; returns (image, x, y, w, h)"""
    x0, y0, x1, y1 = LOGO[name]["box"]
    m = 3.2 * sigma
    x, y, w, h = x0 - m, y0 - m, (x1 - x0) + 2 * m, (y1 - y0) + 2 * m

    def draw_fn(cv):
        cv.drawPaint(paint("#000"))
        cv.translate(-x, -y)
        fill(cv, LOGO[name]["shape"], "#fff", blur=sigma)

    res = (4.0 / sigma) / max(ctx.scale, 1e-6)          # about 4 stored pixels per sigma, whatever the output size
    img, _ = ctx.cache(("s11glow", name, sigma), w, h, draw_fn, res=res)
    return img, x, y, w, h


_TANH = {}


def glow_filter(amp, tint=(1.0, 1.0, 1.0)):
    """grey blurred mask -> glow light: tanh(amp * g), tinted"""
    key = (round(amp, 2), tuple(round(t, 2) for t in tint))
    if key not in _TANH:
        if len(_TANH) > 600:
            _TANH.clear()
        base = [math.tanh(key[0] * i / 255.0) for i in range(256)]
        tabs = [[int(max(0, min(255, round(255.0 * b * t)))) for b in base] for t in key[1]]
        _TANH[key] = skia.TableColorFilter.MakeARGB(None, tabs[0], tabs[1], tabs[2])
    return _TANH[key]


def draw_glow(c, ctx, name, amp, tint=(1.0, 1.0, 1.0), sigma=SIG_WIDE):
    if amp <= 0.01:
        return
    img, x, y, w, h = _glow_img(ctx, name, sigma)
    draw_image(c, img, x, y, w, h, blend="screen", cf=glow_filter(amp, tint), cubic=False)


BG = Track([(768, (0x24, 0x00, 0x08)), (792, (0x27, 0x00, 0x09)), (808, (0x27, 0x00, 0x09)), (812, (0x24, 0x00, 0x05)),
            (822, (0x1d, 0x00, 0x06)), (830, (0x1a, 0x00, 0x05)), (842, (0x14, 0x00, 0x04)), (856, (0x11, 0x00, 0x01)),
            (862, (0x0c, 0x00, 0x00)), (878, (0x09, 0x00, 0x00)), (930, (0x09, 0x01, 0x00)), (990, (0x02, 0x01, 0x01))])
# strength of the wide glow (sample 18.5 logo px below the T bar, over the far background, / 0.093)
GLOW_A = Track([(768, 2.8), (780, 2.56), (792, 2.46), (800, 2.16), (810, 1.83), (820, 1.79), (830, 1.89), (840, 1.56),
                (850, 1.76), (858, 1.9), (860, 1.4), (862, 1.2), (864, 0.89), (866, 0.80), (870, 0.71), (876, 0.97),
                (888, 0.93), (896, 0.84), (898, 0.75), (904, 0.84), (910, 1.1), (920, 1.35), (926, 1.5), (936, 1.2),
                (940, 1.38), (944, 2.0), (948, 2.3), (952, 2.46), (956, 3.2), (960, 2.66), (964, 2.07), (968, 1.6),
                (972, 1.4), (976, 1.6), (990, 1.6), (1000, 1.2)])
# glow tint: crimson at the cut, white from 787 (green / blue of the samples 4.5 px below the T bar)
GLOW_TINT = Track([(768, (1.0, 0.25, 0.42)), (772, (1.0, 0.33, 0.48)), (776, (1.0, 0.52, 0.64)), (780, (1.0, 0.71, 0.78)),
                   (784, (1.0, 0.86, 0.90)), (787, (1.0, 0.96, 0.97)), (790, (1.0, 0.97, 0.99))])

W_ = WHITE


def _rgb3(v):
    if isinstance(v, str):
        r, g, b, _ = mix(v, v, 0)
        return np.array([r, g, b], float)
    return np.asarray(v, float)[:3]


class ColTrack:
    """keyed colour (hex strings or rgb tuples), linear in time"""

    def __init__(self, keys):
        ks = sorted(keys, key=lambda k: k[0])
        self.f = np.array([k[0] for k in ks], float)
        self.v = np.array([_rgb3(k[1]) for k in ks], float)

    def __call__(self, f):
        return np.array([np.interp(f, self.f, self.v[:, i]) for i in range(3)])


LETTER_COL = {
    "N": ("x", [1138, 1200, 1242], [
        ColTrack([(898, W_), (900, "#f3c9d4"), (904, "#f0b8c8"), (908, W_), (914, W_), (916, "#efc1cc"), (918, "#e9a8ba"),
               (920, "#eaa8bc"), (922, "#f9d2e0"), (924, W_), (938, W_), (940, "#ffd1dd"), (942, "#f491ab"),
               (944, "#f97296"), (946, "#f6809f"), (948, "#ffdae6"), (950, "#fceaf2"), (952, W_), (954, W_),
               (956, "#f0a1b8"), (958, W_), (962, "#fae6ee"), (964, "#f8c4d5"), (966, "#e8819e"), (968, "#e8829d"),
               (970, "#eebbc9"), (972, "#f4d6de"), (980, "#fbe7ee"), (990, W_)]),
        ColTrack([(940, W_), (942, "#fdb1c7"), (944, "#fb608b"), (946, "#fb5a86"), (948, "#fe9cbc"), (950, "#fdd4e5"),
               (952, W_), (954, W_), (956, "#febed2"), (958, W_), (960, W_), (962, "#fce5f1"), (964, "#fb98b6"),
               (966, "#f47194"), (968, "#fcb8cc"), (970, W_)]),
        ColTrack([(932, W_), (934, "#feeef9"), (936, "#f8cad8"), (938, "#ee7c97"), (940, "#f4557d"), (942, "#e53764"),
               (944, "#ea2e5b"), (946, "#f43968"), (948, "#f96e93"), (950, "#f691ae"), (952, "#f9bfd2"),
               (954, "#f4c4d3"), (956, "#eaa3b8"), (958, "#f6cdde"), (960, "#fab1c5"), (962, "#ed8eab"),
               (964, "#ee6086"), (966, "#e8698a"), (968, "#e87490"), (970, "#e990a6"), (974, "#ecb0c0"),
               (980, "#f2d0da"), (990, "#f8e6ee"), (994, W_)]),
    ]),
    "O": ("x", [1272, 1376], [
        ColTrack([(962, W_), (964, "#f8cada"), (966, "#f8668d"), (968, "#f94474"), (970, "#fc386a"), (972, "#f92960"),
               (974, "#fa386b"), (976, "#f483a2"), (978, W_)]),
        ColTrack([(958, W_), (960, "#fed5e4"), (962, "#ffd9e5"), (964, "#fe7098"), (966, "#fc3c6a"), (970, "#fc3d69"),
               (972, "#f8285b"), (974, "#f2144c"), (976, "#d62950"), (978, "#e06f88"), (980, "#f6bfd2"),
               (982, "#fbeaf2"), (984, W_)]),
    ]),
    "E1": ("y", [378, 585], [
        ColTrack([(976, W_), (978, "#f3b4c8"), (980, "#eba5b8"), (982, "#ffe6f1"), (984, W_)]),
        ColTrack([(972, "#e01443"), (974, "#e01443"), (976, "#ce113f"), (978, "#d9214e"), (980, "#dc6888"), (982, "#fdb0c6"),
               (984, "#fab8cc"), (986, "#fcf0fa"), (988, W_)]),
    ]),
    "D": ("x", [176, 268], [
        ColTrack([(980, W_)]),
        ColTrack([(980, W_), (982, "#f2d3df"), (984, "#e09aaa"), (986, "#feebf6"), (988, W_)]),
    ]),
    "T1": ("x", [712, 900], [
        ColTrack([(954, W_), (956, "#fbb0c8"), (958, W_)]),
        ColTrack([(954, W_), (956, "#fc8dae"), (958, W_)]),
    ]),
}


def letter_fill(name, f):
    """(colour, shader) of a letter in the zoom phase"""
    if name in LETTER_COL:
        ax, pos, trs = LETTER_COL[name]
        cols = [t(f) for t in trs]
        if all(np.abs(cl - np.array(WHITE, float)).max() < 1.5 for cl in cols):
            return WHITE, None
        p0 = (pos[0], 0) if ax == "x" else (0, pos[0])
        p1 = (pos[-1], 0) if ax == "x" else (0, pos[-1])
        span = float(pos[-1] - pos[0])
        return WHITE, lin(p0, p1, [tuple(cl) for cl in cols], [(p - pos[0]) / span for p in pos])
    return WHITE, None


# the H starts red: a bright red pool low in the left stem, darker crimson outwards; it turns white from the right
H_RED = rad((985, 575), 95, ["#e8003a", "#de0036", "#c00030", "#9c0a2c", "#8a1035"], [0, 0.2, 0.45, 0.75, 1.0])


RIM_ON = {"D": 984, "E1": 984, "A": 988, "T1": 990, "H": 992, "N": 992, "O": 993, "T2": 994, "E2": 994}


def draw_letters_white(c, f, ctx, a=1.0):
    """white letters of the zoom phase with their glows; canvas already in logo space"""
    amp = GLOW_A(f)
    tint = tuple(GLOW_TINT(f)) if f < 790 else (1.0, 0.975, 1.0)
    fills = {n: letter_fill(n, f) for n in ORDER}
    for n in ORDER:
        tn = tint
        if fills[n][1] is not None:                      # a flashing letter glows in its own colour
            cols = [t(f) for t in LETTER_COL[n][2]]
            m = np.mean(cols, axis=0) / 255.0
            tn = (min(1.0, m[0] * 1.02), m[1], m[2])
        if n == "H" and f < 800:
            k = ramp(f, 776, 800, 1.0, 0.0)
            tn = (tint[0], tint[1] * (1 - 0.75 * k), tint[2] * (1 - 0.6 * k))
        draw_glow(c, ctx, n, amp * a, tn, SIG_WIDE)
    for n in ORDER:
        draw_glow(c, ctx, n, 1.8 * a, tint, SIG_TIGHT)
    for n in ORDER:
        ra = ramp(f, RIM_ON[n], RIM_ON[n] + 5.0) * 0.5 * a
        if ra > 0.003:
            fill(c, LOGO[n]["shape"], "#000", a=ra, blur=4.0)
    for n in ORDER:
        colr, sh = fills[n]
        fill(c, LOGO[n]["shape"], colr, a=a, shader=sh, blur=1.0)
        if n == "H" and f < 790:
            # whiteness w(x) = clamp((f - (774 - 0.09 (x - 977))) / 18): right stem first
            def w_at(x):
                return clamp((f - (774.0 - 0.09 * (x - 977.0))) / 18.0)
            a0, a1 = 1.0 - w_at(950.0), 1.0 - w_at(1100.0)
            if max(a0, a1) > 0.003:
                with clip(c, LOGO[n]["shape"]):
                    with layer(c, a=a):
                        c.drawPaint(paint(shader=H_RED))
                        c.drawPaint(paint(shader=lin((950, 0), (1100, 0), [col("#fff", a0), col("#fff", a1)]), blend="dstin"))


OPEN_END = 829
LIT = ColTrack([(768, "#5f0018"), (776, "#67071d"), (784, "#6b1227"), (792, "#742034")])   # later the glow greys it
LIT_SIG = 22.0
LIT_G = (0.04, 0.31)
LIT_P = 2.2
LIT_A = Track([(768, 1.0), (808, 1.0), (828, 0.0)])
# how much of the OTHER letters' glow lies on the lit ground: none while the H is red (the gap between T and H is
# as dark as the gap between the stems), all of it once the H is white (that gap pales first)
LIT_OVER = Track([(776, 0.2), (800, 1.0)])
T_GLOW = Track([(768, 0.85), (784, 0.85), (796, 1.0)])
H_GLOW = Track([(784, 0.0), (792, 0.08), (800, 0.2), (808, 0.42), (828, 1.0)])
SPECK_A = Track([(768, 0.7), (784, 0.5), (788, 0.3), (792, 0.18), (800, 0.1), (808, 0.07), (828, 0.0)])
POOL_C = (1015.0, 600.0)
POOL_SX = 0.2
POOL_COLS = ["#e3033a", "#e3033a", "#c4012e", "#8c0628", "#750524"]
POOL_POS = [0.0, 0.33, 0.50, 0.88, 1.0]
POOL_R = Track([(768, 110.0), (776, 138.0), (780, 185.0), (784, 215.0), (790, 300.0)])
# whiteness of the H over time at ONE point (left stem middle, logo 980, 545; from its green, every 4 frames) ...
H_WHITE = Track([(770, 0.0), (772, 0.03), (776, 0.16), (780, 0.37), (784, 0.62), (788, 0.94), (790, 1.0)])
H_LEAD = (0.051, 0.034)
H_WHITE_END = 794
RIM_IN = Track([(788, 0.0), (792, 0.2), (796, 0.45), (800, 0.7), (808, 1.0)])
EROSION = Track([(768, 1.0), (808, 1.0), (828, 0.0)])
OPEN_LETTERS = ("T1", "H")           # the only letters in view before 858
_LITF = {}


def _lit_img(ctx):
    """the H's mask blurred LIT_SIG wide (white on black, logo space), cached; returns (image, x, y, w, h)"""
    x0, y0, x1, y1 = LOGO["H"]["box"]
    m = 3.2 * LIT_SIG
    x, y, w, h = x0 - m, y0 - m, (x1 - x0) + 2 * m, (y1 - y0) + 2 * m

    def draw_fn(cv):
        cv.drawPaint(paint("#000"))
        cv.translate(-x, -y)
        fill(cv, LOGO["H"]["shape"], "#fff", blur=LIT_SIG)

    img, _ = ctx.cache(("s11lit", LIT_SIG), w, h, draw_fn, res=0.7 / max(ctx.scale, 1e-6))
    return img, x, y, w, h


def _lit_filter(a):
    """grey blurred letter mask -> the mask of the lit ground: opacity a * t ** LIT_P (see LIT_G)"""
    key = round(a, 3)
    if key not in _LITF:
        if len(_LITF) > 200:
            _LITF.clear()
        tab = []
        for i in range(256):
            t = clamp((i / 255.0 - LIT_G[0]) / (LIT_G[1] - LIT_G[0]))
            tab.append(int(round(255.0 * t ** LIT_P)))
        t = skia.TableColorFilter.MakeARGB(None, tab, tab, tab)
        m = skia.ColorFilters.Matrix([0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, key, 0, 0, 0, 0])
        _LITF[key] = skia.ColorFilters.Compose(m, t)
    return _LITF[key]


OPEN_BLUR = Track([(768, 1.7), (780, 1.5), (792, 1.25), (804, 1.0)])


def _glow_img_open(ctx, name, sigma):
    """_glow_img of a letter as it is drawn in the opening (rough edge, typed patches); same box as _glow_img"""
    x0, y0, x1, y1 = LOGO[name]["box"]
    m = 3.2 * sigma
    x, y, w, h = x0 - m, y0 - m, (x1 - x0) + 2 * m, (y1 - y0) + 2 * m

    def draw_fn(cv):
        cv.drawPaint(paint("#000"))
        cv.translate(-x, -y)
        add, cut = OP.patches(name)
        with layer(cv, blur=sigma):
            fill(cv, OP.shape(name, 1.0), "#fff")
            for q in add:
                fill(cv, q, "#fff")
            for q in cut:
                fill(cv, q, "#000", a=OP.CUT_A.get(name, 1.0), blend="dstout")

    res = (4.0 / sigma) / max(ctx.scale, 1e-6)
    img, _ = ctx.cache(("s11glow_open", name, sigma), w, h, draw_fn, res=res)
    return img, x, y, w, h


def draw_glow_open(c, ctx, name, amp, tint, sigma, e):
    """draw_glow, but the letter's mask is its hold shape mixed with its opening shape by e (0..1)"""
    if amp <= 0.01:
        return
    if e <= 0.001 or name not in OPEN_LETTERS:
        draw_glow(c, ctx, name, amp, tint, sigma)
        return
    img, x, y, w, h = _glow_img(ctx, name, sigma)
    img2 = _glow_img_open(ctx, name, sigma)[0]
    if e >= 0.999:                                       # all opening shape: no mixing layer needed
        draw_image(c, img2, x, y, w, h, blend="screen", cf=glow_filter(amp, tint), cubic=False)
        return
    with layer(c, blend="screen", cf=glow_filter(amp, tint), bounds=(x, y, x + w, y + h)):
        draw_image(c, img, x, y, w, h, cubic=False)
        draw_image(c, img2, x, y, w, h, a=e, cubic=False)


def draw_letters_open(c, f, ctx):
    """the letters of the opening (768..828); canvas already in logo space"""
    amp = GLOW_A(f)
    tint = tuple(GLOW_TINT(f)) if f < 790 else (1.0, 0.975, 1.0)
    white = (1.0, 0.975, 1.0)
    tg = T_GLOW(f)
    e = EROSION(f)
    for n in ORDER:                                      # the other letters glow as they always did
        if n != "H":
            draw_glow_open(c, ctx, n, amp * tg, tint, SIG_WIDE, e)
    la = LIT_A(f)
    if la > 0.003:
        # the flat maroon ground round the H: a layer of the colour LIT, lit by the other letters' glow as far as
        # LIT_OVER allows, cut to the H's neighbourhood (dstin) and laid over the dark ground
        img, x, y, w, h = _lit_img(ctx)
        with layer(c, bounds=(x, y, x + w, y + h)):
            c.save()
            c.clipRect(skia.Rect.MakeLTRB(x + 2, y + 2, x + w - 2, y + h - 2))   # well inside the mask image
            c.drawPaint(paint(tuple(LIT(f))))
            lo = LIT_OVER(f)
            if lo > 0.003:
                for n in ("T1", "N"):
                    draw_glow_open(c, ctx, n, amp * tg * lo, tint, SIG_WIDE, e)
            c.restore()
            draw_image(c, img, x, y, w, h, blend="dstin", cf=_lit_filter(la), cubic=False)
    draw_glow(c, ctx, "H", amp * H_GLOW(f), white, SIG_WIDE)
    rim = 1.8 * RIM_IN(f)
    for n in ORDER:
        draw_glow_open(c, ctx, n, rim, tint, SIG_TIGHT, e)
    bl = OPEN_BLUR(f)
    for n in ORDER:
        rough = n in OPEN_LETTERS and e > 0.001
        shp = OP.shape(n, e) if rough else LOGO[n]["shape"]
        add, cut = OP.patches(n) if rough else ([], [])
        if n not in OPEN_LETTERS:                        # out of view in the opening: plain white, as always
            fill(c, shp, WHITE, blur=1.0)
            continue
        x0, y0, x1, y1 = LOGO[n]["box"]
        with layer(c, bounds=(x0 - 8, y0 - 8, x1 + 8, y1 + 8)):
            if n == "H" and f < H_WHITE_END:
                # the red H as ONE soft-edged fill (no white fringe round it), then the whitening laid over it: a
                # gradient across the letter whose stops are H_WHITE read at the frame each place has reached
                pool = rad(POOL_C, POOL_R(f), POOL_COLS, POOL_POS).makeWithLocalMatrix(
                    skia.Matrix.MakeAll(1.0 / POOL_SX, 0, POOL_C[0] * (1.0 - 1.0 / POOL_SX), 0, 1, 0, 0, 0, 1))
                fill(c, shp, "#fff", shader=pool, blur=bl)
                for q in add:
                    fill(c, q, "#fff", a=e, shader=pool, blur=bl)
                gx, gy = H_LEAD
                gl = math.hypot(gx, gy)
                ux, uy = gx / gl, gy / gl
                ts = [float(t) for t in H_WHITE.f]
                ps = [(t - f) / gl for t in ts]              # distance from (980, 545) along (ux, uy)
                span = ps[-1] - ps[0]
                c.drawPaint(paint(shader=lin((980 + ux * ps[0], 545 + uy * ps[0]), (980 + ux * ps[-1], 545 + uy * ps[-1]),
                                             [col(WHITE, H_WHITE(t)) for t in ts], [(q - ps[0]) / span for q in ps]),
                                  blend="srcatop"))
            else:
                fill(c, shp, WHITE, blur=bl)
                for q in add:
                    fill(c, q, WHITE, a=e, blur=bl)          # see s11_title_open.PATCHES)
            for q in cut:
                fill(c, q, "#000", a=e * OP.CUT_A.get(n, 1.0), blend="dstout", blur=1.2 * bl)
            # the eroded holes: clear dark specks in the red H, ghosts in a white letter
            sa = SPECK_A(f) if n == "H" else min(SPECK_A(f), 0.15)
            if n in OPEN_LETTERS and sa > 0.003:
                for hp, ha in OP.holes(n):
                    fill(c, hp, "#000", a=ha * sa, blend="dstout", blur=0.7)


KANA_SOFT = Track([(768, 17.0), (950, 17.0), (966, 13.0), (978, 8.0), (986, 4.0), (992, 1.0)])


LEFT_GLOW = Track([(870, 0.0), (880, 0.08), (924, 0.16), (934, 0.26), (942, 0.42), (950, 0.80), (954, 0.98),
                   (958, 1.0), (962, 0.95), (966, 0.60), (972, 0.16), (978, 0.0)])


def draw_zoom(c, f, ctx):
    c.drawPaint(paint(tuple(BG(f))))
    lg = float(LEFT_GLOW(f))
    if lg > 0.003:
        c.drawPaint(paint(shader=rad((-100, 900), 1300, [col("#5a0414", lg), col("#5a0414", 0.5 * lg), col("#5a0414", 0.0)],
                                     [0.0, 0.5, 1.0]), blend="add"))
    ca = ramp(f, 946, 958)                 # before ~950 the cross fills the frame and IS the background (BG)
    if ca > 0.003:
        with layer(c, blend="lighten"):
            draw_cross(c, f, ctx, a=ca)
    with xf(c, m=cam(f)):
        if f < OPEN_END:
            draw_letters_open(c, f, ctx)
        else:
            draw_letters_white(c, f, ctx)
        # the katakana and the underline are white and glow like the letters during the pull-back
        amp = GLOW_A(f)
        draw_glow(c, ctx, "KANA", amp, (1.0, 0.975, 1.0), SIG_WIDE)
        kk = clamp(float(KANA_SOFT(f)) / 17.0)          # (the tight glow would keep the strokes readable)
        draw_glow(c, ctx, "KANA", 1.8 * (1.0 - 0.85 * kk), (1.0, 0.975, 1.0), SIG_TIGHT)
        ks = float(KANA_SOFT(f)) / max(1e-3, abs(cam(f).getScaleX()))
        fill(c, LOGO["KANA"]["shape"], WHITE, blur=max(1.0, ks))


# ----------------------------------------------------------------------------- hold (dark letters on the cross)
INK = "#000000"
HB_T, HB_B = 156.4, 55.6          # horizontal bar: half-heights above / below the screen centre at final size
VB_L, VB_R = 111.5, 113.8         # vertical bar: half-widths left / right of the screen centre


# cross scale in the pull-back, from the vertical bar's width at y 1050 and the horizontal bar's top edge at x 70
# (every 3 frames 949..997); before 949 the bars are wider than the frame
CROSS_Z = Track([(900, 14.0), (940, 9.5), (946, 8.0), (949, 7.2), (952, 6.5), (955, 5.9), (958, 5.3), (961, 4.9),
                 (964, 4.4), (967, 3.9), (970, 3.55), (973, 3.2), (976, 2.95), (979, 2.5), (982, 2.2), (985, 1.85),
                 (988, 1.55), (991, 1.36), (994, 1.30), (997.5, 1.2434)])


def cross_scale(f):
    return CROSS(f) if f >= 997.5 else CROSS_Z(f)


EDGE_SIG = 18.0


def _edge_alpha(t, L, sig, k, g):
    inside = 0.0 <= t <= L
    d = max(-t, t - L)
    v = (k if inside else 0.0) + 1.0 - 0.5 * (1.0 + math.erf((d - g) / (sig * 1.41421)))
    v += 0.07 * (1.0 - 0.5 * (1.0 + math.erf((d - g) / (3.5 * sig * 1.41421))))    # faint long tail
    return max(0.0, min(1.0, v))


def _edge_shader(horizontal, p0, p1, sig, k, g):
    """the edge profile of a bar as an alpha gradient across it (p0..p1: the band; returns shader, reach)"""
    L = p1 - p0
    e = g + 3.4 * 3.5 * sig
    ts = set()
    for q in (0.02, 0.05, 0.09, 0.14, 0.2, 0.28, 0.38, 0.5, 0.65, 0.82, 1.0):
        ts.add(-q * e)
        ts.add(L + q * e)
    for q in (0.25, 0.5, 1.0, 1.6, 2.4):
        if q * sig < 0.5 * L:
            ts.add(q * sig)
            ts.add(L - q * sig)
    ts.add(0.5 * L)
    pos, cols = [], []
    for t in sorted(ts | {0.0, L}):
        if t == 0.0 or t == L:                         # the sharp step at each edge: two stops at one place
            pair = (t - 1e-6, t + 1e-6)
            for tt in pair:
                pos.append((t + e) / (L + 2 * e))
                cols.append(col("#fff", _edge_alpha(tt, L, sig, k, g)))
        else:
            pos.append((t + e) / (L + 2 * e))
            cols.append(col("#fff", _edge_alpha(t, L, sig, k, g)))
    a, b = p0 - e, p1 + e
    return (lin((0, a), (0, b), cols, pos) if horizontal else lin((a, 0), (b, 0), cols, pos)), e


# the fade of the cross (V bar at y 900 / H bar at x 1860, every frame 1366..1412): it dims, loses its sharp
# edge and its light spreads outward (g = how far the half-brightness line moves out, sig = new softness)
CROSS_DIM = Track([(1365, 1.0), (1369, 0.99), (1373, 0.976), (1377, 0.952), (1379, 0.92), (1381, 0.89), (1383, 0.86),
                   (1385, 0.825), (1387, 0.785), (1389, 0.75), (1391, 0.69), (1393, 0.64), (1395, 0.594),
                   (1397, 0.538), (1399, 0.482), (1401, 0.40), (1403, 0.327), (1405, 0.255), (1407, 0.18),
                   (1408, 0.128), (1409, 0.10), (1410, 0.016), (1411, 0.0)])
CROSS_K = Track([(1366, 1.0), (1377, 0.0)])
CROSS_G = Track([(1366, 0.0), (1372, 6.0), (1378, 20.0), (1386, 30.0), (1392, 37.0), (1398, 45.0), (1404, 50.0), (1412, 52.0)])
CROSS_SIG = Track([(1366, 18.0), (1378, 17.0), (1386, 30.0), (1398, 34.0), (1412, 36.0)])
CROSS_SAT = Track([(1376, 1.0), (1386, 0.55), (1394, 0.25), (1402, 0.0)])   # the fading cross turns grey
def _sat_filter(sat):
    """colour filter that pulls a colour towards its grey (sat 1 = unchanged, 0 = grey)"""
    d, o = sat + (1.0 - sat) / 3.0, (1.0 - sat) / 3.0
    return skia.ColorFilters.Matrix([d, o, o, 0, 0, o, d, o, 0, 0, o, o, d, 0, 0, 0, 0, 0, 1, 0])


def _band(c, area, horizontal, mid, wid, lo, hi, s_lo, s_hi, tilt, amp, colour, across=None):
    """one light event: a soft band lo..hi along the bar, its fronts leaning by `tilt` across the bar width;
    across = strength factors at (near edge, centre line, far edge) of the bar"""
    stops = GL.profile(lo, hi, max(s_lo, 1.0), max(s_hi, 1.0))
    a, b = stops[0][0], stops[-1][0]
    k = tilt / wid
    w2 = 1.0 + k * k
    if horizontal:                       # strength depends on q = x - k (y - mid)
        g0, g1 = (a / w2, mid - k * a / w2), (b / w2, mid - k * b / w2)
    else:                                # q = y - k (x - mid)
        g0, g1 = (mid - k * a / w2, a / w2), (mid - k * b / w2, b / w2)
    cols = [col(colour, amp * s) for _, s in stops]
    pos = [(p - a) / (b - a) for p, _ in stops]
    sh = lin(g0, g1, cols, pos)
    if across is not None:
        st = GL.across_profile(*across)
        a0, a1 = mid - 0.5 * wid, mid + 0.5 * wid
        ac, ap = [col("#fff", v) for _, v in st], [t for t, _ in st]
        sh = skia.Shaders.Blend(skia.BlendMode.kDstIn, sh, lin((0, a0), (0, a1), ac, ap) if horizontal
                                else lin((a0, 0), (a1, 0), ac, ap))
    # paint only the stretch of the bar the band can reach (it is transparent outside a..b)
    if horizontal:
        d0, d1 = k * (area.top() - mid), k * (area.bottom() - mid)
        r = skia.Rect.MakeLTRB(max(area.left(), a + min(d0, d1) - 2), area.top(),
                               min(area.right(), b + max(d0, d1) + 2), area.bottom())
    else:
        d0, d1 = k * (area.left() - mid), k * (area.right() - mid)
        r = skia.Rect.MakeLTRB(area.left(), max(area.top(), a + min(d0, d1) - 2),
                               area.right(), min(area.bottom(), b + max(d0, d1) + 2))
    if r.width() > 0 and r.height() > 0:
        c.drawRect(r, paint(shader=sh))


SEAM_W = 95.0                        # how far one bar's light runs on into the other bar's arms (final-size px)


def _seam_shader(horizontal, p0, p1, w):
    """mask across a bar for the stretch where it passes through the OTHER bar: full inside p0..p1 and, instead of
    the sharp edge, a smooth ramp to nothing over w px outside it (the light of one bar melts into the other bar's
    arm; without it the 'lighten' join of the two bars is a hard line wherever their colours differ)"""
    a, b = p0 - w, p1 + w
    L = b - a
    pos, cols = [], []
    for q in (0.0, 0.15, 0.3, 0.45, 0.6, 0.8, 1.0):
        pos.append(w * q / L)
        cols.append(col("#fff", q * q * (3.0 - 2.0 * q)))
    for q in (1.0, 0.8, 0.6, 0.45, 0.3, 0.15, 0.0):
        pos.append(1.0 - w * q / L)
        cols.append(col("#fff", q * q * (3.0 - 2.0 * q)))
    return lin((0, a), (0, b), cols, pos) if horizontal else lin((a, 0), (b, 0), cols, pos)


def _light_bar(c, f, sc, horizontal, events, p0, p1, sig, k, g, dim, sat=1.0, blend=None, other=None, soft_k=1.0):
    """one bar of the cross: white, the light events of s11_title_glow painted over it as soft bands, the whole
    dimmed (fade) and cut to the bar by its edge profile.  p0..p1: the band across the bar (screen px).
    other = (o0, o1): the other bar's band; on that stretch the bar is cut by the soft seam mask instead.
    soft_k: factor on every event's shoulder widths (the fronts stay where they are typed)"""
    mask, e = _edge_shader(horizontal, p0, p1, sig, k, g)
    seam_w = SEAM_W * sc
    e = max(e, seam_w + 2.0)
    area = skia.Rect.MakeLTRB(-150, p0 - e, 2070, p1 + e) if horizontal else skia.Rect.MakeLTRB(p0 - e, -150, p1 + e, 1230)
    mid, wid = 0.5 * (p0 + p1), p1 - p0
    cen = CX if horizontal else CY
    with layer(c, blend=blend, cf=_sat_filter(sat) if sat < 0.999 else None,
               bounds=(area.left(), area.top(), area.right(), area.bottom())):
        c.save()
        c.clipRect(area)
        c.drawPaint(paint(GL.WHITE))
        for ev in events:
            st = GL.state(ev, f)
            if st is None:
                continue
            lo, hi, amp, tilt = st
            s_lo, s_hi = ev["soft"]
            if ev["rel"]:
                lo, hi, s_lo, s_hi, tilt = cen + sc * lo, cen + sc * hi, sc * s_lo, sc * s_hi, sc * tilt
            _band(c, area, horizontal, mid, wid, lo, hi, s_lo * soft_k, s_hi * soft_k, tilt, amp, ev["col"],
                  ev["across"])
        if dim < 0.999:
            c.drawPaint(paint("#000", a=1.0 - dim))
        if other is None:
            c.drawPaint(paint(shader=mask, blend="dstin"))
        else:
            o0, o1 = other
            inner = (skia.Rect.MakeLTRB(o0, area.top(), o1, area.bottom()) if horizontal
                     else skia.Rect.MakeLTRB(area.left(), o0, area.right(), o1))
            c.save()
            c.clipRect(inner, skia.ClipOp.kDifference, False)        # no anti-aliasing: each pixel gets one mask
            c.drawPaint(paint(shader=mask, blend="dstin"))
            c.restore()
            c.save()
            c.clipRect(inner, skia.ClipOp.kIntersect, False)
            c.drawPaint(paint(shader=_seam_shader(horizontal, p0, p1, seam_w), blend="dstin"))
            c.restore()
        c.restore()


def draw_cross(c, f, ctx, a=1.0):
    sc = cross_scale(f)
    top, bot = CY - HB_T * sc, CY + HB_B * sc
    lft, rgt = CX - VB_L * sc, CX + VB_R * sc
    dim = CROSS_DIM(f)
    if dim * a <= 0.002:
        return
    k, g, sig = CROSS_K(f), CROSS_G(f) * sc, CROSS_SIG(f) * sc
    with layer(c, a=a) if a < 0.999 else _nullctx():
        _light_bar(c, f, sc, True, GL.H_EVENTS, top, bot, sig, k, g, dim, other=(lft, rgt))
        _light_bar(c, f, sc, False, GL.V_EVENTS, lft, rgt, sig, k, g, dim, sat=CROSS_SAT(f), blend="lighten",
                   other=(top, bot), soft_k=GL.V_SOFT_K)


class _nullctx:
    def __enter__(self):
        return None

    def __exit__(self, *a):
        return False


UNDERLINE = path("428,660! 445,657 470,654 500,652 560,650.5 700,650 966,649.5 1230,650 1380,650.5 1430,652.5 "
                 "1465,655 1490,658 1505,660! 1490,662 1465,665 1430,667.5 1380,669.5 1230,670.5 966,671 "
                 "700,670.5 560,670 500,668.5 470,666.5 445,663.5")
KANA_ALL = skia.Path()
for _p in KANA:
    KANA_ALL.addPath(_p)
_kp = skia.Path(KANA_ALL)
_kp.addPath(UNDERLINE)
LOGO["KANA"] = dict(shape=_kp, specks=[], box=bbox(_kp))      # kana + underline as one glowing group (pull-back)
LETTERS_ALL = skia.Path()
for _n in ORDER:
    LETTERS_ALL.addPath(LOGO[_n]["shape"])
LETTERS_ALL.setFillType(skia.PathFillType.kEvenOdd)
HALO_BOX = (100.0, 340.0, 1830.0, 730.0)


def _halo_img(ctx, sigma):
    """blurred white copy of every dark element (letters, outlined kana, underline), logo space, cached"""
    x0, y0, x1, y1 = HALO_BOX
    m = 3.2 * sigma
    x, y, w, h = x0 - m, y0 - m, (x1 - x0) + 2 * m, (y1 - y0) + 2 * m

    def draw_fn(cv):
        cv.drawPaint(paint("#000"))
        cv.translate(-x, -y)
        with layer(cv, blur=sigma):
            for n in ORDER:
                fill(cv, LOGO[n]["shape"], "#fff")
            stroke(cv, KANA_ALL, "#fff", 2 * KANA_RIM)
            fill(cv, KANA_ALL, "#fff")
            fill(cv, UNDERLINE, "#fff")

    res = (4.0 / sigma) / max(ctx.scale, 1e-6)
    img, _ = ctx.cache(("s11halo", sigma), w, h, draw_fn, res=min(1.0, res))
    return img, x, y, w, h


def draw_halo(c, ctx, sigma, amp, tint=(1.0, 1.0, 1.0)):
    if amp <= 0.01:
        return
    img, x, y, w, h = _halo_img(ctx, sigma)
    draw_image(c, img, x, y, w, h, blend="screen", cf=glow_filter(amp, tint), cubic=False)


KANA_RIM = 4.0
HALO_W = (22.0, 0.6)
HALO_T = (7.0, 0.06)                 # tight halo hugging the rims
LETTER_INK = "#0b0b0b"
HALO_BOOST = Track([(1396, 1.0), (1410, 1.35)])     # the halo over black grows a little as the cross goes (ring samples 1411)
BLEED = Track([(1000, 0.27), (1040, 0.34), (1062, 0.35), (1080, 0.31), (1120, 0.18), (1160, 0.15), (1200, 0.25),
               (1240, 0.29), (1280, 0.21), (1320, 0.17), (1360, 0.19), (1400, 0.19)])   #                         # the bar light seen through the dark letters (letters 49 over white, 15-20 over dark)
KANA_FILL = "#e3e1e3"
RIM_INK = "#262626"


def _dark_img(ctx):
    """the static dark logo (fringe, ink, eroded specks, underline) in logo space, cached with transparency"""
    x0, y0, x1, y1 = HALO_BOX
    x, y, w, h = x0 - 20, y0 - 20, (x1 - x0) + 40, (y1 - y0) + 40

    def draw_fn(cv):
        cv.translate(-x, -y)
        fill(cv, LETTERS_ALL, "#000", a=0.45, blur=5.0)          # dark fringe: the halo peaks 4-8 px off the edge
        for n in ORDER:
            fill(cv, LOGO[n]["shape"], LETTER_INK, blur=0.7)
        for n in ORDER:
            for sp, sa in LOGO[n]["specks"]:
                fill(cv, sp, "#000", a=sa, blend="dstout", blur=0.5)
        fill(cv, UNDERLINE, "#202020", blur=1.5)

    img, _ = ctx.cache(("s11dark",), w, h, draw_fn, res=1.15)   # logo scale <= 1.047 in the hold
    return img, x, y, w, h


RIM_K = Track([(1010, 0.55), (1060, 0.55), (1085, 0.8), (1110, 1.05), (1135, 1.2), (1160, 1.1), (1210, 1.1),
               (1235, 0.84), (1260, 0.82), (1310, 0.91), (1360, 1.0), (1412, 1.04)])
RED_RIM = (20.0, 14.0, 0.80)         # shift right (px), blur sigma across, strength


def draw_letters_dark(c, f, ctx, a=1.0):
    """halo light, then the dark letters (the light behind shows through the eroded holes); canvas in logo space"""
    draw_halo(c, ctx, HALO_W[0], HALO_W[1] * a * HALO_BOOST(f), (0.98, 0.97, 0.98))
    draw_halo(c, ctx, HALO_T[0], HALO_T[1] * a, (0.98, 0.97, 0.98))
    if a > 0.003:
        with layer(c, a=min(1.0, RED_RIM[2] * a * float(RIM_K(f))), imf=skia.ImageFilters.Blur(RED_RIM[1], RED_RIM[1] * 0.4)):
            with xf(c, RED_RIM[0], 0.0):
                for n in ("N", "O"):
                    fill(c, LOGO[n]["shape"], "#b92d50")
    img, x, y, w, h = _dark_img(ctx)
    draw_image(c, img, x, y, w, h, a=a, cubic=False)


def draw_kana(c, f, ctx, a=1.0):
    with layer(c, a=a):
        stroke(c, KANA_ALL, RIM_INK, 2 * KANA_RIM, blur=1.2)
        fill(c, KANA_ALL, KANA_FILL, blur=0.7)


LOGO_A = Track([(1411, 1.0), (1412, 0.98), (1414, 1.0), (1415, 0.96), (1416, 0.87), (1417, 0.83), (1418, 0.79),
                (1419, 0.76), (1420, 0.70), (1421, 0.65), (1422, 0.65), (1423, 0.62), (1424, 0.59), (1425, 0.53),
                (1426, 0.49), (1427, 0.46), (1428, 0.43), (1429, 0.39), (1430, 0.36), (1431, 0.32), (1432, 0.29),
                (1433, 0.27), (1434, 0.24), (1435, 0.19), (1436, 0.13), (1437, 0.12), (1438, 0.07), (1439, 0.065),
                (1440, 0.02), (1441, 0.0)])
LOGO_BLUR = Track([(1411, 0.0), (1412, 2.5), (1413, 7.25), (1414, 8.75), (1415, 10.5), (1416, 11.5), (1417, 11.75),
                   (1418, 14.0), (1419, 13.9), (1420, 16.5), (1421, 16.6), (1422, 19.5), (1423, 21.0), (1424, 21.0),
                   (1425, 21.5), (1426, 22.25), (1427, 22.5), (1428, 25.0), (1429, 25.0), (1430, 28.0), (1432, 28.5),
                   (1433, 30.0), (1441, 30.0)])


def cross_image(f, ctx):
    """the cross drawn once per frame into an output-resolution image (drawn again, clipped, for the bleed)"""
    sf = new_surface(ctx.w, ctx.h)
    cv = sf.getCanvas()
    cv.clear(0)
    cv.scale(ctx.w / 1920.0, ctx.h / 1080.0)
    draw_cross(cv, f, ctx)
    return sf.makeImageSnapshot()


BLEED_K = 1.25                    # (the texture's mean is about 0.72)
BLEED_TEX = (2.4, 0.22)          # contrast and lift of the mottling


def draw_logo(c, f, ctx, cimg):
    with xf(c, m=cam(f)):
        draw_letters_dark(c, f, ctx)
    if cimg is not None:
        with layer(c, a=min(1.0, BLEED(f) * BLEED_K), blend="screen"):
            lp = skia.Path(LETTERS_ALL)
            lp.transform(cam(f))
            with clip(c, lp):
                draw_image(c, cimg, 0, 0, 1920, 1080, cubic=False)
                with xf(c, m=cam(f)):
                    tex_fill(c, rect(HALO_BOX[0], HALO_BOX[1], HALO_BOX[2] - HALO_BOX[0], HALO_BOX[3] - HALO_BOX[1]),
                             noise(0.02, 0.02, 3, 77, gain=BLEED_TEX[0], bias=BLEED_TEX[1]), blend="mul")
    with xf(c, m=cam(f)):
        draw_kana(c, f, ctx)


def draw_hold(c, f, ctx):
    c.drawPaint(paint("#000"))
    cimg = cross_image(f, ctx) if CROSS_DIM(f) > 0.002 else None
    if cimg is not None:
        draw_image(c, cimg, 0, 0, 1920, 1080, cubic=False)
    la = LOGO_A(f)
    if la <= 0.003:
        return
    bl = LOGO_BLUR(f)
    if la >= 0.999 and bl <= 0.01:
        draw_logo(c, f, ctx, cimg)
        return
    imf = skia.ImageFilters.Blur(bl, 0.45 * bl) if bl > 0.01 else None
    with layer(c, a=la, imf=imf):
        if cimg is not None:
            c.drawPaint(paint("#000"))
            draw_image(c, cimg, 0, 0, 1920, 1080, cubic=False)
        draw_logo(c, f, ctx, cimg)


# ----------------------------------------------------------------------------- frame
def draw(c, f, ctx):
    if f < 992:
        draw_zoom(c, f, ctx)
    elif f < 1008:
        k = ramp(f, 992, 1008)
        draw_hold(c, f, ctx)
        with layer(c, a=1.0 - k):
            draw_zoom(c, f, ctx)
    else:
        draw_hold(c, f, ctx)
    if f >= 1383:
        AP.draw_apple(c, f, ctx)
    if f >= 1501:
        AP.draw_hand_shadow(c, f, ramp(f, 1509, 1512))
        HD.draw_hand(c, f, ctx)
