"""Shot 10 (frames 698..767): red roses on black fade in and hold (698..713); smeared change (714..717) to a high-key strobing close-up of Misa's turquoise eyes through pink roses with vertical light streaks (718..723 first framing, 724..729 white flash, 730 out of white, 731..767 main framing). (roses) and 740 (face); the drifting rose is the main rose of 712."""
from dn import *
import skia

from .s10_roses_a import draw_roses as draw_part1
from . import s10_roses_b as _b
from .s10_roses_b import (draw_back, draw_front, draw_lines, draw_streaks, rose_pink, rose_dark, rose_glow, ROSE_BOX,
                          DARK_MASK)

ROSE_BASE = 0.8
ROSE_OVER = 0.6
ROSE_EARLY = None


FADE = {698: 0.15, 699: 0.19, 700: 0.21, 701: 0.32, 702: 0.34, 703: 0.55, 704: 0.66, 705: 0.72, 706: 0.87,
        707: 0.87, 708: 1.0}


_BLIT = skia.SamplingOptions(skia.FilterMode.kLinear)


def _blit(c, img, h=1080):
    """draw a full-frame cached image (bilinear, no mipmaps: much faster than draw_image)"""
    c.drawImageRect(img, skia.Rect.MakeWH(img.width(), img.height()), skia.Rect.MakeWH(1920, h), _BLIT, skia.Paint())


def _streak_art(cv):
    cv.drawPaint(paint("#000"))
    draw_streaks(cv)
    _b.draw_columns(cv)


def fade_k(f):
    i = int(f)
    if i >= 708:
        return 1.0
    return FADE.get(i, 0.15)


def _p1(ctx):
    img, ppa = ctx.cache("s10_p1", 1920, 1080, draw_part1, res=1.0)
    return img


MORPH = {714: 0.34, 715: 0.45, 716: 0.73, 717: 0.83}
# 723: A -> B; 729..730: white -> B
WHITE = "#faf5fa"
A_SLIDE = {721: (14, 4.4, 0.02), 722: (39, 3.6, 0.035), 723: (74, 2.0, 0.055)}


def draw(c, f, ctx):
    fi = int(f)
    if f < 714:
        _blit(c, _p1(ctx), 1080)
        k = fade_k(f)
        if k < 1.0:
            c.drawPaint(paint("#000", a=1.0 - k))
        return
    if fi < 718:
        _blit(c, _p1(ctx), 1080)
        with layer(c, a=MORPH[fi]):
            draw_A(c, 731, ctx, blur=8 + 3 * (717 - fi))
        return
    if fi < 724:
        dy, bl, veil = A_SLIDE.get(fi, (0, 5, 0.0))
        draw_A(c, 731, ctx, blur=bl, dy=dy)
        if veil:
            c.drawPaint(paint(WHITE, a=veil))
        return
    if fi < 729:
        h = {724: 22, 725: 14}.get(fi, 0)
        if h:
            draw_A(c, 731, ctx, blur=2, dy=A_SLIDE[723][0])
            fill(c, rect(-20, -20, 1960, 1100 - h), WHITE, blur=3)
        else:
            c.drawPaint(paint(WHITE))
        return
    if fi == 729:
        draw_B(c, 731, ctx)
        fill(c, rect(-20, -20, 1960, 1062), WHITE, blur=6)
        return
    if fi == 730:
        c.drawPaint(paint(WHITE))
        with layer(c, imf=skia.ImageFilters.Blur(6, 12, skia.TileMode.kClamp)):
            draw_B(c, 731, ctx)
        c.drawPaint(paint(WHITE, a=0.56))
        return
    draw_B(c, f, ctx)


