"""Shot 13 (frames 1680..1961): low-angle Light in a pale coat holding a red apple between concrete buildings; from ~1855 the picture turns red and bulges into a reflection on a huge red apple held by a pale hand, the camera pulls back to the whole apple on black (holds from ~1906). 1920 (apple + hand)."""
from dn import *
import skia

import numpy as np
from scipy import ndimage as ndi

from . import s13_apple_big as big
from .s13_apple_scene import draw_bg, glare


CAM = Cam([(1680, 1.0, 0.0, -10.0, -2.6), (1714, 1.0, 0.0, -10.0, -2.5), (1780, 1.0, 0.0, 0.0, 0.0),
           (1846, 1.0, 0.0, 10.3, 2.6), (1852, 1.0, 0.0, 13.5, 4.5), (1858, 1.0, 0.0, 16.0, 6.0)], smooth=False)

MARGIN = 300


FIG_XY = Track([(1680, (7.0, -1.0)), (1716, (7.3, -1.8)), (1732, (7.4, -3.2)), (1748, (5.4, -5.7)), (1764, (3.6, -4.2)),
                (1780, (0.0, 0.0)), (1796, (-1.7, 3.5)), (1812, (0.8, 2.6)), (1828, (3.9, -1.0)), (1844, (4.3, -3.8)),
                (1852, (2.6, -2.7)), (1858, (2.0, -2.0))], smooth=True)


HEAD2 = True


def _draw_head(c, red, w, late):
    """Light's head. w = head_pose(f); late = the shot's second half (the second drawing has its own key for it)"""
    if HEAD2:
        from .s13_apple_head2 import draw_head
        draw_head(c, red, w, late)
    else:
        from .s13_apple_head import draw_head
        draw_head(c, red, w)


def _draw_light(c, red):
    """the whole figure in the pose of phase 1's end (what the apple reflects)"""
    from .s13_apple_light import draw_body
    draw_body(c)
    _draw_head(c, red, 0.0, True)


def draw_scene(c, red=False):
    """phase 1 picture in frame-1780 coordinates (red=True: Light's hair already turned red, as in the reflection)"""
    draw_bg(c)
    with xf(c, 2.6, -2.7):
        _draw_light(c, red)
    glare(c)


def scene_image(ctx, res=1.0, red=False):
    def fn(cv):
        cv.translate(MARGIN, MARGIN)
        draw_scene(cv, red)
    return ctx.cache("s13scene%d" % red, 1920 + 2 * MARGIN, 1080 + 2 * MARGIN, fn, res=res)


def bg_image(ctx):
    def fn(cv):
        cv.translate(MARGIN, MARGIN)
        draw_bg(cv)
    return ctx.cache("s13bg", 1920 + 2 * MARGIN, 1080 + 2 * MARGIN, fn)


def fig_image(ctx):
    from .s13_apple_light import draw_body

    def fn(cv):
        cv.translate(MARGIN, MARGIN)
        draw_body(cv)
    return ctx.cache("s13fig", 1920 + 2 * MARGIN, 1080 + 2 * MARGIN, fn)


def figmask_image(ctx):
    """Light's whole figure as a silhouette (phase 2: his cel takes the skin's red less than the buildings do)"""
    def fn(cv):
        cv.translate(MARGIN, MARGIN)
        with xf(cv, 2.6, -2.7):
            _draw_light(cv, False)
    return ctx.cache("s13figm", 1920 + 2 * MARGIN, 1080 + 2 * MARGIN, fn)


def head_pose(f):
    """weight of head pose B (frame 1780's drawing); pose A before ~1756 and after ~1812"""
    return ramp(f, 1754, 1766, 0.0, 1.0, "io") * ramp(f, 1802, 1814, 1.0, 0.0, "io")


def draw_phase1(c, f, ctx):
    img, ppa = bg_image(ctx)
    with xf(c, m=CAM.matrix(f)):
        draw_image(c, img, -MARGIN, -MARGIN, 1920 + 2 * MARGIN, 1080 + 2 * MARGIN)
    fimg, ppa = fig_image(ctx)
    tx, ty = FIG_XY(f)
    with xf(c, float(tx), float(ty)):
        draw_image(c, fimg, -MARGIN, -MARGIN, 1920 + 2 * MARGIN, 1080 + 2 * MARGIN)
        _draw_head(c, False, head_pose(f), f > 1784)
    glare(c)


