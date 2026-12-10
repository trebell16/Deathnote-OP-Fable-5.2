"""s09_rooftop_b2_city.CITY2. Painter: s09_rooftop_citykit. Placement is unchanged: every tower stands in the pixel space of frame 634 ("master") with a depth w and is carried does it. named in each entry). towers()                       every tower (old + extra) as kit towers with .w, back to front draw_towers2(c, ctx, sims, near, mat_fn)   the towers of one frame + fall-off + sunset haze"""
import math

from dn import *
import numpy as np
import skia

from .s09_rooftop_citykit import Tw, poly_path, soft_render, soft_put, sky_glow
from . import s09_rooftop_citykit as _kit

__all__ = ["towers", "draw_towers2", "GROUPS", "EXTRA"]

PITCH = {"A": 26, "B": 34, "D": 34, "E": 28, "G": 36, "H": 34, "F": 34, "C": 28, "L1": 22, "T1": 22, "T2": 22,
         "LD": 22, "LE": 22}
WA = {"A": 0.26, "B": 0.42, "D": 0.46, "E": 0.44, "G": 0.46, "H": 0.44, "F": 0.36, "C": 0.46, "L1": 0.50, "T1": 0.40,
      "T2": 0.52, "LD": 0.36, "LE": 0.46}
TONE = {"G": "#8b8680", "H": "#8f8982", "F": "#76716a"}
# towers the old list leaves out: (name, frame read on, top-left, top-right, lean dx/dy, tone, windows, pitch, depth w)
EXTRA = []
SOFT_B2 = 0.34           # the frame's towers are composed at this share of the output resolution and enlarged
GLOW_B2 = ((110.0, 0.85), (45.0, 0.60))
GLARE_B2 = (60.0, 1.0)
_T = {}


def _pts(p):
    return [np.array([p.getPoint(i).x(), p.getPoint(i).y()]) for i in range(4)]


def towers():
    """Kit towers made once from the old module's towers (their master-space corners) and EXTRA."""
    if "all" in _T:
        return _T["all"]
    from . import s09_rooftop_b2_city as old
    from .s09_rooftop_b2_kit import BGM
    out = []
    for t in old.TOWERS:
        tl, tr, br, bl = _pts(t.front)
        pitch = PITCH.get(t.name, 20) / (BGM[654].s if t.name in ("L1", "T1", "T2", "LD", "LE") else 1.0)
        side = None
        if t.side is not None:
            sp = t.side.getPoint(1)
            side = (sp.x(), sp.y())
        tw = Tw(tl, tr, None, TONE.get(t.name, t.top), wa=WA.get(t.name, 0.45), pitch=pitch, side=side,
                side_tone=getattr(t, "side_col", None), kind=0, name="b2" + t.name, foot=(bl, br),
                bay=pitch * 1.3 if t.name in ("G", "H") else None)
        tw.boxes = [bp for bp, _ in t.boxes]
        tw.w = t.w
        out.append(tw)
    for name, key, tl, tr, lean, tone, wa, pitch, w in EXTRA:
        inv = BGM[key].inv()
        a, b = np.array(inv.apply(*tl)), np.array(inv.apply(*tr))
        f0 = np.array(inv.apply(tl[0] + lean * 800.0, tl[1] + 800.0))
        f1 = np.array(inv.apply(tr[0] + lean * 800.0, tr[1] + 800.0))
        tw = Tw(a, b, None, tone, wa=wa, pitch=pitch / BGM[key].s, name="b2x" + name, foot=(f0, f1))
        tw.w = w
        out.append(tw)
    _T["all"] = out
    return out


def _groups():
    g = {}
    for t in towers():
        g.setdefault(t.w, []).append(t)
    return g


def GROUPS():
    if "g" not in _T:
        _T["g"] = _groups()
    return _T["g"]


_BOX = (-1300.0, -620.0, 2700.0, 1900.0)            # the part of master space that can ever show
_LINS = skia.SamplingOptions(skia.FilterMode.kLinear)


def _group(ctx, w):
    """All towers of one depth as one image in master space: (image, px per master px, x0, y0)."""
    ts = GROUPS()[w]
    bb = None
    for t in ts:
        r = t.sil().getBounds()
        bb = skia.Rect.MakeLTRB(r.left(), r.top(), r.right(), r.bottom()) if bb is None else (bb.join(r) or bb)
    x0, y0 = max(_BOX[0], bb.left() - 12), max(_BOX[1], bb.top() - 12)
    x1, y1 = min(_BOX[2], bb.right() + 12), min(_BOX[3], bb.bottom() + 12)

    def fn(cv):
        cv.translate(-x0, -y0)
        with layer(cv, blur=2.2):                 # the city is out of focus
            for t in ts:
                t.draw(cv)

    img, ppa = ctx.cache(("s09b2_towers2", w), x1 - x0, y1 - y0, fn, res=0.5)
    return img, ppa, x0, y0


_KEEP = {}


def draw_towers2(c, ctx, sims, near, mat_fn):
    """sims: depth -> placement of this frame; mat_fn(sim, w, near): the old module's matrix (with the near shear).
    The composed picture of a placement is kept (a drawing is held for three frames, and the mixture frames ask for
    two held pictures), so a held frame only costs laying it down."""
    gs = GROUPS()
    m = c.getTotalMatrix()
    key = (round(m.getScaleX(), 5),
           tuple(sorted((w, round(s.a.real, 6), round(s.a.imag, 6), round(s.b.real, 3), round(s.b.imag, 3)) for w, s in sims.items())),
           None if near is None else (round(near[0], 7), round(near[1], 3)))
    if key in _KEEP:
        soft_put(c, _KEEP[key])
        return

    def sil(cv, p):
        for t in towers():
            cv.save()
            cv.concat(mat_fn(sims[t.w], t.w, near))
            t.draw_sil(cv, p)
            cv.restore()

    def city(cv):
        for w in sorted(gs):
            img, ppa, x0, y0 = _group(ctx, w)
            cv.save()
            cv.concat(mat_fn(sims[w], w, near))
            cv.drawImageRect(img, skia.Rect.MakeXYWH(x0, y0, img.width() / ppa, img.height() / ppa), _LINS, skia.Paint())
            cv.restore()
        # the light falls off toward the bottom of the frame (fixed to the screen)
        cv.drawPaint(paint(shader=lin((0, 0), (0, 1080), ["#14110e00", "#14110e14", "#14110e58", "#14110e98"],
                                      [0, 0.35, 0.7, 1.0]), blend="srcatop"))
        sky_glow(cv, sil, GLOW_B2, "#c6ae84")
        _kit._SOFTEN["args"] = (sil, GLARE_B2[0], GLARE_B2[1])
        return "soften"

    img = soft_render(c, city, SOFT_B2, blur=2.6)
    if len(_KEEP) > 3:
        _KEEP.clear()
    _KEEP[key] = img
    soft_put(c, img)