def draw_A(c, f, ctx, blur=5, rose_a=0.35, dy=0):
    """image A (718..723): image B moved (+45, -155 + dy), softer, its hair washed out towards the top (the wash
    stays on the screen while the picture slides).  Drawn at half the output size (it is blurred anyway) and
    scaled up."""
    w2, h2 = max(2, ctx.w // 2), max(2, ctx.h // 2)
    surf = new_surface(w2, h2)
    cv = surf.getCanvas()
    cv.scale(w2 / 1920.0, h2 / 1080.0)
    cv.drawPaint(paint(WHITE))
    imf = skia.ImageFilters.Blur(blur * 0.6, blur * 2.5, skia.TileMode.kClamp) if blur else None
    with layer(cv, imf=imf):
        with xf(cv, tx=45, ty=-155 + dy):
            draw_B(cv, f, ctx, rose_a=rose_a)
            fill(cv, _b.BLOCK_LC, "#141112", a=0.62, blur=10)
            fill(cv, _b.BLOCK_R, "#141112", a=0.62, blur=10)
            fill(cv, "-80,700! 120,700 150,900 170,1300! -80,1300!", WHITE, a=0.8, blur=16)
            for (ex, ey) in ((_b.IRIS_L[0], _b.IRIS_L[1]), (_b.IRIS_R[0], _b.IRIS_R[1])):
                fill(cv, ellipse(ex + 10, ey - 6, 135, 78), "#86f2e4", a=0.5, blur=24)
                fill(cv, ellipse(ex + 24, ey - 2, 60, 42), "#ffffff", a=0.85, blur=16)
        cv.drawPaint(paint(shader=lin((0, 0), (0, 520), [col(WHITE, 0.92), col(WHITE, 0.6), col(WHITE, 0.0)],
                                      [0, 0.6, 1.0])))
    _blit(c, surf.makeImageSnapshot(), 1080)


ROSE_T = Track([(731, (-110, 385, 1.0)), (738, (-125, 410, 1.0)), (744, (-135, 445, 1.0)), (750, (-165, 530, 1.0)),
                (754, (-170, 561, 0.95)), (756, (-170, 600, 0.9)), (762, (-175, 690, 0.6)), (767, (-180, 720, 0.35))])


ROSE_RED = Track([(746, 0.0), (752, 0.55), (756, 0.85), (759, 0.85), (764, 0.14), (767, 0.06)])


SWAY = Cam([(731, 0.9987, 0.0, -1.1, 8.9),
                (732, 0.9991, 0.0, -2.4, 8.2),
                (733, 0.9999, 0.0, -4.8, 6.8),
                (734, 0.9994, 0.0, -4.2, 6.7),
                (735, 0.9999, 0.0, -4.1, 6.2),
                (736, 0.9996, 0.0, -2.8, 4.8),
                (737, 0.9995, 0.0, -1.7, 3.7),
                (738, 1.0001, 0.0, -0.2, 0.4),
                (739, 1.0007, 0.0, -0.3, -0.4),
                (740, 1.0000, 0.0, 0.0, 0.0),
                (741, 0.9990, 0.0, -0.3, 1.4),
                (742, 0.9991, 0.0, -0.9, 2.5),
                (743, 0.9986, 0.0, -2.1, 4.8),
                (744, 0.9982, 0.0, -2.3, 5.0),
                (745, 0.9982, 0.0, -2.5, 4.9),
                (746, 0.9979, 0.0, -2.5, 5.6),
                (747, 0.9977, 0.0, -2.4, 6.4),
                (748, 0.9968, 0.0, -1.6, 8.6),
                (749, 0.9978, 0.0, -2.3, 8.1),
                (750, 0.9977, 0.0, -2.4, 8.2),
                (751, 0.9986, 0.0, -3.4, 7.9),
                (752, 0.9984, 0.0, -4.1, 8.3),
                (753, 0.9992, 0.0, -5.7, 8.4),
                (754, 0.9989, 0.0, -4.5, 8.2),
                (755, 0.9988, 0.0, -2.3, 7.4),
                (756, 0.9987, 0.0, -2.2, 7.3),
                (757, 0.9984, 0.0, -3.0, 7.6),
                (758, 0.9998, 0.0, -5.0, 7.2),
                (759, 0.9994, 0.0, -4.8, 7.3),
                (760, 0.9987, 0.0, -3.9, 7.4),
                (761, 0.9991, 0.0, -3.0, 5.4),
                (762, 0.9990, 0.0, -2.0, 3.9),
                (763, 0.9986, 0.0, -0.0, 1.0),
                (764, 0.9984, 0.0, -0.0, 0.9),
                (765, 0.9983, 0.0, 0.1, 0.5),
                (766, 0.9986, 0.0, 0.1, 0.1),
                (767, 0.9986, 0.0, 0.1, 0.1)], smooth=False)


ROSE_EARLY = Track([(731, 0.25), (742, 0.42), (748, 1.0)])
ROSE_EARLY_BASE = Track([(731, 0.55), (742, 0.7), (748, 1.0)])


def draw_B(c, f, ctx, rose_a=1.0):
    # translation only, snapped to whole output pixels: keeps the full-frame blits on Skia's fast path
    m = SWAY.matrix(f)  # (scale 0.997..1.0 is dropped)
    tx = round(m.getTranslateX() * ctx.scale) / ctx.scale
    ty = round(m.getTranslateY() * ctx.scale) / ctx.scale
    with xf(c, tx=tx, ty=ty):
        _draw_B(c, f, ctx, rose_a)


def _draw_B(c, f, ctx, rose_a=1.0):
    c.drawPaint(paint("#f4eef2"))
    _blit(c, ctx.cache("s10_back", 1920, 1260, draw_back, res=1.0)[0], 1260)   # 180 px extra below for image A
    tx, ty, a = [float(v) for v in ROSE_T(f)]
    a *= rose_a
    bx, by, bw, bh = ROSE_BOX
    pink = ctx.cache("s10_rose_pink", bw, bh, rose_pink, res=1.0)[0]
    if a > 0:
        draw_image(c, ctx.cache("s10_rose_glow", bw + 120, bh + 120, rose_glow, res=0.5)[0], bx + tx - 60,
                   by + ty - 60, bw + 120, bh + 120, a=(0.45 + 0.3 * ramp(f, 744, 752, 1.0, 0.0)) * a)
        draw_image(c, pink, bx + tx, by + ty, bw, bh,
                   a=ROSE_BASE * a * ramp(f, 750, 762, 1.0, 0.15) * float(ROSE_EARLY_BASE(f)))
    _blit(c, ctx.cache("s10_front", 1920, 1260, draw_front, res=1.0)[0], 1260)
    if rose_a > 0:
        draw_image(c, pink, bx + tx, by + ty, bw, bh,
                   a=ROSE_OVER * rose_a * ramp(f, 756, 764, 1.0, 0.15) * float(ROSE_EARLY(f)), blend="overlay")
        # while it passes the block's top (about 750..760) the rose is a vivid crimson (hot pink where it
        # still stands above the block), and it sinks to near-black red afterwards
        k = float(ROSE_RED(f))
        with clip(c, DARK_MASK):
            draw_image(c, ctx.cache("s10_rose_dark", bw, bh, rose_dark, res=1.0)[0], bx + tx, by + ty, bw, bh,
                       a=rose_a * ramp(f, 740, 752, 0.35, 1.0) * (1.0 - 0.6 * k))
        if k > 0:
            red = ctx.cache("s10_rose_red", bw, bh, _b.rose_red, res=1.0)[0]
            with clip(c, DARK_MASK):
                draw_image(c, red, bx + tx, by + ty, bw, bh, a=rose_a * k)
            k2 = k * ramp(f, 759, 764, 1.0, 0.0)      # by 764 nothing of it stands above the block any more
            if k2 > 0:
                with clip(c, DARK_MASK, diff_=True):
                    draw_image(c, red, bx + tx, by + ty, bw, bh, a=rose_a * k2)
    _blit(c, ctx.cache("s10_lines", 1920, 1080, draw_lines, res=1.0)[0], 1080)
    # streaks are static: cached on black, added with a screen blend
    img = ctx.cache("s10_streaks", 1920, 1080, _streak_art, res=1.0)[0]
    c.drawImageRect(img, skia.Rect.MakeWH(img.width(), img.height()), skia.Rect.MakeWH(1920, 1080), _BLIT,
                    paint(blend="screen"))
    _blit(c, ctx.cache("s10_strips", 1920, 1080, _b.draw_strips, res=1.0)[0], 1080)