ZC = (955.0, 536.0)
APPLE_S = Track([(1852, 3.75), (1880, 1.862), (1884, 1.680), (1888, 1.524), (1892, 1.378), (1896, 1.225),
                 (1900, 1.114), (1904, 1.020), (1908, 1.0)])
# reflected scene: scale k and screen position of Light's head top (1257,245 in the 1780 drawing)
HEAD = (1257.0, 245.0)
SCN = Track([(1854, (1.00, 1271, 250)), (1858, (0.95, 1228, 264)), (1864, (0.91, 1195, 268)),
             (1870, (0.86, 1178, 278)), (1876, (0.80, 1168, 288)), (1882, (0.74, 1150, 315)),
             (1890, (0.65, 1117, 352)), (1896, (0.58, 1092, 368)), (1902, (0.55, 1080, 373)),
             (1908, (0.53, 1080, 377))])
P2 = 1854          # first frame of the apple phase
WIN_TOP = Track([(1870, 74.0), (1880, 39.0), (1890, 39.0), (1900, 21.0), (1908, 0.0)])


def _jf(f):
    """(the pull-back's time: the whole apple phase now runs on _clock, so this is the frame as it comes)"""
    return f


_EARLY = (1854.0, 1855.09, 1856.91, 1858.42, 1859.05, 1860.21, 1860.21, 1860.21, 1860.85, 1861.48, 1862.64, 1863.80,
          1865.75)


def _clock(f):
    if f <= 1854.0 or f >= 1907.0:
        return f
    if f <= 1866.0:
        k = f - 1854.0
        i = min(int(k), 11)
        return _EARLY[i] + (_EARLY[i + 1] - _EARLY[i]) * (k - i)
    return judder(f, 2) if f <= 1880.0 else judder(f, 4)


def apple_matrix(f):
    s = APPLE_S(_jf(f))
    return skia.Matrix.MakeAll(s, 0, ZC[0] * (1 - s), 0, s, ZC[1] * (1 - s), 0, 0, 1)


def _surface_draw(ctx, fn):
    surf = new_surface(ctx.w, ctx.h)
    cv = surf.getCanvas()
    cv.clear(skia.ColorBLACK)
    cv.scale(ctx.w / 1920.0, ctx.h / 1080.0)
    fn(cv)
    return to_np(surf)[..., :3].astype(np.float32) / 255.0


def _bulge(img, ctx, centre, R, beta):
    if abs(beta) <= 1e-4:
        return img
    h, w = img.shape[:2]
    sc = ctx.w / 1920.0
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    cx, cy = centre[0] * sc, centre[1] * sc
    dx, dy = xx - cx, yy - cy
    r2 = (dx * dx + dy * dy) / float((R * sc) ** 2)
    k = 1.0 + beta * r2 / (1.0 + r2)
    sx, sy = cx + dx * k, cy + dy * k
    # one bilinear lookup for all three channels (same result as ndi.map_coordinates order 1, much faster)
    x0 = np.clip(np.floor(sx).astype(np.int32), 0, w - 2)
    y0 = np.clip(np.floor(sy).astype(np.int32), 0, h - 2)
    fx = np.clip(sx - x0, 0.0, 1.0)[..., None]
    fy = np.clip(sy - y0, 0.0, 1.0)[..., None]
    top = img[y0, x0] * (1 - fx) + img[y0, x0 + 1] * fx
    bot = img[y0 + 1, x0] * (1 - fx) + img[y0 + 1, x0 + 1] * fx
    return (top * (1 - fy) + bot * fy).astype(np.float32)


EARLY_BOX = (-40.0, 0.0, 2700.0, 1700.0)


