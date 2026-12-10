"""Shot 9, frames 632..697: the dusk sky and the far city round L's block (soft grey high-rises that lean toward a point far below the frame, rows of dark windows, a yellow glow along the skyline). Every tower is typed as the two top corners of its lit face, its lean and its tones, read on the frame named in its entry (634 for the right two thirds, 654 for the towers that only show later at the left), in the pixel space of frame 634 ("master"). draw_city(c, simL, simR)      sky + towers; simL / simR = placement of far / near towers on this frame"""
import math

from dn import *
import numpy as np
import skia

from .s09_rooftop_b2_kit import Sim, BGM, poly_path

__all__ = ["draw_city", "near_fix", "TOWERS"]

CITY2 = True


class Tower:
    """key: frame the points were read on.  tl, tr: top corners of the lit face.  lean: dx/dy of its verticals.
    h: how far down it is painted.  top, bot: face colour at the roof and `fall` px below it.  side: a third roof
    corner = the top of a narrow second wall (colour side_col).  pitch: floor height; cols: window bays;
    p: share of dark bays; run: how often neighbouring dark bays join into one band."""

    def __init__(self, name, key, tl, tr, lean, top, bot, fall=500, h=1700, side=None, side_col="#3a352d", win="#4d473d",
                 pitch=14.0, cols=10, p=0.55, run=0.55, thick=0.45, wa=0.75, seed=1, boxes=(), specks=6, lean2=None, w=0.0):
        self.name, self.w = name, w
        self._sil = None
        inv = BGM[key].inv()
        tl, tr = np.asarray(tl, float), np.asarray(tr, float)
        dn_ = np.array([lean, 1.0])
        dn2 = np.array([lean if lean2 is None else lean2, 1.0])
        M = inv.matrix()
        quad = [tl, tr, tr + dn2 * h, tl + dn_ * h]
        self.front = poly_path(quad)
        self.front.transform(M)
        self.g0 = inv.apply(*(tl + tr) / 2.0)
        self.g1 = inv.apply(*((tl + tr) / 2.0 + dn_ * fall))
        self.top, self.bot, self.win, self.wa = top, bot, win, wa
        self.side = None
        if side is not None:
            sd = np.asarray(side, float)
            self.side = poly_path([tr, sd, sd + dn2 * h, tr + dn2 * h])
            self.side.transform(M)
            self.side_col = side_col
        rg = rng_for("s09b2tower", name, seed)
        wins, spk = skia.Path(), skia.Path()
        nrows = int(h / pitch)

        def at(u, v):
            a = tl + (tr - tl) * u
            b = (tl + dn_ * h) + ((tr + dn2 * h) - (tl + dn_ * h)) * u
            return a + (b - a) * (v / float(h))

        for r in range(nrows):
            v0 = (r + 0.55 - thick / 2.0) * pitch + rg.uniform(-0.04, 0.04) * pitch
            v1 = v0 + thick * pitch
            b = 0
            while b < cols:
                if rg.rand() < p:
                    n = 1
                    while b + n < cols and rg.rand() < run:
                        n += 1
                    u0 = (b + rg.uniform(0.08, 0.22)) / cols
                    u1 = (b + n - rg.uniform(0.08, 0.22)) / cols
                    q = [at(u0, v0), at(u1, v0), at(u1, v1), at(u0, v1)]
                    wins.addPoly([skia.Point(float(x), float(y)) for x, y in q], True)
                    b += n
                else:
                    b += 1
        for _ in range(specks):
            u, v = rg.uniform(0.02, 0.95), rg.uniform(0.0, min(h, 700.0))
            du, dv = rg.uniform(0.2, 0.5) / cols, rg.uniform(0.3, 0.6) * pitch
            q = [at(u, v), at(u + du, v), at(u + du, v + dv), at(u, v + dv)]
            spk.addPoly([skia.Point(float(x), float(y)) for x, y in q], True)
        wins.transform(M)
        spk.transform(M)
        self.wins, self.spk = wins, spk
        self.boxes = []
        for pts_, colr in boxes:
            bp = poly_path(pts_)
            bp.transform(M)
            self.boxes.append((bp, colr))

    def sil(self):
        if self._sil is None:
            p = skia.Path(self.front)
            if self.side is not None:
                p.addPath(self.side)
            for bp, _ in self.boxes:
                p.addPath(bp)
            self._sil = p
        return self._sil

    def draw(self, c):
        for bp, colr in self.boxes:
            fill(c, bp, colr)
        if self.side is not None:
            fill(c, self.side, self.side_col)
        fill(c, self.front, "#000", shader=lin(self.g0, self.g1, [self.top, self.bot]))
        with clip(c, self.front):
            fill(c, self.wins, self.win, a=self.wa)
            fill(c, self.spk, mix(self.top, "#f1ebde", 0.55), a=0.7)


