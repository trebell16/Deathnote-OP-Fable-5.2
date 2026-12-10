"""Shot 40 (frames 4576..4808): the last shot. White fade-in on a bitten apple in a pool of light on a dark green desk, keyboard behind; cross-dissolve (4641..4668) to the Death Note notebook in the same light; hold to the end."""
import math

from dn import *
import skia

from .s40_desk_bg import background
from .s40_desk_book import notebook
from .s40_desk_apple import apple, apple_shadow


WHITE = {4576: 0.99, 4579: 0.988, 4580: 0.980, 4581: 0.969, 4582: 0.969, 4583: 0.940, 4584: 0.923, 4585: 0.851,
         4586: 0.810, 4587: 0.768, 4588: 0.703, 4589: 0.666, 4590: 0.586, 4591: 0.515, 4592: 0.475, 4593: 0.428,
         4594: 0.404, 4595: 0.354, 4596: 0.305, 4597: 0.278, 4598: 0.228, 4599: 0.201, 4600: 0.138, 4601: 0.051,
         4602: 0.0}
DISSOLVE = {4639: 0.0, 4640: 0.009, 4641: 0.020, 4642: 0.058, 4643: 0.093, 4644: 0.114, 4645: 0.161, 4646: 0.183,
            4647: 0.245, 4648: 0.295, 4649: 0.326, 4650: 0.395, 4651: 0.423, 4652: 0.500, 4653: 0.559, 4654: 0.599,
            4655: 0.631, 4656: 0.631, 4657: 0.632, 4658: 0.709, 4659: 0.734, 4660: 0.815, 4661: 0.842, 4662: 0.919,
            4663: 0.919, 4664: 0.919, 4665: 0.935, 4666: 0.956, 4667: 1.0}


def table(tab, f):
    ks = sorted(tab)
    if f <= ks[0]:
        return tab[ks[0]]
    if f >= ks[-1]:
        return tab[ks[-1]]
    for a, b in zip(ks, ks[1:]):
        if a <= f <= b:
            return tab[a] + (tab[b] - tab[a]) * (f - a) / (b - a)
    return tab[ks[-1]]


def white_k(f):
    return table(WHITE, f)


POOL = path("95,728 160,688 260,648 400,620 540,610 680,611 800,622 900,640 980,664 1045,694 1090,726 1058,756 "
            "1000,786 920,812 820,834 700,848 580,850 460,836 340,810 230,782 140,756")


def pool(c):
    # a faint wide halo, then the pool itself; the far left end melts into the desk
    with layer(c, blur=45, a=0.45):
        fill(c, POOL, shader=lin((60, 0), (640, 0), ["#2a3a3a00", "#5a7670", "#8eb4a0"], [0, 0.4, 1]))
    with layer(c, blur=22):
        fill(c, POOL, shader=lin((60, 0), (640, 0), ["#2a3a3a00", "#4e6862", "#8aae9c", "#a8ccb6", "#b2d4be"], [0, 0.25, 0.5, 0.75, 1]))


# ---------------------------------------------------------------------------------------- notebook scene
def book_scene(c):
    background(c)
    pool(c)
    notebook(c)


def apple_scene(c):
    background(c)
    pool(c)
    apple_shadow(c)
    apple(c)


# ---------------------------------------------------------------------------------------- frame
HAZE_MASK = path("1250,-60 1980,-60 1980,120 1760,230 1560,320 1350,380 1000,390 680,340 700,250 900,150")


def _haze_tex(c):
    # noise texture in its own coordinates; placed at world (200, -150) and slid by the drift each frame
    fill(c, rect(0, 0, 2000, 900), shader=noise(0.0035, 0.006, 3, 21, color="#a4ae9e", gain=2.2, bias=-0.15))


def _haze_mask(c):
    fill(c, HAZE_MASK, "#ffffff", blur=40)


def drifting_haze(c, f, ctx):
    t = f - 4576
    tex, _ = ctx.cache("s40hazetex", 2000, 900, _haze_tex, res=0.5)
    msk, _ = ctx.cache("s40hazemask", 1920, 1080, _haze_mask, res=0.5)
    with layer(c, a=0.22, blend='screen'):
        draw_image(c, msk, 0, 0, 1920, 1080, cubic=False)
        draw_image(c, tex, 200 - 0.45 * t, -150 + 0.18 * t, 2000, 900, blend="srcin", cubic=False)


def draw(c, f, ctx):
    t = table(DISSOLVE, f)
    if t < 1.0:
        aimg, _ = ctx.cache("s40apple", 1920, 1080, apple_scene)
        draw_image(c, aimg, 0, 0, 1920, 1080, cubic=False)
    if t > 0.0:
        bimg, _ = ctx.cache("s40book", 1920, 1080, book_scene)
        draw_image(c, bimg, 0, 0, 1920, 1080, a=t, cubic=False)
    drifting_haze(c, f, ctx)
    wk = white_k(f)
    if wk > 0.0:
        c.drawPaint(paint("#fefbff", a=wk))