def _mask(ctx, f):
    """C (h, w): the clear field of the reflection, 1 in its middle (the scene keeps its own colours), falling to 0
    where only the red skin is left. From 1867 it is the window shape under the apple camera (soft); before that
    a soft rounded frame that closes in from the frame's corners (nothing on 1854, the corners red by 1858)."""
    def fn(cv):
        with xf(cv, m=apple_matrix(f)):
            fill(cv, big.window(float(WIN_TOP(f))), "#fff", blur=45)
    narrow = _surface_draw(ctx, fn)[..., 0]
    t = ramp(f, 1862, 1867, 0.0, 1.0, "io")
    if t >= 1.0:
        return narrow

    def fe(cv):
        # early stage: red creeps in from the frame's corners (single points watched over 1856..1866: the corners
        # are full red by 1858, the middle of each frame edge loses its green slowly until 1863, then quickly)
        g = ramp(f, 1855, 1866, 0.0, 1.0)
        fill(cv, rect(EARLY_BOX[0] + (40 - EARLY_BOX[0]) * g, EARLY_BOX[1] + (80 - EARLY_BOX[1]) * g,
                      EARLY_BOX[2] + (1840 - EARLY_BOX[2]) * g, EARLY_BOX[3] + (920 - EARLY_BOX[3]) * g, 500 - 50 * g),
             "#fff", blur=130)
    early = 1.0 - (1.0 - _surface_draw(ctx, fe)[..., 0]) * ramp(f, 1854, 1858)
    return early * (1 - t) + narrow * t


def _grade(sc, T, k, hot=0.0, fig=None):
    R, G, B = sc[..., 0], sc[..., 1], sc[..., 2]
    L = 0.3 * R + 0.6 * G + 0.1 * B
    d = np.clip((0.66 - L) / 0.3, 0.0, 1.0) * np.maximum(0.5 * T, k)
    if fig is not None:
        # Light's cel: its greys stay grey-pink where the buildings' olive goes full red (his lines and hair, being
        # dark, still turn red)
        T = T * (1.0 - 0.6 * fig)
        d = d * (1.0 - 0.35 * fig)
    p = np.clip(0.6 * T + 0.25 * d, 0.0, 0.9)
    e = np.clip((T - 0.55) / 0.45, 0.0, 1.0)
    w = np.minimum(G, B)
    m = np.clip((w - p) / (1.0 - p), 0.0, 1.0) / np.maximum(w, 1e-3) * (1.0 - e * e * (3.0 - 2.0 * e)) * (1.0 - (0.5 - 0.3 * k) * T)
    r = np.maximum(R, R + (np.clip(0.42 + 1.0 * L + 0.12 * T, 0.0, 0.9) - R) * d) * (1.0 - 0.15 * T * T)
    if hot > 0:
        r = r + (0.93 - r) * np.clip((R - np.maximum(G, B) - 0.25) / 0.25, 0.0, 1.0) * (0.6 * hot)
    # whites and creams glow and take a faint pink from the skin: lifted a little, green a touch down, blue
    # part of the way up to the green (less yellow)
    hi = np.clip((L - 0.55) / 0.4, 0.0, 1.0) * (0.4 * k) * (1.0 - T)
    r = r + (1.0 - r) * hi
    g = G * (1.0 - 0.045 * k)
    g = g + (0.955 - g) * hi
    b = B + (g - B) * (0.2 * k)
    b = b + (0.94 - b) * hi
    out = np.empty_like(sc)
    out[..., 0] = r
    out[..., 1] = g * m
    # the reds are crimson, not orange: blue never falls under a fifth of the red where the grade is at work
    out[..., 2] = np.maximum(b * m, 0.19 * r * np.minimum(1.0, d + T))
    return out


def _glow(lum, sigma):
    """soft glow of my own picture's bright parts (blurred at quarter size, then brought back to full size)"""
    h, w = lum.shape
    small = ndi.gaussian_filter(lum[::4, ::4], max(0.5, sigma / 4.0))
    big_ = ndi.zoom(small, 4, order=1)[:h, :w]
    if big_.shape != (h, w):
        big_ = np.pad(big_, ((0, h - big_.shape[0]), (0, w - big_.shape[1])), mode="edge")
    return big_


_HOLD = {}          # the finished reflection picture of the hold (nothing changes from 1908 on), per output size