TOWERS = [
    # pale far tower left of L on 634 (the narrow pale one right of centre on 654)
    Tower("A", 634, (157, 178), (288, 167), 0.25, "#c2b4a4", "#a3978a", fall=380, pitch=13, cols=7, p=0.35, wa=0.28, win="#8d8274", seed=2),
    # the big tower behind L on 634
    Tower("B", 634, (379, 54), (593, 31), 0.262, "#a59f94", "#7b7569", fall=520, pitch=17, cols=11, p=0.55, wa=0.55, win="#5d574c", seed=3,
          side=(352, 66), side_col="#b1a99b", lean2=0.25),
    Tower("D", 634, (750, 93), (907, 69), 0.20, "#7d7562", "#625c4f", fall=420, pitch=17, cols=8, p=0.6, wa=0.6, win="#48423a", seed=4,
          boxes=((((857, 80), (857, 57), (914, 50), (914, 70)), "#6b6455"),), side=(930, 80), side_col="#4b453b", w=0.3),
    Tower("E", 634, (914, 243), (1150, 207), 0.17, "#938f83", "#77736a", fall=300, pitch=12, cols=14, p=0.5, wa=0.55, win="#5a554b", seed=5, w=0.5),
    Tower("G", 634, (1243, -260), (1657, -300), 0.085, "#6d675e", "#625d59", fall=900, pitch=36, cols=11, p=0.62, wa=0.72, win="#3b362f", seed=6, thick=0.5,
          lean2=0.06, h=2000, w=1.0),
    Tower("H", 634, (1657, 100), (2140, -5), 0.06, "#766d65", "#67615a", fall=600, pitch=30, cols=12, p=0.6, wa=0.6, win="#48423b", seed=7, thick=0.5,
          boxes=((((1700, 92), (1700, 60), (1790, 40), (1790, 72)), "#5c564d"),), w=1.0),
    Tower("F", 634, (1071, -260), (1150, -265), 0.163, "#5a5346", "#4b453b", fall=700, pitch=36, cols=3, p=0.5, wa=0.5, win="#332e27", seed=8,
          side=(1250, -262), side_col="#38332c", lean2=0.14, h=2000, w=1.0),
    # low block left of L on 634 (the one that meets L's arm on 654)
    Tower("C", 634, (293, 321), (471, 316), 0.21, "#a39a8e", "#6d675c", fall=520, pitch=13, cols=10, p=0.55, wa=0.6, win="#4f493f", seed=9),
    # ---- read on 654: the towers left of the 634 view
    Tower("L1", 654, (555, 600), (752, 572), 0.185, "#847d72", "#4b4740", fall=420, pitch=21, cols=9, p=0.6, wa=0.7, win="#3a352e", seed=10,
          boxes=((((618, 592), (618, 570), (660, 566), (660, 588)), "#4d473d"), (((690, 580), (690, 548), (746, 542), (746, 572)), "#3f3a32"))),
    Tower("T1", 654, (105, 255), (247, 236), 0.215, "#c0b6aa", "#5d564b", fall=420, pitch=22, cols=7, p=0.55, wa=0.5, win="#4a443a", seed=11,
          side=(290, 252), side_col="#3b352b", lean2=0.24),
    Tower("T2", 654, (322, 432), (502, 412), 0.20, "#8c8676", "#4a4640", fall=420, pitch=21, cols=9, p=0.65, wa=0.8, win="#35302a", seed=12,
          side=(524, 426), side_col="#2b2621", lean2=0.178),
    Tower("LD", 654, (-260, 590), (165, 562), 0.22, "#3d3b33", "#2a251f", fall=400, pitch=22, cols=16, p=0.4, wa=0.5, win="#23201b", seed=13,
          boxes=((((66, 566), (66, 546), (150, 541), (150, 562)), "#4a463c"),)),
    Tower("LE", 654, (-700, 380), (-240, 350), 0.24, "#8f877a", "#3d3932", fall=500, pitch=22, cols=16, p=0.5, wa=0.6, win="#3a352e", seed=14),
]

SKY = [(0, "#fee3c6"), (0.25, "#fee0c0"), (0.45, "#fddbb2"), (0.62, "#fcd6a4"), (1.0, "#f9d198")]


_GROUPS = {}
for _t in TOWERS:
    _GROUPS.setdefault(_t.w, []).append(_t)
_BOX = (-1300.0, -620.0, 2700.0, 1900.0)            # the part of master space that can ever show


