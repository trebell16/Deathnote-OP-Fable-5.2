import cmath
import math

from dn import *
import numpy as np
import skia

__all__ = ["Sim", "pt", "phase", "steps", "U_OF", "BGM", "BGR", "bg_sim", "poly_path", "draw_block", "BLOCKS", "FEET", "S", "tw"]


class Sim:
    """z -> a*z + b on the complex plane (z = x + iy): scale, turn and shift of a flat picture."""

    def __init__(self, a=1 + 0j, b=0j):
        self.a, self.b = complex(a), complex(b)

    @staticmethod
    def of(s=1.0, rot=0.0, tx=0.0, ty=0.0):
        return Sim(cmath.rect(s, math.radians(rot)), complex(tx, ty))

    @staticmethod
    def seg(p0, p1, q0, q1):
        """The similarity that carries segment p0-p1 onto q0-q1."""
        a = (complex(*q1) - complex(*q0)) / (complex(*p1) - complex(*p0))
        return Sim(a, complex(*q0) - a * complex(*p0))

    def inv(self):
        return Sim(1.0 / self.a, -self.b / self.a)

    def __mul__(self, o):               # self after o
        return Sim(self.a * o.a, self.a * o.b + self.b)

    def part(self, u):
        """The fraction u of this move: a zoom / turn about its own fixed point (part(u1) * part(u2) =
        part(u1 + u2)); a pure shift is taken linearly."""
        if abs(1.0 - self.a) < 1e-7:
            return Sim(1.0, self.b * u)
        cpt = self.b / (1.0 - self.a)
        au = cmath.exp(u * cmath.log(self.a))
        return Sim(au, cpt * (1.0 - au))

    def mix(self, o, u):
        """From this placement toward placement o (u = 0..1), along the zoom that joins them."""
        return (o * self.inv()).part(u) * self

    def apply(self, x, y):
        z = self.a * complex(x, y) + self.b
        return z.real, z.imag

    def pts(self, P):
        return [self.apply(x, y) for x, y in P]

    @property
    def s(self):
        return abs(self.a)

    def matrix(self):
        return skia.Matrix.MakeAll(self.a.real, -self.a.imag, self.b.real, self.a.imag, self.a.real, self.b.imag, 0, 0, 1)


def pt(f):
    f = float(f)
    k = math.floor((f - 482.5) / 5.0)
    ph = f - (482.5 + 5.0 * k)
    if ph <= 3.0:
        u = 0.0
    else:
        u1, u2 = steps(484 + 5 * int(k))
        u = min(max(u1 + (ph - 3.5) * (u2 - u1), 0.0), 0.98)
    return 484.0 + 5.0 * (k + u)


U_IN1, U_IN2 = 0.28, 0.51          # how far along the two in-between frames stand
U_OF = {}                          # drawing -> (u1, u2) where a cycle differs (set in s09_rooftop_b2.py)


def steps(d):
    """Progress of the two in-between frames that follow drawing d."""
    return U_OF.get(d, (U_IN1, U_IN2))


def phase(f):
    """Place of frame f in its five-frame cycle: 0.5, 1.5, 2.5 = the held drawing, 3.5 and 4.5 = the in-betweens."""
    return (float(f) - 482.5) % 5.0


def poly_path(P, closed=True):
    p = skia.Path()
    p.moveTo(float(P[0][0]), float(P[0][1]))
    for q in P[1:]:
        p.lineTo(float(q[0]), float(q[1]))
    if closed:
        p.close()
    return p


def S(spec, sim):
    """A point string carried through a similarity (keeps corners and widths)."""
    P, C, E = pts(spec)
    Q = np.array([sim.apply(x, y) for x, y in P])
    return Q, C, (None if E is None else E * sim.s)


def tw(A, B, u):
    """tween that also takes already-parsed (P, C, E) triples."""
    Pa, Ca, Ea = A if isinstance(A, tuple) else pts(A)
    Pb, Cb, Eb = B if isinstance(B, tuple) else pts(B)
    E = None
    if Ea is not None and Eb is not None:
        E = Ea + (Eb - Ea) * u
    elif Ea is not None:
        E = Ea
    return Pa + (Pb - Pa) * u, Ca, E


_T634 = {639: Sim.of(0.9150, 1.253, 172.9, 57.8), 644: Sim.of(0.8668, 0.790, 312.5, 124.4)}
_T654 = {644: Sim.of(1.0862, -1.698, -265.7, -38.6), 649: Sim.of(1.0604, 0.016, -122.3, -15.3),
         659: Sim.of(0.9697, -0.207, 65.1, -4.2), 664: Sim.of(0.9674, -0.366, 68.9, -8.3)}
BGM = {634: Sim(), 639: _T634[639], 644: _T634[644]}
BGM[654] = _T654[644].inv() * BGM[644]
for _k in (649, 659, 664):
    BGM[_k] = _T654[_k] * BGM[654]
BGM[669] = Sim.of(1.02, -0.3, 0.0, -6.0) * BGM[664]
BGM[674] = Sim.of(1.25, 0.0, -400.0, -90.0) * BGM[669]             # only a corner of it remains
BGM[679] = Sim.of(2.0, 0.0, -1600.0, -280.0) * BGM[674]

BGR = {634: Sim(), 639: Sim.of(1.0815, 0.230, 26.7, 18.9), 644: Sim.of(1.1840, -4.306, 27.8, 185.0)}
BGR[654] = Sim.of(0.9008, 2.386, -59.2, -29.0).inv() * BGR[644]
BGR[649] = Sim.of(0.9311, -0.339, -4.1, 56.0) * BGR[654]
BGR[629] = Sim.of(0.9435, -0.358, -35.4, -1.4)
BGM[629] = Sim.of(1.09, -1.2, -150.0, -50.0)
for _k in (659, 664):
    BGR[_k] = _T654[_k] * BGR[654]
