"""The city is one flat drawing: every wall ("Face") is a window pattern pinned to four corner points that were draw_sky(c, H)          the sky, with the yellow glow that hugs the skyline draw_city(c, H)         all towers, back to front draw_haze(c)            the screen-space light fall-off over the towers (bright top, dark bottom) H is the 3x3 numpy transform "master space (frame 499) -> screen" from s09_rooftop_cam.city_h(t)."""
import math

from dn import *
import numpy as np
import skia

from .s09_rooftop_cam import MASTER, VP, KEY_H, h_apply, pin4

__all__ = ["Face", "FACES", "ROOFS", "draw_sky", "draw_city", "draw_haze", "to_master", "mat"]

CITY2 = True
_C2 = {}


def _city2():
    from . import s09_rooftop_city2
    return s09_rooftop_city2


def mat(H):
    return skia.Matrix.MakeAll(*[float(v) for v in np.asarray(H, float).ravel()])


def to_master(key, P):
    return h_apply(np.linalg.inv(KEY_H[key]), P)


def _poly_path(P):
    p = skia.Path()
    p.moveTo(float(P[0][0]), float(P[0][1]))
    for q in P[1:]:
        p.lineTo(float(q[0]), float(q[1]))
    p.close()
    return p


class Face:

    def __init__(self, name, key, tl, tr, pitch, cols, rows, lit, dark, seed=1, p=0.6, thick=0.46, strips=(),
                 run=0.6, specks=10, top=0.0, fade=1.0):
        self.name, self.key = name, key
        self.lit, self.dark, self.fade = lit, dark, fade
        tl, tr = np.asarray(tl, float), np.asarray(tr, float)
        vp = h_apply(KEY_H[key], [VP])[0]
        n0 = math.hypot(*(vp - tl)) / float(pitch)
        lam = rows / (rows + n0)
        lam0 = top / (top + n0) if top else 0.0           # the wall may start above its read corners (top < 0)
        quad = [tl + (vp - tl) * lam0, tr + (vp - tr) * lam0, tr + (vp - tr) * lam, tl + (vp - tl) * lam]
        M = pin4([(0, top), (cols, top), (cols, rows), (0, rows)], quad)            # pattern space -> key frame
        self.M = np.linalg.inv(KEY_H[key]) @ M                                       # pattern space -> master
        self.cols, self.rows, self.top = cols, rows, top
        rg = rng_for("s09face", name, seed)
        self.base = skia.Path()
        self.base.addRect(skia.Rect.MakeLTRB(0, top, cols, rows))
        wins = [skia.Path(), skia.Path()]            # two depths of dark
        spk = skia.Path()
        r0 = int(math.floor(top))
        for r in range(r0, rows):
            y0 = r + 0.5 - thick / 2 + rg.uniform(-0.03, 0.03)
            b = 0
            while b < cols:
                if rg.rand() < p:
                    n = 1
                    while b + n < cols and rg.rand() < run:
                        n += 1
                    x0, x1 = b + rg.uniform(0.06, 0.2), b + n - rg.uniform(0.06, 0.2)
                    wins[0 if rg.rand() < 0.7 else 1].addRect(skia.Rect.MakeLTRB(x0, y0, x1, y0 + thick))
                    b += n
                else:
                    b += 1
        for _ in range(specks):
            x, y = rg.uniform(0, cols - 0.4), rg.uniform(top, rows * 0.6)
            spk.addRect(skia.Rect.MakeLTRB(x, y, x + rg.uniform(0.15, 0.4), y + rg.uniform(0.2, 0.45)))
        self.wins, self.spk = wins, spk
        self.strips = skia.Path()
        for s in strips:
            self.strips.addRect(skia.Rect.MakeLTRB(s - 0.07, top, s + 0.07, rows))

    def outline(self, H):
        """The wall's four corners on screen for the transform H (master -> screen)."""
        if CITY2:
            return np.array([(-9000.0, -9000.0)] * 4)
        c, r, t = self.cols, self.rows, self.top
        return h_apply(H @ self.M, [(0, t), (c, t), (c, r), (0, r)])

    def draw(self, c, H):
        if CITY2:
            _C2["H"] = H
            return
        c.save()
        c.concat(mat(H @ self.M))
        c.drawPath(self.base, paint(self.lit))
        if self.fade < 1.0:       # walls that sink into shadow lower down
            c.drawPath(self.base, paint(shader=lin((0, self.top), (0, self.rows * 0.5), ["#00000000", col("#1a1815", 1.0 - self.fade)])))
        c.drawPath(self.strips, paint(mix(self.lit, "#d8d2c4", 0.35)))
        c.drawPath(self.wins[0], paint(self.dark))
        c.drawPath(self.wins[1], paint(mix(self.dark, self.lit, 0.45)))
        c.drawPath(self.spk, paint(mix(self.lit, "#f4efe4", 0.6)))
        c.restore()