def draw_phase2(c, f, ctx):
    f = _clock(f)
    if f >= 1908:
        f = 1908.0
        if (ctx.w, ctx.h) in _HOLD:
            draw_image(c, _HOLD[(ctx.w, ctx.h)], 0, 0, 1920, 1080)
            with xf(c, m=apple_matrix(f)):
                big.draw_bloom(c, f)
                big.draw_highlights(c, a=1.0)
                big.draw_stem(c)
                big.draw_hand(c)
            return
    m = apple_matrix(f)
    s = APPLE_S(_jf(f))
    k, ax, ay = SCN(_jf(f))

    def body(cv):
        with xf(cv, m=m):
            big.draw_apple_body(cv)
    base = _surface_draw(ctx, body)

    img, ppa = scene_image(ctx)
    img_r, ppa = scene_image(ctx, red=True)
    hr = ramp(f, P2, 1864, 0.0, 1.0)

    def scene(cv):
        cv.translate(ax, ay)
        cv.scale(k, k)
        cv.translate(-HEAD[0], -HEAD[1])
        draw_image(cv, img, -MARGIN, -MARGIN, 1920 + 2 * MARGIN, 1080 + 2 * MARGIN)
        if hr > 0:
            draw_image(cv, img_r, -MARGIN, -MARGIN, 1920 + 2 * MARGIN, 1080 + 2 * MARGIN, a=hr)
    sc = _surface_draw(ctx, scene)
    bc = (ZC[0] + s * (big.WIN_C[0] - ZC[0]), ZC[1] + s * (big.WIN_C[1] - ZC[1]))
    beta = ramp(f, P2, 1882, 0.0, 0.3, "io")
    sc = _bulge(sc, ctx, bc, 520 * s, beta)
    fm, ppa = figmask_image(ctx)

    def figm(cv):
        cv.translate(ax, ay)
        cv.scale(k, k)
        cv.translate(-HEAD[0], -HEAD[1])
        draw_image(cv, fm, -MARGIN, -MARGIN, 1920 + 2 * MARGIN, 1080 + 2 * MARGIN,
                   cf=skia.ColorFilters.Blend(0xFFFFFFFF, skia.BlendMode.kSrcIn))
    fig = _bulge(_surface_draw(ctx, figm)[..., :1], ctx, bc, 520 * s, beta)[..., 0]
    # the reflection: the scene graded as seen in the red skin (_grade), stronger towards the rim of the window;
    # where the clear field has all but gone the apple's own skin takes over
    C = _mask(ctx, f)
    kk = ramp(f, 1863, 1868)          # the buildings stay olive until about 1864, then turn red within a few frames
    refl = _grade(sc, 1.0 - C, kk, ramp(f, 1868, 1888), fig)
    # where the skin takes over from the reflection: bright things (sky, sunlit bands) hold out to the far rim,
    # dark things dissolve into the skin sooner, so no dark ring stands round the window
    Lm = 0.3 * sc[..., 0] + 0.6 * sc[..., 1] + 0.1 * sc[..., 2]
    Wn = np.clip(C / 0.08, 0.0, 1.0)
    Wd = np.clip(C / 0.85, 0.0, 1.0)
    W = Wd + (Wn - Wd) * np.clip((Lm - 0.25) / 0.4, 0.0, 1.0)
    W = (W * W * (3.0 - 2.0 * W))[..., None]
    # (the first red is a veil over the scene, whose shapes stay visible in it; the skin itself only shows once the
    # window has formed)
    W = 1.0 - (1.0 - W) * ramp(f, 1862, 1868)
    out = base * (1 - W) + refl * W
    # the bright parts of the reflection (sky, sunlit bands) glow over the skin round them: red first, close to
    # them pink-white
    if kk > 0:
        gl = _glow(np.clip((Lm - 0.45) / 0.35, 0.0, 1.0) * C, 34.0 * s * ctx.w / 1920.0) * kk
        rim = np.clip(2.0 * (1.0 - C), 0.0, 1.0)          # not over the clear middle: it keeps its own colours
        gl = gl * rim
        a_r = np.clip(2.4 * gl, 0.0, 1.0) * 0.9
        out[..., 0] += (1.0 - out[..., 0]) * a_r
        a_w = 0.4 * gl * gl
        out[..., 1] += (0.95 - out[..., 1]) * a_w
        out[..., 2] += (0.93 - out[..., 2]) * a_w
    out8 = np.clip(out * 255 + 0.5, 0, 255).astype(np.uint8)
    comp = from_np(out8)
    if f >= 1908:
        _HOLD[(ctx.w, ctx.h)] = comp
    draw_image(c, comp, 0, 0, 1920, 1080)
    with xf(c, m=m):
        big.draw_bloom(c, f)
        big.draw_highlights(c, a=ramp(f, 1860, 1869))
        big.draw_stem(c)
        big.draw_hand(c)


def draw(c, f, ctx):
    c.drawPaint(paint("#000"))
    if f < P2:
        draw_phase1(c, f, ctx)
    else:
        draw_phase2(c, f, ctx)
