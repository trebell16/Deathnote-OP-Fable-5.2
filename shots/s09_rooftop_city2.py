"""s09_rooftop_city.CITY2. Painter: s09_rooftop_citykit.Tw. Placement is unchanged: the city is one flat drawing per view in master space (view 1: the pixels of frame 499, carried by s09_rooftop_bg.city_h2; view 2: the pixels of frame 549, carried by city_hb); this module only says what stands in that drawing. and typed them here, with the frame they were read on. pitch.py: 23 .. 28 px on the left towers, 27 on T5, 33 on the slab, 50 .. 56 on the big right face) and checked by The window rows inside a face are generated (seeded). draw_sky_a(c, H)       sky of view 1 (in master space, so it rolls with the camera) draw_towers_a(c, H)    towers of view 1 + the light fall-off (call inside the caller's soft layer) draw_view_b(c, H)      sky + towers of view 2 (544..554)"""
import math

from dn import *
import numpy as np
import skia

from .s09_rooftop_citykit import Tw, poly_path, soft_group, sky_glow, skyline_glow
from . import s09_rooftop_citykit as _kit

__all__ = ["draw_sky_a", "draw_towers_a", "draw_view_b", "TOWERS_A", "TOWERS_B"]

VP = (1960.0, 4850.0)
VPL = (1500.0, 4850.0)        # the towers left of Light lean less (read on 499 / 509: 0.17 .. 0.28 px per px)


def _mat(H):
    return skia.Matrix.MakeAll(*[float(v) for v in np.asarray(H, float).ravel()])


PALE, HAZY, MID, NEAR, SHADE = "#b9b0a6", "#a39d94", "#8f8b83", "#807c75", "#57534c"
SOFT_A = 0.38        # the towers are painted at this share of the picture's resolution and enlarged (softness)


def _a(name, tl, tr, tone, wa, pitch, vp=VP, **kw):
    return Tw(tl, tr, vp, tone, wa=wa, pitch=pitch, name=name, **kw)


TOWERS_A = [
    # ---- behind the front rows: two wide hazy faces that close the gaps under the skyline behind Light (their
    #      roofs are hidden behind him on 499 / 509; placed by me under the typed base line _BASE_A)
    _a("BGa", (330, 432), (560, 402), PALE, 0.26, 20, vp=VPL),
    _a("BGb", (560, 468), (800, 440), HAZY, 0.34, 22, vp=VPL),
    # ---- far left, seen on 484 .. 494 (read on 489 through its placement; the master is stretched there, so the
    #      numbers are large): the long block A with its dark side (A2: its lower step further left, seen on 484),
    #      the pale tower B behind Light's hair, LZ between B and LA (the sky ends at about y 560 there on 529 .. 539)
    _a("A2", (-1900, 1080), (-1170, 1000), HAZY, 0.40, 41, bay=62),
    _a("B", (-615, 580), (-345, 545), PALE, 0.30, 36, bay=55),
    _a("LZ", (-345, 590), (-75, 562), PALE, 0.28, 30, bay=40),
    _a("A", (-1170, 830), (-690, 715), HAZY, 0.48, 41, bay=62, side=(-590, 725), side_tone="#4b463d"),
    # ---- left of Light on 499 .. 509 (read on 499 and 509)
    _a("LB", (195, 340), (345, 318), "#a29990", 0.30, 20, vp=VPL, boxes=((0.45, 1.0, 1.3),)),
    _a("LA", (-70, 405), (90, 415), "#b4aaa0", 0.40, 22, vp=VPL, side=(128, 428), side_tone="#4f493f"),
    _a("LD", (425, 455), (660, 430), "#87837c", 0.50, 24, vp=VPL),
    _a("LC", (125, 568), (345, 538), "#86827a", 0.80, 23, vp=VPL, side=(405, 548), side_tone="#4a453c",
       boxes=((0.72, 1.0, 1.6),)),
    # ---- the lower left, seen from above on 514 .. 539 (read roughly on 529)
    _a("G1", (-760, 1160), (-420, 1120), MID, 0.50, 26),
    _a("G2", (-1050, 1430), (-640, 1390), MID, 0.52, 28, side=(-600, 1400)),
    _a("G3", (-330, 1500), (20, 1470), NEAR, 0.55, 28),
    _a("T6C", (1500, 150), (2000, 3), "#9c9891", 0.70, 52, kind=1, bay=50, boxes=((0.27, 0.41, 0.9), (0.44, 0.58, 0.9))),
    _a("T7", (2000, 20), (2500, -80), "#8a867f", 0.64, 52, kind=1, bay=50),
    _a("T5A", (1229, 187), (1358, 137), "#85827b", 0.55, 24),
    _a("T5B", (1358, 137), (1512, 127), "#94918a", 0.50, 26, boxes=((0.48, 0.74, 0.9),)),
    _a("T2F", (800, 46), (952, 38), "#a6a29b", 0.36, 19, kind=2, side=(767, 95), side_tone="#807c75",
       boxes=((0.66, 0.9, 0.9),)),
    # the low slab stands in front of the tall tower: its shaded left side is the dark stripe along T2's edge
    _a("T4F", (1033, 410), (1250, 392), "#88857e", 0.56, 30, boxes=((0.03, 0.32, 0.8), (0.43, 0.98, 1.2))),
    _a("T4S", (983, 415), (1033, 410), "#4a453e", 0.30, 30, kind=3),
]
# under this line (typed in master space, a little below the roofs read above) everything is city: the depth
# between the towers is one shaded hazy mass with faint floors, so no sky shows between two towers lower down
_BASE_A = poly_path([(-2700, 1200), (-1900, 1110), (-1170, 1020), (-1170, 870), (-690, 760), (-615, 650), (-345, 615),
                     (-75, 605), (125, 596), (345, 566), (425, 490), (660, 462), (800, 446), (983, 436), (1250, 416),
                     (1500, 300), (2700, 200), (2700, 3300), (-2700, 3300)])
