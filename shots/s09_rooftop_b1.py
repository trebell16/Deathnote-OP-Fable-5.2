"""Shot 9, frames 560..631 (of 455..697): L from behind on the corner of his block, Light small on the far block; the camera pulls back and swings round until L faces us, small on his block, the city behind. 629 (see NOTES)."""
import math

from dn import *
import numpy as np
import skia

from .s09_rooftop_b1_kit import *          # noqa: F401,F403
from .s09_rooftop_b1_city import draw_city
from .s09_rooftop_b1_fig import *            # noqa: F401,F403
from .s09_rooftop_b1_fig import LF_A0, LF_A1
from .s09_rooftop_b1_lfig2 import L2 as _L2, draw_l2 as _draw_l2

NEW_L = True


_inv = np.linalg.inv


def _haze(c):
    """Light falls off toward the bottom of the frame (fixed to the screen)."""
    c.drawPaint(paint(shader=lin((0, 0), (0, 1080), ["#14110e00", "#14110e10", "#14110e48", "#14110e80"], [0, 0.4, 0.75, 1.0])))


# ---------------------------------------------------------------------------------------- blocks: sheen
_STREAKS = {}


def _streaks(key, n):
    """Positions (share of the way along the top edge), widths and strengths of the faint streaks on a face."""
    if key not in _STREAKS:
        rg = rng_for("s09b1streak", key)
        _STREAKS[key] = [(rg.uniform(0.03, 0.97), rg.uniform(0.012, 0.05), rg.uniform(-1.0, 1.0)) for _ in range(n)]
    return _STREAKS[key]


def _block_style(c, name, n, p, pts, a):
    """Sheen of a block face: faint soft streaks (on the side faces they run down the face, on the lit top they
    are upright reflections), and a thin dark line round the top.  Each streak is a quad with a gradient across
    it (clear - tone - clear), so nothing needs blurring."""
    P = [np.asarray(q, float) for q in pts[:4]]
    with clip(c, p):
        if n == "top":
            ys = [q[1] for q in P]
            y0, y1 = min(ys) - 20.0, max(ys) + 20.0
            for s, w, k in _streaks((name, n), 9):
                x = P[0][0] + (P[1][0] - P[0][0]) * s * 0.5 + (P[2][0] - P[3][0]) * s * 0.5 + (P[3][0] - P[0][0]) * 0.5
                hw = 24.0 + 600.0 * w
                rgb = "#ffffff" if k > 0 else "#000000"
                al = (0.07 * k if k > 0 else -0.10 * k) * a
                c.drawRect(skia.Rect.MakeLTRB(x - hw, y0, x + hw, y1),
                           paint(shader=lin((x - hw, 0), (x + hw, 0), [col(rgb, 0.0), col(rgb, al), col(rgb, 0.0)])))
        else:
            xs, ys = [q[0] for q in P], [q[1] for q in P]
            y0, y1 = max(-20.0, min(ys) - 20.0), min(1100.0, max(ys) + 20.0)
            for s, w, k in _streaks((name, n), 6):
                x = P[0][0] + (P[1][0] - P[0][0]) * s
                hw = 18.0 + 420.0 * w
                rgb = "#ffffff" if k > 0 else "#000000"
                al = (0.035 * k if k > 0 else -0.07 * k) * a
                c.drawRect(skia.Rect.MakeLTRB(x - hw, y0, x + hw, y1),
                           paint(shader=lin((x - hw, 0), (x + hw, 0), [col(rgb, 0.0), col(rgb, al), col(rgb, 0.0)])))
    if n == "top":
        stroke(c, p, "#1d1c20", 2.0, a=0.6 * a, closed=True)


_B1_SHAFT = {584: [(1320, 750), (1467, 908), (1468, 1090), (1352, 1090)],
             589: [(1340, 480), (1575, 700), (1570, 1090), (1350, 1090)]}


def _b1_shaft(c, d0, u):
    a, b = _B1_SHAFT.get(d0), _B1_SHAFT.get(d0 + 5)
    if a is None and b is None:
        return
    if a is not None and b is not None:
        pts, al = np.asarray(a, float) * (1 - u) + np.asarray(b, float) * u, 1.0
    elif a is not None:
        pts, al = np.asarray(a, float), 1.0 - u
    else:
        pts, al = np.asarray(b, float), u
    if al > 0.0:
        fill(c, poly_path(pts), "#000", a=al, blur=1.5, shader=lin((0, 480), (0, 1080), ["#2f2e31", "#1b1b1c"]))


def _anch(names, pts):
    return aff_fit([LB_ANCH[n] for n in names], pts)


