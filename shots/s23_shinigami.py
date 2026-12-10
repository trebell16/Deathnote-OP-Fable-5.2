"""Shot 23 (frames 2842..2956): slow diagonal pan across a wall of shinigami heads (red crested one over a bone jaw, big green grinning one, blue stitched one, grey long-haired skull, jewelled gold skull, dark one with a red eye, furry goggle-eyed one, horned skull, bead chain, Rem)."""
import math

from dn import *
import skia

from .s23_shinigami_cam import cam_matrix, cam_D, cam_coef, ZOOM, F0, F1    # noqa: F401
from . import s23_shinigami_heads as H
from . import s23_shinigami_a as _A      # noqa: F401  (pass-3 red head; its bone + beard are still used)
from . import s23_shinigami_a1 as _A1
from . import s23_shinigami_b as _B
from . import s23_shinigami_c as _C
from . import s23_shinigami_d as _D
from . import s23_shinigami_d2 as _D8
from . import s23_shinigami_e as _E
from . import s23_shinigami_g as _G
from . import s23_shinigami_gw as _GW
from . import s23_shinigami_rem as _REM
from . import s23_shinigami_f as _F
from . import s23_shinigami_f2 as _F2
from . import s23_shinigami_i2 as _I2
from . import s23_shinigami_g2 as _G2


def background(c):
    c.drawPaint(paint("#000"))
    c.drawPaint(paint(shader=rad((1975, 1110), 830,
                                 ["#858183", "#4a4849", "#202020", "#070707", "#00000000"],
                                 [0, 0.21, 0.42, 0.66, 1.0])))


A = H.Head("A7", _A1.KEY, _A1.BBOX, _A1.draw_A)
A.pure = True
A.dim = 0.09
B = H.Head("B8", _B.KEY, _B.BBOX, _B.draw_B)
B.pure = True
B.shade = [("150,450! 420,430! 620,700! 700,1000! 300,1080! 100,800!", "#2a2f20", 0.35, 60)]
B.dim = 0.04
D = H.Head("D8", _D8.KEY, _D8.BBOX, _D8.draw_D)     # pass 8: s23_shinigami_d2.py (key 2882)
D.pure = True
C = H.Head("C5", _C.KEY, _C.BBOX, _C.draw_C)
C.pure = True          # pass 5: same flat layer as A (pure pan shift)
E = H.Head("E6", _E.KEY, _E.BBOX, _E.draw_E, par=_E.PAR)
E.pure = True
D2 = H.Head("D2b5", _D.KEY_BODY, _D.BODY_BBOX, _D.draw_body)    # D's body behind the blue skull (pass 5; was heads.D2)
D2.pure = True
G = H.Head("G8b", _GW.KEY, _GW.BBOX, _GW.draw_G)      # pass 6: s23_shinigami_gw.py (key 2938)
G.pure = True          # flat layer, pure pan shift (goggle glow checked at 2956)
G.shade = [("-90,-310! 600,-310! 600,-70! -90,-60!", "#5a4a4e", 0.50, 18),     # pass 8: edge raised (it dimmed the lit brow fur)
           ("-90,640! 620,640! 620,1010! -90,1010!", "#3a2a2e", 0.38, 60)]
G2B = H.Head("G2b7", _G2.KEY, _G2.BBOX, _G2.draw_G2)     # pass 7: s23_shinigami_g2.py (key 2920)
G2B.pure = True        # pure pan shift
I = H.Head("I7", _I2.KEY, _I2.BBOX, _I2.draw_I)      # pass 7: s23_shinigami_i2.py (key 2956)
I.pure = True          # pure pan shift (the old zoom put the eye 35 px low at 2912: early entry)
F = H.Head("F7", _F2.KEY, _F2.BBOX, _F2.draw_F)     # pass 7: s23_shinigami_f2.py (key 2956)
F.pure = True
F.parxy = (0.975, 1.0)
REM = H.Head("H8c", _REM.KEY, _REM.BBOX, _REM.draw_H, par=_REM.PAR)      # pass 6: s23_shinigami_rem.py (key 2956)
REM.pure = True        # follows the pan table, no zoom (nose checked on 2940 / 2950 / 2956)
REM.dim = 0.0
REM.shade = [("1290,500! 1560,515! 1600,640! 1570,770! 1290,770!", "#2a2930", 0.33, 25)]
BEADS = H.Head("beads8", _F2.KEY, _F2.BEADS_BBOX, _F2.draw_beads)
BEADS.pure = True
BEADS.parxy = (0.98, 1.0)   # pass 8: read on 2890 / 2906 / 2926: the chain runs 10..25 px behind the pan in x, like F

# paint order, back -> front
ORDER = [REM, I, G, G2B, B, F, BEADS, E, D, D2, A, C]


def head_matrix(f, head):
    if getattr(head, "pure", False):
        d, dk = cam_D(f), cam_D(head.key)
        px, py = getattr(head, "parxy", (head.par, head.par))        # per-axis pan factor (pass 7: F)
        return skia.Matrix.Translate((d[0] - dk[0]) * px, (d[1] - dk[1]) * py)
    return cam_matrix(f, head.key, head.par)


def place(c, f, ctx, head):
    x0, y0, w, h = head.bbox
    m = head_matrix(f, head)
    # cull: screen box of the bbox
    r = m.mapRect(skia.Rect.MakeXYWH(x0, y0, w, h))
    if r.right() < -5 or r.left() > 1925 or r.bottom() < -5 or r.top() > 1085:
        return

    def fn(cv):
        cv.translate(-x0, -y0)
        head.draw(cv)
        dim = getattr(head, "dim", 0.0)            # pass 7: overall darkening of one head (black over its own pixels)
        if dim > 0:
            fill(cv, rect(x0, y0, w, h), "#000000", a=dim, blend="srcatop")
        for pts, colr, al, bl in getattr(head, "shade", ()):      # soft shade shapes over the head's own pixels
            fill(cv, pts, colr, a=al, blend="srcatop", blur=bl)

    img, ppa = ctx.cache(("s23", head.name), w, h, fn, res=1.12)
    with xf(c, m=m):
        draw_image(c, img, x0, y0, w, h, cubic=False)


def top_shade(c):
    with layer(c):
        fill(c, rect(0, 0, 1920, TOP_H), shader=lin((0, 0), (0, TOP_H), [col("#000000", TOP_A), col("#000000", 0.0)]))
        fill(c, rect(0, 0, 1920, TOP_H), shader=lin((0, 0), (1920, 0), [col("#000000", TOP_L), col("#000000", 1.0)]),
             blend="dstin")


TOP_A, TOP_H, TOP_L = 0.30, 480, 0.35


def draw(c, f, ctx):
    background(c)
    for hd in ORDER:
        place(c, f, ctx, hd)
    for hd in ORDER:
        if hd.live is not None:
            with xf(c, m=head_matrix(f, hd)):
                hd.live(c, f)
    top_shade(c)