_BASE_TW = Tw((-2700, 520), (2700, 520), VP, "#6c675d", wa=0.50, pitch=24, name="base")
_DARKBOX = poly_path([(1777, 55), (1920, 47), (1990, 44), (1990, 240), (1920, 250), (1800, 275)])

SKY_A = [(0, "#ffe1bf"), (250, "#fee0be"), (400, "#fdd4ac"), (480, "#fed8a1"), (570, "#ffdc96")]


def draw_sky_a(c, H):
    soft_group(c, lambda cv: _sky_a(cv, H), 0.34)          # a smooth picture: painted small, enlarged once


def _sky_a(c, H):
    c.save()
    c.concat(_mat(H))
    y0, y1 = SKY_A[0][0], SKY_A[-1][0]
    c.drawPaint(paint(shader=lin((0, y0), (0, y1), [s[1] for s in SKY_A], [(s[0] - y0) / float(y1 - y0) for s in SKY_A])))
    # the low sun behind the towers of the middle: the sky is deeper orange between them (509: #f9ce8a at 1080,240)
    c.drawPaint(paint(shader=rad((1090, 430), 420.0, ["#f8c98480", "#f9cc8c40", "#f9cc8c00"], [0, 0.55, 1.0])))
    c.restore()
    # the yellow that hugs the skyline (the sky is deep yellow right above every roof, 499: #ffd68a .. #ffd27e)
    skyline_glow(c, lambda cv, p: _sil_a(cv, H, p), SKYGLOW_A, "#ffcf6c")


def draw_towers_a(c, H):
    """Towers of view 1.  Call inside a layer: the fall-off of the light is laid over what is painted in it."""
    soft_group(c, lambda cv: _towers_a(cv, H), SOFT_A)


def _towers_a(c, H):
    c.save()
    c.concat(_mat(H))
    c.save()
    c.clipPath(_BASE_A, skia.ClipOp.kIntersect, True)
    _BASE_TW.draw(c)
    c.restore()
    for t in TOWERS_A:
        t.draw(c)
    c.drawPath(_DARKBOX, paint("#5a5146"))
    # half of the fall-off of the light runs down the towers themselves (it deepens as the view tilts down on them)
    c.drawPaint(paint(shader=lin((0, 0), (0, 1080), ["#14110e00", "#14110e06", "#14110e3a", "#14110e66", "#14110e84"],
                                 [0, 0.22, 0.52, 0.8, 1.0]), blend="srcatop"))
    c.restore()
    # the light falls off toward the bottom of the frame (fixed to the screen; T2 reads 172 at y 250 and 105 at
    # y 600, LC 104 at 650 and 70 at 900): four chosen opacities of one dark tone
    c.drawPaint(paint(shader=lin((0, 0), (0, 1080), ["#14110e00", "#14110e06", "#14110e3a", "#14110e66", "#14110e84"],
                                 [0, 0.22, 0.52, 0.8, 1.0]), blend="srcatop"))
    # the lower left corner lies deepest in shadow on every drawing of this view (489: 60, 499: 68, 509: 64)
    c.drawPaint(paint(shader=rad((0, 1080), 760.0, ["#100e0cb4", "#100e0c50", "#100e0c00"], [0, 0.55, 1.0]), blend="srcatop"))
    sky_glow(c, lambda cv, p: _sil_a(cv, H, p), GLOW_A, "#c6ae84")
    _kit._SOFTEN["args"] = (lambda cv, p: _sil_a(cv, H, p), GLARE_A[0], GLARE_A[1])
    return "soften"


