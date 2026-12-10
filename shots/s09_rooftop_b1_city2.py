"""Painter: s09_rooftop_citykit (typed towers with generated window rows, soft, hazed toward the sunset). Placement is unchanged: one typed key per drawing (s09_rooftop_b1_city.KEYS: for every wall the two roof corners in the pixels of that drawing, the point the verticals run to, the base line, the sky's gradient), walls with the same name travel on straight lines between two drawings (_between of that module). What changes is how a key is painted: every wall of the key becomes a tower of the kit (tone and floor pitch by its style name), with a shaded side wall where two walls meet at different heights; EXTRA[drawing] adds the towers the old keys leave out (roof corners read by draw_city2(c, ctx, d0, u)     the sky and the city of drawing d0, u of the way to the next drawing"""
import math

from dn import *
import numpy as np
import skia

from .s09_rooftop_citykit import Tw, poly_path, soft_group, sky_glow, skyline_glow
from . import s09_rooftop_citykit as _kit

__all__ = ["draw_city2", "EXTRA", "LOOK"]

LOOK = {
    "far": ("#8f8a82", 0.42, 42, 0), "shade": ("#3d3934", 0.30, 30, 3), "mid": ("#8a867f", 0.45, 30, 0),
    "olive": ("#6f6c62", 0.34, 26, 0), "lit": ("#98938b", 0.50, 28, 0), "litb": ("#8e8a82", 0.50, 28, 0),
    "lit2": ("#96928a", 0.50, 26, 0), "pale": ("#aaa49b", 0.32, 24, 2), "dark": ("#6b675e", 0.40, 28, 0),
    "side": ("#5f5b52", 0.30, 24, 3), "grey": ("#98948c", 0.45, 28, 0), "wall": ("#9a958d", 0.48, 50, 0),
    "x": ("#8f8b83", 0.45, 22, 0), "xp": ("#b3aba0", 0.28, 18, 0), "xd": ("#5d5950", 0.36, 24, 0),
    "xs": ("#3f3b35", 0.30, 24, 3),
}
# towers the old keys leave out: drawing -> [(name "style:tag", top-left, top-right[, options]), ...]; a name
# starting with "-" is painted BEHIND the key's own walls, the others in front of them
EXTRA = {
    559: [("-xp:c", (300, 335), (462, 322)), ("x:a", (455, 300), (602, 286)), ("x:b", (600, 112), (762, 96))],
}
SKY2 = {559: ((0, 0), (0, 170), ["#fdc895", "#fdc991", "#fdcf8a", "#fdd482", "#fdd67e"]),
        594: ((0, 20), (0, 250), ["#ffd49b", "#ffd09b", "#fdc993", "#fdc48d", "#feda7f"])}
TUNE = {559: (0.76, 0.75), 564: (0.82, 0.9), 594: (1.0, 1.35), 604: (1.0, 0.7), 609: (0.95, 0.6), 614: (0.92, 0.55),
        619: (0.92, 0.55), 624: (0.92, 0.55), 629: (0.92, 0.55)}
FALL = {559: 1.7, 564: 1.3}          # the fall-off toward the bottom, times this (559: 27 at the bottom right, 91 on top)
SOFT_B1 = 0.40          # share of the cache's resolution the towers are painted at (softness)
GLOW_B1 = ((110.0, 0.85), (45.0, 0.60))
GLARE_B1 = (60.0, 1.0)
BLUR_B1 = 3.0           # blur of the small tower picture before it is enlarged (px of the 1080p picture)


def _tower(name, tl, tr, vp, wak, opt=None):
    st = name.lstrip("-").split(":")[0]
    tone, wa, pitch, kind = LOOK.get(st, LOOK["x"])
    kw = dict(opt or {})
    return Tw(tl, tr, vp, kw.pop("tone", tone), wa=min(0.9, kw.pop("wa", wa) * wak), pitch=kw.pop("pitch", pitch),
              kind=kw.pop("kind", kind), name=name, **kw)


def _towers(key, extra):
    """(towers back to front, base polygon) of one key."""
    wak = min(1.0, 0.7 + 0.15 * key.atm[2])                   # the old keys' window contrast (1.0 .. 2.2), tamed
    key._hz = min(1.15, 0.25 + 1.5 * key.atm[1])              # the old keys' haze (1.3 on 559 .. 0.3 from 609)
    key._lv = 1.0
    back = [_tower(e[0], e[1], e[2], key.vp, wak, e[3] if len(e) > 3 else None) for e in extra if e[0].startswith("-")]
    front = [_tower(e[0], e[1], e[2], key.vp, wak, e[3] if len(e) > 3 else None) for e in extra if not e[0].startswith("-")]
    own = []
    ws = key.walls
    for i, (n, tl, tr) in enumerate(ws):
        opt = {}
        st = n.split(":")[0]
        if st not in ("shade", "side") and tl[1] > -40:
            # a shaded side wall on the side that looks away from the low sun (the sun stands at the left on
            # 559..599 and behind the towers later): a narrow dark wall to the right of the lit one
            w = math.hypot(tr[0] - tl[0], tr[1] - tl[1])
            opt["side"] = (tr[0] + 0.16 * w + 14.0, tr[1] + 6.0)
            opt["side_tone"] = "#45413a"
            opt["boxes"] = ((0.3, 0.62, 1.1),) if (i % 2 == 0 and w > 150) else ()
        own.append(_tower(n, tl, tr, key.vp, wak, opt))
    (x0, y0), (x1, y1) = key.base
    k = (y1 - y0) / float(x1 - x0)
    bp = poly_path([(-800, y0 + k * (-800 - x0)), (2800, y0 + k * (2800 - x0)), (2800, 1500), (-800, 1500)])
    return back + own + front, bp


