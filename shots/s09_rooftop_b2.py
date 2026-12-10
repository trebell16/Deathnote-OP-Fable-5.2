"""Shot 9, frames 632..697 (called by shots/s09_rooftop_b.py for f >= 631.5): L walks toward the camera on his rooftop block at dusk, the view pushes in to his bust, his face and into one eye, then darkens to black. 674, 679, 683 as an overlay on 688, 688)."""
import importlib
import math

from dn import *
import numpy as np
import skia

from .s09_rooftop_b2_kit import Sim, pt, phase, steps, U_OF, BGM, BGR, draw_block
from .s09_rooftop_b2_city import draw_city, near_fix
from .s09_rooftop_b2_fig import full_key, full_mix, draw_full, FULL_SIZE
from .s09_rooftop_b2_w3 import draw_w3, draw_w3_mix, W3, W3_TWEEN
from .s09_rooftop_b2_face import draw_face, FACES
from .s09_rooftop_b2_eye import CAM688
from .s09_rooftop_b2_e679 import draw_679
from .s09_rooftop_b2_e688 import draw_688
from .s09_rooftop_b2_e683 import draw_683_over
from .s09_rooftop_b2_lfig2 import L2 as _L2, draw_l2 as _draw_l2, draw_head2 as _draw_head2

NEW_L = True


I = Sim()

FADE = Track([(688, 1.0), (689, 0.884), (690, 0.841), (691, 0.712), (692, 0.654), (693, 0.512), (694, 0.470), (695, 0.462),
              (696, 0.264), (697, 0.167)])


STEP = {
    629: Sim.of(0.78951, -1.129, 39.3, 46.3).inv(),
    644: Sim.of(1.66725, -3.666, -741.0, 40.6),
    649: Sim.of(0.70025, 0.919, 320.2, 36.2).inv(),
    654: Sim.of(1.12846, -0.423, -134.0, 34.8),
    659: Sim.of(0.69002, 0.077, 468.4, 86.3).inv(),
    664: Sim.of(1.34257, 1.864, -466.1, -153.5),
    669: Sim.of(1.29494, 0.137, -420.9, -98.3),
    674: Sim.of(2.15289, -0.109, -1662.9, -284.7),
}
DERIVED = {}                     # drawings that stand in for a neighbour: drawing -> (typed drawing, its placement)
TWEENED = (634, 639)             # drawings whose next drawing has the same shapes: real in-betweens
if NEW_L:                        # the new drawings do not share their shapes: with MIXING off an in-between carries the
    for _d in (634, 639):        # earlier drawing along the move that takes its two anchors onto the next drawing's
        STEP[_d] = Sim.seg(_L2[_d][0], _L2[_d][1], _L2[_d + 5][0], _L2[_d + 5][1])


def _fig(c, ctx, d, sim=None):
    """The figure of drawing d (under a similarity for the in-between frames)."""
    if NEW_L and d in _L2:
        _draw_l2(c, d, sim)
    elif d in FULL_SIZE:
        draw_full(c, full_key(d), FULL_SIZE[d] * (sim.s if sim is not None else 1.0), sim)
    elif d in W3:
        draw_w3(c, d, sim, head=_draw_head2 if NEW_L else None)
    elif d in FACES:
        draw_face(c, d, sim)
    elif d == 679:
        with xf(c, m=(sim.matrix() if sim is not None else skia.Matrix())):
            draw_679(c)
    elif d in DERIVED:
        k, m = DERIVED[d]
        _fig(c, ctx, k, m if sim is None else sim * m)


NEAR_EDGE = {644: (1315, 1395), 649: (1403, 1437), 654: (1497, 1527), 659: (1609, 1637), 664: (1600, 1640), 669: (1690, 1720),
             674: (1790, 1810)}            # 664..674: the edge is hidden behind the hair; no sky may show right of it
NEAR_FIX = {d: (near_fix(BGR[d], *NEAR_EDGE[d]) if d in NEAR_EDGE else (0.0, 0.0)) for d in BGR}


def _earlier_half(c, ctx, u):
    """Frame 632: the drawing before 634 belongs to the other half of the shot (s09_rooftop_b1).  The in-between is
    that earlier drawing carried u of the way, so the other half's own picture is asked for at the moment of ITS
    cadence that stands u of the way from 629 to 634.  False when that module cannot draw it."""
    try:
        b1 = importlib.import_module("shots.s09_rooftop_b1")
        lo, hi, want = 630.5, 632.4999, 629.0 + 5.0 * u
        for _ in range(30):
            mid = 0.5 * (lo + hi)
            if b1.pose_time(mid) < want:
                lo = mid
            else:
                hi = mid
        b1.draw(c, 0.5 * (lo + hi), ctx)
        return True
    except Exception:
        return False


def _scene(c, ctx, d0, u):
    """The picture between drawing d0 and d0 + 5, the fraction u of the way.  ROUND 6: an in-between is always the
    EARLIER drawing alone, moved (or tweened toward the next one where the two share their shapes); the next
    drawing appears complete on the first frame of its hold (pt)."""
    if d0 < 634 and u > 1e-6 and _earlier_half(c, ctx, u):
        return
    (k0, x0), (k1, x1) = NEAR_FIX.get(d0, (0.0, 0.0)), NEAR_FIX.get(d0 + 5, NEAR_FIX.get(d0, (0.0, 0.0)))
    draw_city(c, ctx, BGM[d0].mix(BGM[d0 + 5], u), BGR[d0].mix(BGR[d0 + 5], u), (k0 + (k1 - k0) * u, x0 + (x1 - x0) * u))
    draw_block(c, d0, u)
    if u < 1e-6:
        _fig(c, ctx, d0)
    elif d0 in TWEENED and not NEW_L:
        draw_full(c, full_mix(full_key(d0), full_key(d0 + 5), u), FULL_SIZE[d0] + (FULL_SIZE[d0 + 5] - FULL_SIZE[d0]) * u)
    elif d0 in W3_TWEEN and not NEW_L:    # waist-up drawings: same shapes, point-by-point in-betweens
        draw_w3_mix(c, d0, u)
    elif d0 < 634:                        # 632 without the other half's module: the 634 drawing short of its place
        _fig(c, ctx, d0 + 5, STEP[d0].inv().part(1.0 - u))
    else:
        _fig(c, ctx, d0, STEP[d0].part(u))


