"""Shot 33, its tail on frames 3692..3695: the extreme close-up of L's eye (drawing L4, s33_corridor_leye.py, typed from frame 3691) goes on zooming in and darkens to black across the cut. These four frames belong to the next shot's file (s34_misastreet.py); it calls from .s33_corridor_tail import draw_tail draw_tail(c, f, ctx)            # paints the complete frame for 3692 <= f < 3696 (870,576), (855,555): the placement table L4_KEYS in s33_corridor.py; mean brightness of the frame 58.5, 65.3, 47.5, 22.6 (46.5 on 3691, 3.7 on 3696): FADE multiplies my picture so that its mean follows those numbers (the smear of the dark locks takes a little light off 3692 / 3693 too). each frame."""
from dn import *
import skia

from . import s33_corridor as S33
from . import s33_corridor_leye as LY

FADE = Track([(3691.0, 1.0), (3692.0, 0.88), (3693.0, 0.94), (3694.0, 0.66), (3695.0, 0.31), (3696.0, 0.0)])


def draw_tail(c, f, ctx):
    """Complete frame for 3692 <= f < 3696 (also valid for 3691: the shot's own last picture)."""
    c.drawPaint(paint("#000000"))
    k = float(FADE(f))
    if k <= 0.0:
        return
    img = ctx.cache("s33l4", W, H, LY.eye, res=2.0)[0]
    c.save()
    c.concat(S33.sim_matrix(S33._L4, LY.ANCHOR, f))
    with layer(c, blur=0.8 + 0.5 * clamp(f - 3691.0, 0.0, 4.0), bounds=(-8, -8, W + 8, H + 8)):
        draw_image(c, img, 0, 0, W, H)
    c.restore()
    if k < 1.0:
        c.drawPaint(paint("#000000", a=1.0 - k))