_BODY = ("N", "SH", "AP", "HP", "CF")
_LEGS = ("HP", "CR", "FT", "LF")
_LB = {                                      # upper body
    569: np.eye(3),
    564: _anch(("N", "SH", "AP", "CF"), [(135, 282), (215, 340), (145, 470), (335, 610)]),
    574: _anch(_BODY, [(168, 256), (214, 296), (161, 424), (175, 546), (321, 551)]),
    579: _anch(_BODY, [(189, 243), (236, 271), (208, 359), (202, 456), (321, 481)]),
}
_LL = {                                      # legs
    569: np.eye(3),
    564: _LB[564],
    574: _anch(_LEGS, [(175, 546), (139, 671), (383, 935), (100, 975)]),
    579: _anch(_LEGS, [(202, 456), (171, 556), (346, 781), (139, 821)]),
}
_LB[584] = _anch(_BODY, [(221, 264), (242, 282), (221, 355), (219, 427), (283, 441)])
_LL[584] = _anch(_LEGS, [(219, 427), (224, 514), (305, 664), (194, 668)])
_H559 = h3(CAMS[(559, 'el')][564])
_LB[559] = _inv(_H559) @ _LB[564]
_LL[559] = _inv(_H559) @ _LL[564]
_LHEAD = {564: (draw_lhead564, 564), 569: (None, 569), 574: (draw_lhead574, 574), 579: (draw_lhead574, 574),
          584: (draw_lhead574, 574)}
_LREFL = {564: 0.0, 569: 0.0, 574: 0.5, 579: 0.55, 584: 0.5}
_LSOFT = {579: 0.9, 584: 1.0}
# the small figures after the swing: (drawing function, anchors in its own pixels: top of the hair, front foot)
_LSMALL = {"side": (draw_lside, (266, 210), (298, 550)), "front": (draw_lfront, LF_A0, LF_A1)}
# drawing -> (which small figure, where its two anchors sit on that drawing)
_LS = {589: ("side", (252, 210), (290, 558)), 594: ("side", (266, 210), (298, 550)),
       599: ("front", (278, 205), (305, 535)), 604: ("front", (300, 194), (314, 504)), 609: ("front", (330, 190), (346, 516)),
       614: ("front", (360, 190), (380, 530)), 619: ("front", (410, 170), (434, 550)), 624: ("front", (476, 164), (490, 564)),
       629: ("front", LF_A0, LF_A1), 634: ("front", (662, 138), (630, 700))}
if NEW_L:
    # every held drawing has its own figure, typed in its own frame's pixels; its two anchors (top of the hair, near
    # foot) place it on the neighbouring drawings for the frames between (the old mechanism, fed the new drawings)
    for _d, (_a0, _a1) in _L2.items():
        _LSMALL["n%d" % _d] = ((lambda c, _d=_d: _draw_l2(c, _d)), _a0, _a1)
        _LS[_d] = ("n%d" % _d, _a0, _a1)
    _LS[634] = ("n629", (668, 128), (635, 722))        # toward the first drawing of the other half (its typed anchors)
    # 581 / 582: the 584 drawing arrives from where the old back view stood on 579 (through that figure's placements)
    _LS[579] = ("n584", tuple(h_apply(_LB[579] @ _inv(_LB[584]), [_L2[584][0]])[0]),
                tuple(h_apply(_LL[579] @ _inv(_LL[584]), [_L2[584][1]])[0]))


def _pl(table, d0, u):
    m0, m1 = table.get(d0), table.get(d0 + 5)
    if m0 is None:
        return m1
    if m1 is None or u <= 0.0:
        return m0
    return sim_lerp(m0, m1, u)


def _draw_lsmall(c, d0, u):
    """The small L of drawings 589..: the figure of the nearer drawing, travelling between its two placements."""
    d = d0 if (u < 0.5 and d0 in _LS) or (d0 + 5) not in _LS else d0 + 5
    if d not in _LS:
        return False
    name = _LS[d][0]
    fn, a0, a1 = _LSMALL[name]

    def place(dd):
        if dd in _LS and _LS[dd][0] == name:
            return sim_from(a0, a1, _LS[dd][1], _LS[dd][2])
        if dd in _LS:                                   # another figure there: ride on its anchors
            o = _LSMALL[_LS[dd][0]]
            return sim_from(o[1], o[2], _LS[dd][1], _LS[dd][2]) @ _inv(sim_from(o[1], o[2], a0, a1))
        return None

    m0, m1 = place(d0), place(d0 + 5)
    if m0 is None and m1 is None:
        return False
    M = m0 if m1 is None else m1 if m0 is None else sim_lerp(m0, m1, u)
    with xf(c, m=mat(M)):
        fn(c)
    return True


