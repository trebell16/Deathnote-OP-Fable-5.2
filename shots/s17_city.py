"""Shot 17 (frames 2152..2396): posterised blue/white/black skyscrapers scrolled downward (tilt up) as one
tall picture, cross-dissolve to Light on a tower roof in front of a giant yellow-green moon."""
import math

from dn import *
import skia

from .s17_city_kit import *
from .s17_city_kit import kb, blotch
from .s17_city_towers import draw_towers, C_SIL, skyline
from .s17_city_street import draw_street
from .s17_city_fig import draw_scene2


_TY0 = 2152
_TYV = [
    0.0, 0.0, 0.0, 7.0, 14.0, 28.0, 35.0, 38.4, 45.5, 49.1,
    56.4, 63.4, 66.9, 73.8, 77.3, 84.2, 91.2, 94.7, 101.7, 105.4,
    112.6, 119.5, 122.8, 129.7, 133.3, 140.4, 147.6, 151.1, 158.0, 161.4,
    168.4, 175.6, 179.2, 186.1, 189.5, 196.5, 203.7, 207.2, 214.3, 217.9,
    225.0, 232.2, 235.7, 242.7, 246.2, 253.2, 260.1, 263.5, 270.4, 274.1,
    281.4, 288.4, 291.9, 298.8, 302.3, 309.4, 316.4, 319.9, 326.9, 330.5,
    337.7, 344.5, 348.0, 354.9, 358.4, 365.3, 372.2, 375.7, 382.7, 386.3,
    393.5, 400.5, 404.0, 411.0, 414.6, 421.9, 428.7, 432.2, 439.2, 442.8,
    450.0, 456.8, 460.3, 467.2, 470.7, 477.8, 484.9, 488.4, 495.4, 498.9,
    505.7, 512.9, 516.4, 523.4, 527.0, 534.0, 541.2, 544.8, 551.9, 555.4,
    562.3, 569.2, 572.6, 579.6, 583.1, 590.0, 593.6, 600.9, 607.9, 611.3,
    618.1, 621.7, 628.7, 635.8, 639.5, 646.7, 650.0, 656.7, 663.7, 667.3,
    674.3, 677.9, 685.2, 692.3, 695.8, 702.9, 706.2, 712.9, 719.9, 723.6,
    730.8, 734.4, 741.4, 748.4, 751.7, 758.6, 762.1, 769.2, 776.4, 779.9,
    787.1, 790.5, 797.3, 804.4, 807.8, 815.1, 818.6, 825.6, 832.6, 836.4,
    843.4, 846.9, 853.7, 860.8, 863.9, 870.7, 874.2, 881.7, 888.9, 891.7,
    898.9,
    898.9, 898.9, 902.5, 906.1, 913.4, 920.5, 933.7, 944.8, 948.6, 954.7,
    954.7, 954.7, 958.4, 962.2, 969.4, 976.5,
    983.5, 990.5, 994.0, 1001.0, 1004.5, 1011.5,
]


def scroll_ty(f):
    i = f - _TY0
    if i <= 0:
        return _TYV[0]
    n = len(_TYV) - 1
    if i >= n:
        return _TYV[n] + (i - n) * 5.62
    k = int(i)
    return _TYV[k] + (_TYV[min(k + 1, n)] - _TYV[k]) * (i - k)


P_TOP, P_BOT = -220.0, 1920.0          # extent of the tall picture (P coords = screen coords of frame 2300)
TY_KEY = 832.6                         # scroll_ty(2300)


def _city_art(cv):
    cv.translate(0, -P_TOP)
    cv.drawPaint(paint(shader=lin((0, 0), (0, 800), ["#2e3260", "#30365f", "#34407a"], [0, 0.45, 1.0])))
    fill(cv, rect(0, 1000, 1920, 920), "#14131b")
    draw_towers(cv)
    draw_street(cv)
    # posterised-photo grain: fine mottling and vertical streaks over buildings and streets (not the sky)
    sk = skyline()
    tex_fill(cv, sk, noise(0.045, 0.012, 3, 17.0), a=0.32, blend="overlay")
    tex_fill(cv, sk, noise(0.35, 0.004, 2, 5.0), a=0.08, blend="overlay")