def _sil(cv, towers, bp, p):
    cv.drawPath(bp, p)
    for t in towers:
        t.draw_sil(cv, p)


def _paint2(cv, key, extra, d=None):
    towers, bp = _towers(key, extra)
    if d in TUNE:
        key._lv, key._hz = TUNE[d]
    dim, haze, wak, lightl = key.atm[:4]
    (bx0, by0), (bx1, by1) = key.base

    def sky(c):
        if d in SKY2:
            c.drawPaint(paint(shader=lin(SKY2[d][0], SKY2[d][1], SKY2[d][2])))
        else:
            c.drawPaint(paint(shader=lin(key.sky[0], key.sky[1], key.cols, [0.0, 0.4, 0.62, 0.82, 1.0])))
        skyline_glow(c, lambda cc, p: _sil(cc, towers, bp, p), ((70.0, 0.7), (24.0, 0.3)), key.glow)

    def city(c):
        c.drawPath(bp, paint("#5f5b53"))
        c.save()
        c.clipPath(bp, skia.ClipOp.kIntersect, True)
        Tw((-800, min(by0, by1) - 260), (2800, min(by0, by1) - 260), key.vp, "#6a665d", wa=0.42, pitch=26, name="base").draw(c)
        c.restore()
        for t in towers:
            t.draw(c)
        # the light falls off toward the bottom of the frame (the caller lays its own screen haze on top)
        fk = FALL.get(d, 1.0)
        c.drawPaint(paint(shader=lin((0, 0), (0, 1080), [col("#14110e", 0.0), col("#14110e", min(1.0, 0.06 * fk)),
                                                         col("#14110e", min(1.0, 0.25 * fk)), col("#14110e", min(1.0, 0.345 * fk))],
                                     [0, 0.3, 0.62, 1.0]), blend="srcatop"))
        if dim < 1.0:
            c.drawPaint(paint(col("#1b1915", (1.0 - dim) * 0.6), blend="srcatop"))
        if key._lv < 1.0:
            c.drawPaint(paint(col("#1b1915", 1.0 - key._lv), blend="srcatop"))
        if lightl > 0.0:
            c.drawPaint(paint(shader=lin((0, 0), (1050, 0), [col("#d8cfb4", lightl * 0.6), col("#d8cfb4", 0.0)]), blend="srcatop"))
        sky_glow(c, lambda cc, p: _sil(cc, towers, bp, p), [(s, min(1.0, a * key._hz)) for s, a in GLOW_B1], "#c6ae84")
        _kit._SOFTEN["args"] = (lambda cc, p: _sil(cc, towers, bp, p), GLARE_B1[0], GLARE_B1[1])
        return "soften"

    soft_group(cv, sky, 0.5)
    soft_group(cv, city, SOFT_B1, blur=BLUR_B1)


_BETWEEN = {}


def draw_city2(c, ctx, d0, u, mod):
    """mod: the module s09_rooftop_b1_city (its KEYS and _between place the walls)."""
    k0, k1 = mod.KEYS.get(d0), mod.KEYS.get(d0 + 5)
    if k0 is None and k1 is None:
        return False
    if k0 is None:
        k0, k1, u, d0 = k1, None, 0.0, d0 + 5
    if u <= 0.0 or k1 is None:
        img, ppa = ctx.cache("s09b1_city2_k%d" % d0, 1920, 1080, lambda cv: _paint2(cv, k0, EXTRA.get(d0, ()), d0), res=0.5)
    else:
        kk = (d0, round(u, 3))
        if kk not in _BETWEEN:
            if len(_BETWEEN) > 40:
                _BETWEEN.clear()
            _BETWEEN[kk] = mod._between(k0, k1, u)
        # the extra towers of the nearer drawing ride along with the average travel of the walls both keys share
        pairs = [(k0.get(n), k1.get(n)) for n in k0.names if k1.get(n)]
        dx = sum((b[1][0] + b[2][0] - a[1][0] - a[2][0]) / 2.0 for a, b in pairs) / max(1, len(pairs))
        dy = sum((b[1][1] + b[2][1] - a[1][1] - a[2][1]) / 2.0 for a, b in pairs) / max(1, len(pairs))
        s = u if u < 0.5 else u - 1.0
        ex = [(e[0], (e[1][0] + dx * s, e[1][1] + dy * s), (e[2][0] + dx * s, e[2][1] + dy * s)) + tuple(e[3:])
              for e in EXTRA.get(d0 if u < 0.5 else d0 + 5, ())]
        dn_ = d0 if u < 0.5 else d0 + 5
        img, ppa = ctx.cache("s09b1_city2_b%d_%.3f" % kk, 1920, 1080, lambda cv: _paint2(cv, _BETWEEN[kk], ex, dn_), res=0.5)
    draw_image(c, img, 0, 0, 1920, 1080)
    return True