# ---------------------------------------------------------------------------------------------------
# The towers (back to front).  Corner points and floor pitch read on the frame named in each entry.
# ---------------------------------------------------------------------------------------------------
LIT, LIT2, WIN = "#989387", "#8c877b", "#4f4a43"
FACES = [
    Face("T6C", 499, (1500, 150), (2000, 3), 57, 5, 60, LIT2, "#403b34", seed=7, p=0.85, run=0.55, thick=0.52, strips=(1, 2, 3, 4), specks=8),
    Face("T5A", 499, (1229, 187), (1358, 137), 22, 6, 110, "#7b766b", "#443f38", seed=3, p=0.85, run=0.8, thick=0.55, specks=4),
    Face("T5B", 499, (1358, 137), (1500, 128), 20, 9, 120, LIT, WIN, seed=4, p=0.7, run=0.5, thick=0.5, specks=40),
    Face("T4F", 499, (1033, 410), (1250, 392), 23, 11, 90, LIT2, WIN, seed=2, p=0.8, run=0.7, thick=0.52, strips=(4, 8)),
    Face("T4S", 499, (983, 415), (1033, 410), 23, 2, 90, "#4a453e", "#2e2a26", seed=5, p=0.5, run=0.9, specks=0),
    Face("T2F", 499, (800, 46), (952, 38), 18, 8, 110, LIT, WIN, seed=1, p=0.75, run=0.6, thick=0.5),
    Face("T2S", 499, (767, 95), (800, 46), 18, 2, 110, "#a19c92", "#75706a", seed=6, p=0.4, run=0.5, specks=0),
]
# roof boxes and other plain shapes: (frame read on, points, colour)
ROOFS = [
    (499, [(900, 35), (900, 22), (934, 21), (934, 36)], "#8f8a80"),                      # cap of the tall tower
    (499, [(1040, 408), (1040, 387), (1102, 385), (1102, 406)], "#57524a"),              # slab: small roof box
    (499, [(1126, 398), (1126, 372), (1245, 350), (1247, 392)], "#57524a"),              # slab: long roof box
    (499, [(1427, 124), (1427, 105), (1462, 104), (1462, 124)], "#7a756b"),              # box on face B
    (499, [(1637, 110), (1637, 75), (1703, 57), (1705, 95)], "#6a655c"),                 # big boxes on face C
    (499, [(1718, 85), (1718, 45), (1790, 25), (1792, 62)], "#6a655c"),
    (499, [(1777, 55), (1920, 47), (1990, 44), (1990, 240), (1920, 250), (1800, 275)], "#4a4238"),   # dark box, far right
]
_ROOF_PATHS = [(_poly_path(to_master(k, P)), colr) for k, P, colr in ROOFS]

SKY_STOPS = [(40, "#ffe1bf"), (300, "#fee0c1"), (470, "#ffd8a7"), (530, "#ffde92")]


def draw_sky(c, H, glow=True):
    """Sky in master space (so that it rolls with the camera) plus the yellow glow along the skyline."""
    if CITY2:
        _C2["H"], _C2["a"] = H, True
        _city2().draw_sky_a(c, H)
        return
    c.save()
    c.concat(mat(H))
    y0, y1 = SKY_STOPS[0][0], SKY_STOPS[-1][0]
    sh = lin((0, y0), (0, y1), [s[1] for s in SKY_STOPS], [(s[0] - y0) / float(y1 - y0) for s in SKY_STOPS])
    c.drawPaint(paint(shader=sh))
    c.restore()
    if glow:
        with layer(c, a=0.85, blur=26.0):
            for fc in FACES:
                c.drawPath(_poly_path(fc.outline(H)), paint("#fff0a2"))
            c.save()
            c.concat(mat(H))
            for p, _ in _ROOF_PATHS:
                c.drawPath(p, paint("#fff0a2"))
            c.restore()


def draw_city(c, H):
    if CITY2:
        return
    for fc in FACES:
        fc.draw(c, H)
    c.save()
    c.concat(mat(H))
    for p, colr in _ROOF_PATHS:
        c.drawPath(p, paint(colr))
    c.restore()


def draw_haze(c):
    if CITY2:
        c.clear(0)                               # draw_far's ground rectangles and bands leave the layer
        H, view1 = _C2.pop("H", None), _C2.pop("a", False)
        if H is not None:
            if view1:
                _city2().draw_towers_a(c, H)
            else:
                _city2().draw_view_b(c, H)
        return
    c.drawPaint(paint(shader=lin((0, 0), (0, 1080), ["#14110e00", "#14110e26", "#14110e5c", "#14110e8c", "#14110eb0"],
                                 [0, 0.3, 0.55, 0.8, 1.0]), blend="srcatop"))