STEP679 = Sim.of(1.35, 0.0, -517.9, -89.5)
PUSH679 = Track([(678, 0.0), (679, 0.008), (680, 0.0135), (681, 0.115), (682, 0.22)])
U_OF.update({634: (0.10, 0.18), 639: (0.07, 0.13), 644: (0.10, 0.19), 649: (0.15, 0.30), 654: (0.18, 0.35),
             659: (0.15, 0.28), 664: (0.15, 0.30), 669: (0.12, 0.26), 674: (0.04, 0.10)})
IN_SAMPLES = 12                                 # sub-frames of an in-between frame (up to 680)
SMEAR = 0.04                                    # how much the figure grows inside one in-between frame's shutter
# how much the figure grows from each drawing to the next (round numbers from STEP / FULL_SIZE): the bigger the
# step, the shorter the shutter of its two in-between frames, so every smear is about the same length on screen
ZOOM = {629: 1.27, 634: 1.43, 639: 1.42, 644: 1.67, 649: 1.43, 654: 1.13, 659: 1.45, 664: 1.34, 669: 1.29, 674: 2.15}


MIXING = True
MIX = {3.5: 0.25, 4.5: 0.50}                    # place in the five-frame cycle -> share of the next drawing
MIX_SOFT = 4.5
MIX_BLUR = {3.5: ((4.5, 4.5), (16.0, 16.0)), 4.5: ((14.0, 5.0), (26.0, 8.0))}


def _held(c, ctx, d):
    """The whole picture of held drawing d, as its three hold frames show it."""
    if d < 634:                                 # 629: the other half's drawing, as that half shows it on 630
        importlib.import_module("shots.s09_rooftop_b1").draw(c, float(d + 1), ctx)
    elif d < 679:
        _scene(c, ctx, d, 0.0)
    elif d == 679:
        with xf(c, m=STEP679.part(PUSH679(680.0 if MIX_FROM_680 else 678.0)).matrix()):
            draw_679(c)
    else:                                       # 684: the eye drawing as frame 683 shows it
        with xf(c, m=CAM688.matrix(683.0)):
            draw_688(c)
        draw_683_over(c)


MIX_FROM_680 = False                            # set while the 681 / 682 mixture is drawn (679 as it stands on 680)


def _mixed(c, f, ctx):
    """Frames x1 / x2 and x6 / x7 from 631 to 682: the held picture and the next one over it.  False = not such a
    frame."""
    global MIX_FROM_680
    n = int(math.floor(f + 0.5))
    ph = phase(n)
    if not MIXING or n < 631 or n > 682 or ph not in MIX:
        return False
    d0 = n - int(ph - 1.5)                      # 636 / 637 -> 634
    MIX_FROM_680 = d0 == 679                    # 681 / 682 start from the crept picture of frame 680
    try:
        b0, b1 = MIX_BLUR[ph]
        with layer(c, imf=skia.ImageFilters.Blur(b0[0], b0[1], skia.TileMode.kClamp)):
            _held(c, ctx, d0)
        with layer(c, a=MIX[ph], imf=skia.ImageFilters.Blur(b1[0], b1[1], skia.TileMode.kClamp)):
            c.drawColor(skia.Color(0, 0, 0))
            MIX_FROM_680 = False
            _held(c, ctx, d0 + 5)
    finally:
        MIX_FROM_680 = False
    return True


def draw(c, f, ctx):
    c.drawColor(skia.Color(0, 0, 0))
    if _mixed(c, f, ctx):
        return
    t = pt(f)
    if f <= 680.5 and t < 679.0:
        d0 = 629 + 5 * int(math.floor((t - 629.0) / 5.0 + 1e-9))
        _scene(c, ctx, d0, (t - d0) / 5.0)
    elif f < 682.5:                       # 678..682: the two-eyes drawing, carried on by the push-in (PUSH679)
        with xf(c, m=STEP679.part(PUSH679(f)).matrix()):
            draw_679(c)
    else:
        with xf(c, m=CAM688.matrix(max(f, 683.0))):
            draw_688(c)
        if f < 683.5:                     # 683 itself: its own fringe mass, skin gaps and the other eye's corner
            draw_683_over(c)
    if f > 688.0:
        fx.flash(c, 1.0 - FADE(min(f, 697.0)), "#000")


def mblur(f):
    if 682.5 <= f < 683.5:
        return None
    if MIXING and f < 682.5 and phase(int(math.floor(f + 0.5))) in MIX:
        return None                       # ROUND 8: a mixture of two held pictures, nothing moves inside the frame
    if f < 680.5:
        if phase(f) <= 3.0:
            return None                   # a held drawing
        d0 = 634 + 5 * int(math.floor((f - 632.5) / 5.0))
        if d0 < 634:
            return None                   # 632: the other half's drawing, as that half shows it
        u1, u2 = steps(d0)
        return IN_SAMPLES, clamp(SMEAR / (math.log(ZOOM.get(d0, 1.4)) * max(u2 - u1, 0.05)), 0.2, 0.9)
    return (8, 0.6) if f < 687.5 else None