for _k in (669, 674, 679):
    BGR[_k] = BGM[_k] * BGM[_k - 5].inv() * BGR[_k - 5]


def bg_sim(d, w=0.0):
    """Placement of a tower of depth w on drawing d."""
    return BGM[d] if w <= 0.0 else (BGR[d] if w >= 1.0 else BGM[d].mix(BGR[d], w))


BLOCKS = {
    629: {"top": (((284, 513), (755, 411), (1387, 424), (1387, 424), (302, 729)), (500, 700, 700, 420, (140, 139, 144), (162, 159, 161))),
          "g1": (((302, 729), (1387, 424), (1400, 1100), (378, 1100)), (800, 1050, 800, 560, (29, 29, 28), (38, 38, 38)))},
    634: {"top": (((284, 600), (940, 439), (2124, 493), (2124, 493), (285, 955)), (1000, 900, 1000, 450, (108, 107, 112), (150, 149, 152))),
          "g1": (((285, 955), (2124, 493), (2140, 1100), (300, 1100)), (1200, 1080, 1200, 640, (25, 25, 25), (31, 31, 31)))},
    # from 639 on the view looks down on the top: its near edge has left the picture
    639: {"top": (((282, 694), (1226, 473), (2700, 564), (2700, 1500), (177, 1323)), (1250, 1000, 1250, 480, (75, 74, 77), (158, 155, 161))),
          "g1": (((177, 1323), (2700, 1500), (2700, 1700), (177, 1700)), (1200, 1700, 1200, 1330, (25, 25, 25), (31, 31, 31)))},
    644: {"top": (((271, 871), (1632, 532), (2900, 745), (2900, 1600), (5, 1300)), (1700, 1080, 1300, 700, (68, 67, 70), (93, 92, 95)))},
    649: {"top": (((240, 1300), (2000, 1120), (2900, 1250), (2900, 1900), (-100, 1700)), (1700, 1500, 1300, 1150, (68, 67, 70), (93, 92, 95)))},
}
# where the feet meet the block (x, y, size): the glossy top shows a dark smear under each foot
FEET = {629: ((544, 580, 0.75), (690, 516, 0.75)), 634: ((636, 712, 1.0), (806, 590, 1.0)),
        639: ((780, 915, 1.4), (1010, 748, 1.4)), 644: ((1085, 1130, 2.0), (1410, 975, 2.0)),
        649: ((1100, 1800, 3.2), (1750, 1500, 3.2))}
# faint vertical sheen bands of the top: (place along the near edge 0..1, width, strength)
SHEEN = ((0.05, 70, 0.07), (0.14, 120, 0.05), (0.23, 50, 0.08), (0.33, 100, 0.05), (0.42, 60, 0.07), (0.55, 130, 0.05),
         (0.7, 80, 0.06))


def _face(c, f0, f1, u):
    if f0 is None and f1 is None:
        return None
    if f0 is not None and f1 is not None:
        P = np.asarray(f0[0], float) * (1.0 - u) + np.asarray(f1[0], float) * u
        g0, g1 = f0[1], f1[1]
        g = [g0[i] * (1.0 - u) + g1[i] * u for i in range(4)] + [mix(g0[4], g1[4], u), mix(g0[5], g1[5], u)]
    else:
        ff = f0 if f0 is not None else f1
        P, g = np.asarray(ff[0], float), list(ff[1])
    p = poly_path(P)
    fill(c, p, "#000", shader=lin((g[0], g[1]), (g[2], g[3]), [g[4], g[5]]))
    return P, p


def draw_block(c, d, u):
    b0, b1 = BLOCKS.get(d, {}), BLOCKS.get(d + 5, {})
    if u <= 1e-6:
        b1 = b0
    if u >= 1.0 - 1e-6:
        b0 = b1
    if not b0 and not b1:
        return
    _face(c, b0.get("g1"), b1.get("g1"), u)
    r = _face(c, b0.get("top"), b1.get("top"), u)
    if r is None:
        return
    P, p = r
    near0, near1 = P[-1], P[2]
    k = (near1[0] - near0[0]) / 1900.0
    with clip(c, p):
        # the far edge of the top catches the sky: a thin light rim, then the sheen bands
        fill(c, poly_path([P[0], P[1], P[2], (P[2][0], P[2][1] + 26 * k), (P[1][0], P[1][1] + 30 * k), (P[0][0], P[0][1] + 26 * k)]),
             (186, 182, 190), a=0.2, blur=9.0 * k)
        for s, w, a in SHEEN:
            x = near0[0] + (near1[0] - near0[0]) * s
            fill(c, rect(x - w * k / 2.0, 0, w * k, 1400), (214, 212, 222), a=a, blur=10.0 * k)
        f0, f1 = FEET.get(d), FEET.get(d + 5)
        if f0 and not f1:
            f1 = f0
        if f1 and not f0:
            f0 = f1
        if f0:
            for (x0, y0, s0), (x1, y1, s1) in zip(f0, f1):
                x, y, sc = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, s0 + (s1 - s0) * u
                fill(c, ellipse(x + 4 * sc, y + 52 * sc, 20 * sc, 62 * sc), (34, 32, 40), a=0.42, blur=9.0 * sc)
    stroke(c, poly_path([P[-1], P[0], P[1], P[2]], closed=False), (30, 28, 30), 2.0, a=0.5)