def _draw_l(c, d0, u):
    """L on drawing d0, u of the way to the next one."""
    if d0 >= 589 or (d0 == 584 and (u >= 0.5 or NEW_L)) or (NEW_L and d0 == 579 and u >= 0.5):
        if _draw_lsmall(c, d0, u):
            return
    if d0 == 559 and u < 0.5:
        with xf(c, m=mat(sim_lerp(np.eye(3), _H559, u))):
            draw_lbig559(c)
        return
    mb, ml = _pl(_LB, d0, u), _pl(_LL, d0, u)
    if mb is None:
        return
    d = d0 if (u < 0.5 or (d0 + 5) not in _LHEAD) else d0 + 5       # whose head / softness is shown
    if d not in _LHEAD:
        d = d0 + 5
    if d not in _LHEAD:
        return
    def body():
        with xf(c, m=mat(ml)):
            draw_lback_legs(c, low=0.42, refl=_LREFL.get(d, 0.0))
        with xf(c, m=mat(mb)):
            head, hk = _LHEAD[d]
            draw_lback_body(c, head=head is None)
            if head is not None:
                with xf(c, m=mat(_inv(_LB[hk]))):
                    head(c)

    soft = _LSOFT.get(d, 0.0)
    if soft > 0.0:
        q = np.vstack([h_apply(mb, [(-20, 60), (520, 60), (520, 700), (-20, 700)]),
                       h_apply(ml, [(-20, 560), (520, 560), (520, 1240), (-20, 1240)])])
        bb = (max(-20.0, q[:, 0].min()), max(-20.0, q[:, 1].min()), min(1940.0, q[:, 0].max()), min(1100.0, q[:, 1].max()))
        with layer(c, blur=soft, bounds=bb):
            body()
    else:
        body()


# ---------------------------------------------------------------------------------------- Light
LT_A0, LT_A1 = (1070, 18), (1132, 330)          # anchors of the far figure: top of the hair, between the feet
# head top / feet of Light read on each drawing
_LT = {559: ((930, 12), (1046, 383)), 564: ((977, 12), (1078, 330)), 569: (LT_A0, LT_A1), 574: ((1150, 40), (1222, 320)), 579: ((1225, 60), (1300, 322))}
# the side figure (584 pixels): anchors near hand, front shoe;  the large legs (599 pixels): left hand, left shoe
TS_A0, TS_A1 = (1387, 178), (1420, 330)
TL_A0, TL_A1 = (1620, 90), (1710, 347)
TPL = {"far": {d: sim_from(LT_A0, LT_A1, q0, q1) for d, (q0, q1) in _LT.items()},
       "side": {584: np.eye(3), 589: sim_from(TS_A0, TS_A1, (1500, 128), (1568, 315))},
       "legs": {594: sim_from(TL_A0, TL_A1, (1555, 128), (1642, 327)), 599: np.eye(3)},
       "legs604": {604: sim_from((1710, 347), (1710, 90), (1790, 465), (1790, 118))}}
TSHOW = {d: "far" for d in _LT}
TSHOW.update({584: "side", 589: "side", 594: "legs", 599: "legs", 604: "legs604"})
TFN = {"far": draw_light_far, "side": draw_light_side, "legs": draw_light_legs,
       "legs604": lambda c: draw_light_legs(c, soft=3.0, legs="#2a1716", strip="#4c2c2a", dark="#190f0d", top=False)}


def _figure(c, show, places, fns, d0, u):
    name = show.get(d0) if u < 0.5 else show.get(d0 + 5, show.get(d0))
    if name is None:
        name = show.get(d0) or show.get(d0 + 5)
    if name is None:
        return
    pl = places[name]
    m0, m1 = pl.get(d0), pl.get(d0 + 5)
    if m0 is None and m1 is None:
        return
    M = m0 if m1 is None else m1 if m0 is None else sim_lerp(m0, m1, u)
    with xf(c, m=mat(M)):
        fns[name](c)


def draw(c, f, ctx):
    t = pose_time(f)
    d0, u = split(t)
    c.drawPaint(paint("#6b665c"))
    if draw_city(c, ctx, d0, u):
        _haze(c)
    order = ("b1", "b2") if d0 < 604 else ("b2", "b1")
    for name in order:
        if name == "b1":
            _b1_shaft(c, d0, u)
        draw_block(c, name, d0, u, _block_style)
    _figure(c, TSHOW, TPL, TFN, d0, u)
    _draw_l(c, d0, u)


def mblur(f):
    return None