GLOW_A = ((110.0, 0.85), (45.0, 0.60))       # (reach px, strength)
GLARE_A = (60.0, 1.0)                        # roofs near open sky go out of focus: (reach px, amount)
SKYGLOW_A = ((70.0, 0.85), (22.0, 0.35))


def _sil_a(cv, H, p):
    cv.save()
    cv.concat(_mat(H))
    cv.drawPath(_BASE_A, p)
    for t in TOWERS_A:
        t.draw_sil(cv, p)
    cv.drawPath(_DARKBOX, p)
    cv.restore()


VPB = (1900.0, 4600.0)        # verticals of view 2: the two dark gaps lean 0.10 .. 0.17 px per px (read on 554)


def _b(name, tl, tr, tone, wa, pitch, **kw):
    return Tw(tl, tr, VPB, tone, wa=wa, pitch=pitch, name=name, **kw)


TOWERS_B = [
    _b("PB0", (-400, 235), (330, 200), "#b0a596", 0.30, 22),
    _b("PB1", (300, 172), (500, 160), "#aa9f90", 0.30, 22),
    _b("P1", (452, 100), (584, 95), "#a39889", 0.36, 22, side=(604, 106), side_tone="#5a544a", boxes=((0.2, 0.6, 1.0),)),
    _b("M1", (640, 235), (815, 225), "#8f8a84", 0.60, 30, boxes=((0.55, 0.95, 0.8),)),
    _b("M2", (680, -120), (862, -120), "#8c8780", 0.42, 34, bay=60),
    _b("W1", (850, -260), (1235, -260), "#928d84", 0.36, 46, bay=92),
    _b("W2", (1285, -260), (1405, -260), "#88837a", 0.36, 40, bay=60, side=(1235, -260), side_tone="#3b3631"),
    _b("W3", (1465, -260), (2200, -260), "#847f78", 0.38, 40, bay=88, side=(1405, -260), side_tone="#2c2925"),
]
_BASE_B = poly_path([(-600, 345), (330, 310), (500, 262), (640, 262), (815, 250), (850, 60), (2400, 60), (2400, 2600),
                     (-600, 2600)])
_BASE_TWB = Tw((-600, 200), (2400, 200), VPB, "#6f6a61", wa=0.42, pitch=30, name="baseb")
SKY_B = [(0, "#ffd3a1"), (100, "#fcc997"), (170, "#f9c392"), (300, "#f9c392")]
GLOW_B = ((110.0, 0.85), (45.0, 0.60))
GLARE_B = (60.0, 1.0)
SKYGLOW_B = ((60.0, 0.55),)


def _sil_b(cv, H, p):
    cv.save()
    cv.concat(_mat(H))
    cv.drawPath(_BASE_B, p)
    for t in TOWERS_B:
        t.draw_sil(cv, p)
    cv.restore()


def _sky_b(c, H):
    c.save()
    c.concat(_mat(H))
    y0, y1 = SKY_B[0][0], SKY_B[-1][0]
    c.drawPaint(paint(shader=lin((0, y0), (0, y1), [s[1] for s in SKY_B], [(s[0] - y0) / float(y1 - y0) for s in SKY_B])))
    c.drawPaint(paint(shader=rad((720, 190), 420.0, ["#fbe171ff", "#fed67fd0", "#ffd38200"], [0, 0.4, 1.0])))
    c.restore()
    skyline_glow(c, lambda cv, p: _sil_b(cv, H, p), SKYGLOW_B, "#fde46c")


def _towers_b(c, H):
    c.save()
    c.concat(_mat(H))
    c.save()
    c.clipPath(_BASE_B, skia.ClipOp.kIntersect, True)
    _BASE_TWB.draw(c)
    c.restore()
    for t in TOWERS_B:
        t.draw(c)
    # the light falls off down the walls (554: the right wall reads 0x5d at y 300 and 0x30 at y 800)
    c.drawPaint(paint(shader=lin((0, 0), (0, 1080), ["#14110e00", "#14110e10", "#14110e58", "#14110e8c", "#14110eac"],
                                 [0, 0.15, 0.45, 0.75, 1.0]), blend="srcatop"))
    c.restore()
    c.drawPaint(paint(shader=lin((0, 0), (0, 1080), ["#14110e00", "#14110e34", "#14110e88"], [0, 0.5, 1.0]), blend="srcatop"))
    sky_glow(c, lambda cv, p: _sil_b(cv, H, p), GLOW_B, "#c6ae84")
    _kit._SOFTEN["args"] = (lambda cv, p: _sil_b(cv, H, p), GLARE_B[0], GLARE_B[1])
    return "soften"


def draw_view_b(c, H):
    soft_group(c, lambda cv: _sky_b(cv, H), 0.34)
    soft_group(c, lambda cv: _towers_b(cv, H), SOFT_A, blur=3.0)