def _group(ctx, w):
    """All towers of one depth as one soft image in master space: (image, px per master px, x0, y0)."""
    ts = _GROUPS[w]
    bb = None
    for t in ts:
        r = t.sil().getBounds()
        bb = skia.Rect.MakeLTRB(r.left(), r.top(), r.right(), r.bottom()) if bb is None else (bb.join(r) or bb)
    x0, y0 = max(_BOX[0], bb.left() - 12), max(_BOX[1], bb.top() - 12)
    x1, y1 = min(_BOX[2], bb.right() + 12), min(_BOX[3], bb.bottom() + 12)

    def fn(cv):
        cv.translate(-x0, -y0)
        with layer(cv, blur=3.0):                 # the city is a little out of focus
            for t in ts:
                t.draw(cv)

    img, ppa = ctx.cache(("s09b2_towers", w), x1 - x0, y1 - y0, fn, res=0.8)
    return img, ppa, x0, y0


def _screen(ctx, key, fn):
    """A full-frame picture that never changes, kept at output size and laid down pixel for pixel."""
    img, _ = ctx.cache(key, 1920, 1080, fn, res=1.0)
    return img


def _sky(cv):
    cv.drawPaint(paint(shader=lin((0, -60), (0, 1080), [s_[1] for s_ in SKY], [s_[0] for s_ in SKY])))


def _haze(cv):
    # light falls off toward the bottom of the frame (fixed to the screen)
    cv.drawPaint(paint(shader=lin((0, 0), (0, 1080), ["#14110e00", "#14110e00", "#14110e2c", "#14110e70"], [0, 0.52, 0.76, 1.0])))


_NEAR = skia.SamplingOptions(skia.FilterMode.kNearest)
_LIN = skia.SamplingOptions(skia.FilterMode.kLinear)
_FULL = skia.Rect.MakeWH(1920, 1080)
_SRC = skia.Paint()
_SRC.setBlendMode(skia.BlendMode.kSrc)


NEAR_EDGE_A, NEAR_EDGE_B = (1071.0, -260.0), (1071.0 + 0.163 * 1700.0, 1440.0)     # the left edge of the near towers (tower F)


def near_fix(simR, x100, x1000):
    (xa, ya), (xb, yb) = simR.apply(*NEAR_EDGE_A), simR.apply(*NEAR_EDGE_B)
    cur = lambda y: xa + (xb - xa) * (y - ya) / (yb - ya)
    dx = x100 - cur(100.0)
    return ((x1000 - cur(1000.0)) - dx) / 900.0, dx


def _mat(sim, w, near):
    m = sim.matrix()
    if near is not None and w >= 1.0:
        k, dx = near
        sh = skia.Matrix()
        sh.setAll(1.0, k, dx - k * 100.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0)
        m = skia.Matrix.Concat(sh, m)
    return m


def draw_city(c, ctx, simL, simR, near=None):
    """near = (k, dx): shear of the near (w = 1) towers on this frame, see near_fix."""
    c.drawImageRect(_screen(ctx, "s09b2_sky", _sky), _FULL, _NEAR, _SRC)
    if CITY2:
        from . import s09_rooftop_b2_city2 as _c2
        towers, groups = _c2.towers(), _c2.GROUPS()
    else:
        towers, groups = TOWERS, _GROUPS
    sims = {w: (simL if w <= 0.0 else (simR if w >= 1.0 else simL.mix(simR, w))) for w in groups}
    # the low sun behind the skyline: a yellow glow that hugs the towers (painted small, then enlarged: it is soft)
    k = 8.0
    surf = new_surface(int(1920 / k), int(1080 / k))
    cv = surf.getCanvas()
    cv.clear(0)
    cv.scale(1.0 / k, 1.0 / k)
    # the sun stands behind the big towers at the right of the 634 view: the sky is golden round them
    gx, gy = simL.mix(simR, 0.5).apply(1480.0, 260.0)
    cv.drawPaint(paint(shader=rad((gx, gy), 1150.0 * simR.s, ["#ffd07ee0", "#ffd384a0", "#fed89650", "#fedca200"], [0, 0.35, 0.7, 1.0])))
    for a_, bl, colr in ((0.85, 90.0, "#fdd684"), (0.6, 22.0, "#fce09a")):
        with layer(cv, a=a_, blur=bl):
            for t in towers:
                with xf(cv, m=_mat(sims[t.w], t.w, near)):
                    cv.drawPath(t.sil(), paint(colr))
    c.drawImageRect(surf.makeImageSnapshot(), _FULL, _LIN, skia.Paint())
    if CITY2:
        _c2.draw_towers2(c, ctx, sims, near, _mat)
        return
    for w in sorted(_GROUPS):
        img, ppa, x0, y0 = _group(ctx, w)
        with xf(c, m=_mat(sims[w], w, near)):
            c.drawImageRect(img, skia.Rect.MakeXYWH(x0, y0, img.width() / ppa, img.height() / ppa), _LIN, skia.Paint())
    c.drawImageRect(_screen(ctx, "s09b2_haze", _haze), _FULL, _NEAR, skia.Paint())
