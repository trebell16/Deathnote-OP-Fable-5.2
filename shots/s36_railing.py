"""Shot 36 (frames 3893..4030): Light at an iron railing under a stormy teal sky, facing camera with his head bowed, dark post + white glow at the far left, rain. Static camera. (background); the left arm is 14 key drawings typed from 3893 .."""
from dn import *
import skia

from .s36_railing_bg import draw_sky_static, draw_clouds, draw_post, draw_railing
from .s36_railing_fig import draw_static, draw_arm
from .s36_railing_rain import draw_rain_soft


def _static(c):
    draw_sky_static(c)


def _rail(c):
    draw_post(c)
    draw_railing(c)


def draw(c, f, ctx):
    img, _ = ctx.cache("s36_sky", 1920, 1080, _static, res=0.5)
    draw_image(c, img, 0, 0, 1920, 1080)
    draw_clouds(c, f, ctx)
    draw_rain_soft(c, f)
    # post + railing never change: drawn once (their blur layers are slow), kept with transparency
    rail, _ = ctx.cache("s36_rail", 1920, 1080, _rail, res=1.0)
    draw_image(c, rail, 0, 0, 1920, 1080)
    body, _ = ctx.cache("s36_fig_body", 306, 801, lambda cv: (cv.translate(-333, -297), draw_static(cv)), res=1.0)
    draw_image(c, body, 333, 297, 306, 801)
    draw_arm(c, f)
