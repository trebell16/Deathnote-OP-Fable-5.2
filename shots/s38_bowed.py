"""Shot 38 (frames 4121..4240): Light, head bowed, face in shadow, raises his open hand toward the camera under a teal storm sky; from about 4170 the camera pushes in. and 4123 (start pose); see NOTES."""
import math

from dn import *
import numpy as np
import skia

from .s36_railing_rain import draw_rain
from .s38_bowed_head import draw_neck, draw_head, HAIR_GLOW
from .s38_bowed_body import draw_torso, draw_arm, glow_spec, COLLAR_LINE


F0, F1 = 4121, 4240
C = (844.0, 57.5)                      # fixed point of the push-in (the same point in every frame)
# head scale of drawing n relative to key 4238 (drawings 0..9: camera at rest)
ZK = [0.8030] * 10 + [0.8055, 0.8122, 0.8212, 0.8322, 0.8460, 0.8601, 0.8752, 0.8904, 0.9076, 0.9246, 0.9428,
                      0.9609, 0.9803, 1.0000]
NDRAW = len(ZK)


def utime(f):
    """Drawing time of frame f: n on the three clean frames of drawing n, n + 0.5 / n + 0.75 on the two
    interpolated frames that lead to drawing n + 1."""
    g = f - (F0 + 1)
    if g <= 0:
        return 0.0
    n = math.floor(g / 5.0)
    r = g - 5.0 * n
    fr = 0.0 if r <= 2.0 else (0.5 if r <= 3.0 else 0.5 + 0.25 * (r - 3.0) if r <= 4.0 else 0.75 + 0.25 * (r - 4.0))
    return min(NDRAW - 1.0, n + fr)


def zoom_at(u):
    """Camera scale (relative to key 4238) at drawing time u."""
    i = min(NDRAW - 2, int(math.floor(u)))
    return ZK[i] + (ZK[i + 1] - ZK[i]) * (u - i)


def zmat(z):
    """Scale by z about the fixed point C."""
    return sim_matrix(z, 0.0, C[0] * (1.0 - z), C[1] * (1.0 - z))


def _blob(c, spec, color, blur, a=1.0):
    fill(c, path(spec), color, a=a, blur=blur)


def _sky(c):
    c.drawPaint(paint(shader=lin((0, 0), (1920, 0), ["#c6eeee", "#8fd2d5", "#65a3ab", "#679fa9", "#5a869b"],
                                 [0, 0.27, 0.62, 0.78, 1.0])))
    # lower part is bluer, upper part greener
    c.drawPaint(paint(shader=lin((0, 250), (0, 1080), ["#62a4b800", "#62a4b838"])))
    c.drawPaint(paint(shader=lin((0, 0), (0, 420), ["#7fc4b040", "#7fc4b000"])))
    # dark teal band coming down from the top, left of / behind the head
    _blob(c, "620,-60 920,-60 800,150 640,330 470,480 300,560 260,440 420,260 540,100", "#579c97", 60, 0.85)
    _blob(c, "640,40 800,20 760,220 640,360 540,340 600,180", "#559a95", 45, 0.5)
    # lighter streak between that band and the head, also running down to the left
    _blob(c, "900,-40 1100,-40 960,200 800,400 660,540 600,480 720,300 840,120", "#a5d6d0", 50, 0.55)
    # light ray at the top centre, running down to the right of the head
    _blob(c, "930,-40 1130,-40 1180,120 1230,330 1160,420 1100,250 1010,90", "#a2cdc8", 45, 0.75)
    # storm cloud, top right
    _blob(c, "1180,-80 2000,-80 2000,300 1820,250 1640,300 1470,330 1340,230 1240,90", "#27444a", 75, 1.0)
    _blob(c, "1420,-60 2000,-60 2000,150 1700,130 1500,90", "#1f3a40", 60, 0.9)
    _blob(c, "1380,230 1560,250 1640,330 1560,400 1420,370", "#3f676c", 50, 0.7)
    # blue patch at the right edge and the bluer band under the cloud
    _blob(c, "1660,250 1960,200 1960,420 1820,440 1680,380", "#3c6582", 55, 0.95)
    _blob(c, "1150,330 1400,380 1700,470 1960,470 1960,560 1650,560 1300,500 1120,430", "#5e98a6", 60, 0.6)
    # lighter blue-grey clouds, low right
    _blob(c, "1250,520 1500,500 1700,560 1640,680 1400,700 1220,640", "#6da5ae", 60, 0.55)
    _blob(c, "1700,560 1960,540 1960,720 1800,700", "#557a90", 50, 0.6)
    _blob(c, "1660,860 1960,820 1960,1100 1700,1100", "#70a8be", 60, 0.7)
    _blob(c, "1100,780 1400,760 1600,880 1500,1100 1150,1100", "#5f9db1", 70, 0.6)
    # white-aqua light at the left
    c.drawPaint(paint(shader=rad((-40, -40), 430, ["#f4fbfcf0", "#e8f6f7b0", "#d8f3f100"], [0, 0.35, 1.0])))
    c.drawPaint(paint(shader=rad((20, 430), 400, ["#dcf7f5c0", "#cff2f060", "#cff2f000"], [0, 0.5, 1.0])))
    _blob(c, "-60,600 260,560 330,800 200,1000 -60,1000", "#c6ecef", 70, 0.7)
    _blob(c, "300,820 520,800 560,1000 400,1100 280,1000", "#8cd2db", 70, 0.6)
    # soft mottling
    c.drawPaint(paint(shader=noise(0.0022, 0.0035, 4, 7.0, gain=0.9), a=0.16, blend="soft"))
    c.drawPaint(paint(shader=noise(0.006, 0.009, 3, 3.0, gain=0.8), a=0.07, blend="soft"))


def draw(c, f, ctx):
    u = utime(f)
    z = zoom_at(u)
    img, _ = ctx.cache("s38_sky", 1920, 1080, _sky, res=1.0)
    with xf(c, m=zmat(z / ZK[0])):
        draw_image(c, img, 0, 0, 1920, 1080)
    with xf(c, m=zmat(z)):
        # the sky brightens toward the lit (left / top) outline of the figure
        with glow_layer(c, 15, a=0.85):
            stroke(c, path(HAIR_GLOW, closed=False), "#dcdee9", 12)
            stroke(c, path(glow_spec(u), closed=False), "#dcdee9", 16)
            stroke(c, path(COLLAR_LINE, closed=False), "#dcdee9", 12)
        draw_neck(c)
        draw_torso(c)
        draw_arm(c, u)
        draw_head(c)
    draw_rain(c, f, gain=0.6)