C_SHADE = Track([(2152, 1060.0), (2300, 1060.0)])


def draw_city(c, f, ctx):
    img, ppa = ctx.cache("s17_city", 1920, P_BOT - P_TOP, _city_art, res=1.0)
    dy = scroll_ty(f) - TY_KEY
    draw_image(c, img, 0, P_TOP + dy, 1920, P_BOT - P_TOP)
    pb = C_SHADE(f)
    with xf(c, 0, dy):
        with clip(c, C_SIL):
            fill(c, rect(740, pb - 160, 500, 1300), shader=lin((0, pb - 160), (0, pb + 60),
                                                              [col(BLACK, 0.0), col(BLACK, 0.5), col(BLACK, 0.97)],
                                                              [0, 0.6, 1.0]))
            # ragged dark streaks running up into the lit part (vertical streak noise, faded in downwards)
            with layer(c):
                blotch(c, rect(740, pb - 700, 500, 900), BLACK, 0.12, 0.004, 17.5, bias=kb(0.36), gain=3.0)
                fill(c, rect(740, pb - 700, 500, 900), shader=lin((0, pb - 260), (0, pb),
                                                                  ["#00000000", "#000000ff"]), blend="dstin")


def mix_k(f):
    return clamp((f - 2305.0) / 29.0, 0.0, 1.0)


# ------------------------------------------------------------------------------------------------ scene-2 cameras
def _sim_at(table, f):
    fs = sorted(table)
    if f <= fs[0]:
        f0, f1 = fs[0], fs[1]
        f1 = fs[min(8, len(fs) - 1)]          # extrapolate backwards with the velocity of the first 8 frames
    elif f >= fs[-1]:
        f0, f1 = fs[-2], fs[-1]
    else:
        f0 = max(k for k in fs if k <= f)
        f1 = min(k for k in fs if k > f) if f0 != f else f0
        if f1 == f0:
            return table[f0]
    a, b = table[f0], table[f1]
    t = (f - f0) / float(f1 - f0)
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


from .s17_city_cams import MOON_CAM, TOWER_CAM  # noqa: E402


def scene2_matrix(table, f):
    s, tx, ty = _sim_at(table, f)
    return skia.Matrix.MakeAll(s, 0, tx, 0, s, ty, 0, 0, 1)


def s2_time(f):
    if f <= 2305.0 or f >= 2334.0:
        return f
    a, b = scroll_ty(2305.0), scroll_ty(2334.0)
    return 2305.0 + 29.0 * (scroll_ty(f) - a) / (b - a)


def draw(c, f, ctx):
    f2 = s2_time(f)
    k = mix_k(f2)                # the dissolve stands on the held frames too
    if k < 1.0:
        draw_city(c, f, ctx)
    if k > 0.0:
        with layer(c, a=k):
            draw_scene2(c, f2, scene2_matrix(MOON_CAM, f2), scene2_matrix(TOWER_CAM, f2), ctx)


def post(rgb, f, ctx):
    # scene 2 glow: the moon is a bright hazy light source (fades in with the dissolve).  Same idea as fx.bloom
    # (threshold 228, sigma 14 px, strength 0.25) but blurred on a quarter-size copy to stay fast at 1080p.
    k = mix_k(s2_time(f))
    if k <= 0.0:
        return rgb
    import numpy as np
    from scipy import ndimage as ndi
    q = 4 if rgb.shape[0] >= 800 else 2
    a = rgb.astype(np.float32)
    h, w = a.shape[:2]
    hq, wq = h // q, w // q
    small = a[:hq * q, :wq * q].reshape(hq, q, wq, q, 3).mean((1, 3))
    hi = np.clip(small - 228.0, 0, None) * (255.0 / 27.0)
    g = ndi.gaussian_filter(hi, (14.0 * ctx.scale / q, 14.0 * ctx.scale / q, 0))
    g = np.repeat(np.repeat(g, q, 0), q, 1)
    g = ndi.uniform_filter(g, (q, q, 1))
    out = a.copy()
    out[:hq * q, :wq * q] += g * (0.25 * k)
    return np.clip(out, 0, 255).astype(np.uint8)
