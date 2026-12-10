"""mullions, ragged blots), plus the near-left pieces: the lit fragments in the dark gap, the wall below the ledge and the ledge itself. Face(TL, TR, BR, BL)      flat pattern pinned to four typed corners (2D projective map, floors foreshorten) bands / ticks / vbars / hbars / blot     mark generators (seeded, return skia.Path) draw_mid_fragments, draw_lower_wall, draw_ledge, draw_glow"""
import math

from dn import *
import skia

__all__ = ["Face", "bands", "ticks", "vbars", "hbars", "blot", "strip", "P", "draw_glow", "draw_ledge_dirt", "patches"]


# ------------------------------------------------------------------------------------------- faces
class Face:
    """A flat face pinned to four screen corners TL, TR, BR, BL: pt(u, v) maps the unit square onto the quad with a
    2D projective transform, so evenly spaced floors / bays converge the way the typed corners say."""

    def __init__(self, TL, TR, BR, BL):
        (x0, y0), (x1, y1), (x2, y2), (x3, y3) = TL, TR, BR, BL
        dx1, dx2, sx = x1 - x2, x3 - x2, x0 - x1 + x2 - x3
        dy1, dy2, sy = y1 - y2, y3 - y2, y0 - y1 + y2 - y3
        den = dx1 * dy2 - dx2 * dy1
        g = (sx * dy2 - dx2 * sy) / den
        h = (dx1 * sy - sx * dy1) / den
        self.k = (x1 - x0 + g * x1, x3 - x0 + h * x3, x0, y1 - y0 + g * y1, y3 - y0 + h * y3, y0, g, h)
        self.Q = [TL, TR, BR, BL]
        self.ulen = math.hypot(x1 - x0, y1 - y0)
        self.vlen = math.hypot(x3 - x0, y3 - y0)

    def pt(self, u, v):
        a, b, c_, d, e, f, g, h = self.k
        w = g * u + h * v + 1.0
        return ((a * u + b * v + c_) / w, (d * u + e * v + f) / w)

    def quad(self, p, u0, u1, v0, v1):
        p.moveTo(*self.pt(u0, v0))
        p.lineTo(*self.pt(u1, v0))
        p.lineTo(*self.pt(u1, v1))
        p.lineTo(*self.pt(u0, v1))
        p.close()

    def path(self, u0=0.0, u1=1.0, v0=0.0, v1=1.0):
        p = skia.Path()
        self.quad(p, u0, u1, v0, v1)
        return p


def P(spec):
    return poly(spec)


def strip(p, F, u0, u1, v, th, r, rag=0.25, step=13.0):
    """one ragged strip along the floor line v from u0 to u1, thickness th (in v units): a brush mark"""
    n = max(1, int((u1 - u0) * F.ulen / step))
    top, bot = [], []
    for i in range(n + 1):
        u = u0 + (u1 - u0) * i / n
        top.append(F.pt(u, v - th * 0.5 * (1 + rag * (r.random() * 2 - 1))))
        bot.append(F.pt(u, v + th * 0.5 * (1 + rag * (r.random() * 2 - 1))))
    p.moveTo(*top[0])
    for q in top[1:]:
        p.lineTo(*q)
    for q in reversed(bot):
        p.lineTo(*q)
    p.close()


def bands(F, rows, seed, v0=0.0, v1=1.0, u0=0.0, u1=1.0, th=0.5, run=(0.15, 0.6), gap=0.04, dens=0.85, rag=0.25,
          vj=0.08, sj=0.0, step=13.0):
    """window bands: in each of `rows` floors, ragged strips along the floor line broken by gaps.
    th: strip thickness as a share of the floor; run: strip length range (share of u0..u1); dens: number or
    function (u, v) -> chance that a strip is painted."""
    r = rng_for("s12bands", seed)
    p = skia.Path()
    dv = (v1 - v0) / rows
    for i in range(rows):
        v = v0 + dv * (i + 0.5 + (r.random() - 0.5) * vj)
        u = u0 + (u1 - u0) * 0.02 * r.random()
        while u < u1 - 0.01:
            ln = (u1 - u0) * (run[0] + (run[1] - run[0]) * r.random())
            ub = min(u1, u + ln)
            d = dens((u + ub) / 2, v) if callable(dens) else dens
            if r.random() < d:
                strip(p, F, u, ub, v + dv * sj * (r.random() - 0.5), dv * th * (0.7 + 0.6 * r.random()), r, rag, step)
            u = ub + (u1 - u0) * gap * (0.3 + 1.4 * r.random())
    return p


def ticks(F, rows, cols, seed, p=0.5, w=(0.5, 0.9), h=(0.35, 0.6), v0=0.0, v1=1.0, u0=0.0, u1=1.0, kind="quad",
          jit=0.15):
    r = rng_for("s12ticks", seed)
    out = skia.Path()
    du, dv = (u1 - u0) / cols, (v1 - v0) / rows
    for i in range(rows):
        for j in range(cols):
            uc = u0 + du * (j + 0.5 + (r.random() - 0.5) * jit)
            vc = v0 + dv * (i + 0.5 + (r.random() - 0.5) * jit)
            pr = p(uc, vc) if callable(p) else p
            if r.random() >= pr:
                continue
            ww = du * (w[0] + (w[1] - w[0]) * r.random()) / 2
            hh = dv * (h[0] + (h[1] - h[0]) * r.random()) / 2
            k = kind if kind != "mix" else ("tri" if r.random() < 0.45 else "quad")
            if k == "tri":
                a_ = F.pt(uc - ww, vc - hh * (0.6 + 0.6 * r.random()))
                b_ = F.pt(uc + ww, vc - hh * (0.6 + 0.6 * r.random()))
                c_ = F.pt(uc + ww * (r.random() - 0.5), vc + hh * 1.3)
                out.moveTo(*a_)
                out.lineTo(*b_)
                out.lineTo(*c_)
                out.close()
            else:
                e = lambda: 1 + 0.35 * (r.random() - 0.5)
                out.moveTo(*F.pt(uc - ww * e(), vc - hh * e()))
                out.lineTo(*F.pt(uc + ww * e(), vc - hh * e()))
                out.lineTo(*F.pt(uc + ww * e(), vc + hh * e()))
                out.lineTo(*F.pt(uc - ww * e(), vc + hh * e()))
                out.close()
    return out


def vbars(F, cols, seed=0, w=0.2, v0=0.0, v1=1.0, u0=0.0, u1=1.0, jit=0.0, skip=0.0, vjit=0.0, edge=True):
    """mullions: thin quads on the bay lines (cols + 1 lines if edge else the cols - 1 inner ones)"""
    r = rng_for("s12vbars", seed)
    p = skia.Path()
    du = (u1 - u0) / cols
    for j in (range(cols + 1) if edge else range(1, cols)):
        if r.random() < skip:
            continue
        u = u0 + du * (j + (r.random() - 0.5) * jit)
        hw = du * w * 0.5 * (0.8 + 0.4 * r.random())
        a = v0 + (v1 - v0) * vjit * r.random()
        b = v1 - (v1 - v0) * vjit * r.random()
        F.quad(p, u - hw, u + hw, a, b)
    return p


def hbars(F, rows, seed=0, th=0.15, v0=0.0, v1=1.0, u0=0.0, u1=1.0, rag=0.15, skip=0.0, at=0.0):
    """floor lines: thin ragged strips on the row lines (at = 0) or in the middle of the rows (at = 0.5)"""
    r = rng_for("s12hbars", seed)
    p = skia.Path()
    dv = (v1 - v0) / rows
    for i in range(rows):
        if r.random() < skip:
            continue
        strip(p, F, u0, u1, v0 + dv * (i + at), dv * th, r, rag, step=30.0)
    return p


def patches(seed, fu=1.5, fv=3.0, lo=0.0, hi=1.0, sharp=2.5, bias=0.0):
    r = rng_for("s12patch", seed)
    ph = [(6.2832 * r.random(), 6.2832 * r.random(), 0.6 + 0.9 * r.random(), 0.6 + 0.9 * r.random()) for _ in range(3)]

    def fn(u, v):
        t = 0.0
        for (a, b, ku, kv) in ph:
            t += math.sin(a + 6.2832 * fu * ku * u) * math.sin(b + 6.2832 * fv * kv * v)
        return lo + (hi - lo) * (0.5 + 0.5 * math.tanh(sharp * t / 1.5 + bias))
    return fn


def blot(p, x, y, w, h, r, n=7, rough=0.35, rot=0.0):
    """a ragged little blot (n corners at jittered radii) of about w x h px, turned by rot degrees"""
    ca, sa = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    for q in range(n):
        th = 2 * math.pi * (q + 0.5 * r.random()) / n
        rr = 1.0 - rough * r.random()
        px, py = 0.5 * w * rr * math.cos(th), 0.5 * h * rr * math.sin(th)
        X, Y = x + px * ca - py * sa, y + px * sa + py * ca
        if q == 0:
            p.moveTo(X, Y)
        else:
            p.lineTo(X, Y)
    p.close()


# ------------------------------------------------------------------------------------------- the dark gap
def draw_mid_fragments(c):
    TAN, PALE, DK = "#b89c7c", "#d4c2a4", "#3e2e1c"
    with layer(c, a=0.78, blur=1.1):
        # antenna / roof edges at the top
        for spec in ("330,583 356,596 353,601 328,589", "343,588 348,585 352,600 347,603",
                     "450,584 474,590 506,612 502,618 470,600 448,591", "480,596 510,590 512,596 483,603",
                     "492,606 520,622 517,628 489,612", "288,596 322,588 324,593 290,602"):
            fill(c, P(spec), "#c9b596", a=0.8)
        # M1: pale roof slab, lit face with a dark oval window, slatted column under it
        fill(c, P("316,638 400,617 404,626 322,648"), PALE)
        fill(c, P("325,649 359,645 361,722 341,727"), shader=lin((0, 649), (0, 727), ["#a88c68", "#bca282"]))
        fill(c, ellipse(346, 680, 6, 11, rot=-8), DK, a=0.9, blur=0.8)
        fill(c, P("361,646 398,632 400,700 362,712"), "#4e3a22")
        fill(c, P("343,722 382,716 384,776 348,782"), "#5a4630")
        for k in range(6):
            y = 725 + k * 9.5
            fill(c, P("%d,%.1f %d,%.1f %d,%.1f %d,%.1f" % (346, y, 380, y - 5, 381, y - 1, 347, y + 4)), "#a48c6c", a=0.85)
        # M2: block with a pale top and a dark window, a pale diagonal bar under it
        fill(c, P("405,622 440,612 466,634 466,676 408,682"), "#7c684c")
        fill(c, P("409,620 441,611 462,636 442,648 424,640"), "#e2d4bc")
        fill(c, P("424,626 440,622 448,634 434,640"), DK, a=0.85)
        fill(c, P("422,668 464,660 465,668 424,676"), "#c2ab8c", a=0.9)
        # M3: tall lit slab with a chamfered pale top and a dark vertical slot
        fill(c, P("405,701 414,696 464,722 468,735 466,885 445,913 432,858 420,731"),
             shader=lin((0, 700), (0, 905), ["#c6ac8c", "#bca284", "#a2856c"]))
        fill(c, P("405,701 414,695 462,720 458,728 412,708"), "#ead9c2")
        fill(c, P("441,756 452,758 453,842 443,838"), "#5a4630", blur=0.8)
        fill(c, P("405,701 420,731 432,858 445,913 436,912 424,860 410,735"), "#7a644c", a=0.8)
        fill(c, P("455,800 466,800 466,885 456,893"), "#8a7058", a=0.6, blur=1.5)
        # a few tiny lit dots further down the gap
        for (x, y) in ((300, 760), (318, 812), (352, 842), (372, 900), (390, 942)):
            fill(c, ellipse(x, y, 3.5, 2.2), "#a89070", a=0.7)


# ------------------------------------------------------------------------------------------- wall under the ledge
LW = Face((-112, 556), (316, 556), (420, 1080), (-8, 1080))      # near wall: verticals lean 0.2 to the right
LW_CLIP = P("0,556 415,1080 0,1080")


def draw_lower_wall(c):
    """the near wall seen below the ledge: pinkish tan, 23 floors of pale bars, darker piers, clusters of dark dots"""
    with clip(c, LW_CLIP):
        fill(c, LW.path(), shader=lin((0, 560), (0, 1080), ["#cfc2b8", "#b5aa9f", "#9a8a7e", "#7a6a60"], [0, 0.46, 0.75, 1]))
        fill(c, bands(LW, 23, 71, th=0.58, run=(0.12, 0.45), gap=0.012, dens=0.95, rag=0.2), "#e6ddd5", a=0.6, blur=0.6)
        fill(c, vbars(LW, 6, 72, w=0.1, jit=0.1), "#b09c8e", a=0.7, blur=1.2)
        fill(c, vbars(LW, 6, 73, w=0.03, u0=0.02, u1=1.02), "#7a6658", a=0.5, blur=0.6)
        fill(c, ticks(LW, 23, 36, 74, p=lambda u, v: 0.05 + 0.1 * v, w=(0.3, 0.55), h=(0.3, 0.5), kind="mix"), "#4a3c34", a=0.8, blur=0.5)
        # the wall darkens along the ledge and towards the bottom right
        fill(c, P("0,556 415,1080 340,1080 0,600"), shader=lin((120, 760), (84, 796), ["#5a4a4050", "#5a4a4000"]))
        fill(c, P("200,860 415,1080 120,1080"), "#4a3c34", a=0.45, blur=30)


# ------------------------------------------------------------------------------------------- the ledge
LEDGE = P("0,462 433,900 613,1080 415,1080 0,553")


def draw_ledge(c):
    # top surface: pale, a little lilac, greyer and darker towards Light's feet (the dirt on it slides: draw_ledge_dirt)
    fill(c, LEDGE, shader=lin((60, 500), (430, 1080), ["#f0eaec", "#e8e1e4", "#d4ced2", "#b6b2b4", "#8c8888"],
                               [0, 0.3, 0.58, 0.8, 1]))
    with clip(c, LEDGE):
        # the rounded lower edge: a grey band along the dark line
        fill(c, P("0,553 415,1080 470,1080 30,548"), shader=lin((150, 760), (182, 738), ["#7a726e", "#7a726e00"]), blur=3)
    stroke(c, P("0,553 415,1080"), "#3a3634", 7.0, cap="butt", blur=0.5)
    stroke(c, P("120,582 433,900 613,1080"), "#4a4644", 1.6, a=0.7, cap="butt")


LEDGE_VP = (-352.0, 106.0)      # where the upper edge (slope 1.0116) and the dark lower line (slope 1.27) meet
LEDGE_K = 1.79e-6               # slide: d(1/D)/dframe
_SPECK = []


def _ledge_specks():
    """the dirt, laid out once along the strip: (u0, v, [unit outline]) with u0 = 1/D on frame 1600 (even along the
    real ledge = denser towards the far end), v = 0 at the upper edge .. 1 at the dark line; dashes mostly run along
    the ledge, a few sit in loose trails, some are rounder smudges"""
    if _SPECK:
        return _SPECK
    r = rng_for("s12ledgeslide")
    trail_v = 0.45
    for k in range(250):
        u0 = 0.00090 + 0.00222 * r.random()
        if r.random() < 0.6:                      # a loose wandering trail down the middle of the band
            trail_v = min(0.75, max(0.2, trail_v + (r.random() - 0.5) * 0.2))
            v = trail_v + (r.random() - 0.5) * 0.16
        else:
            v = 0.06 + 0.8 * r.random()
        big = r.random() < 0.2
        ln = (11 + 14 * r.random()) if big else (4 + 10 * r.random())
        th = (5 + 5 * r.random()) if big else (1.8 + 2.6 * r.random())
        rot = math.radians(48 + (r.random() - 0.5) * (120 if big else 44))
        ca, sa = math.cos(rot), math.sin(rot)
        n = 6 if big else 5
        pts = []
        for q in range(n):
            a = 2 * math.pi * (q + 0.5 * r.random()) / n
            rr = 1.0 - 0.4 * r.random()
            px, py = 0.5 * ln * rr * math.cos(a), 0.5 * th * rr * math.sin(a)
            pts.append((px * ca - py * sa, px * sa + py * ca))
        _SPECK.append((u0, v, pts, big))
    return _SPECK


def draw_ledge_dirt(c, f):
    """the sliding dirt for frame f (drawn over the cached plate, under Light)"""
    small, bigp = skia.Path(), skia.Path()
    du = LEDGE_K * (f - 1600.0)
    for (u0, v, pts, big) in _ledge_specks():
        u = u0 - du
        if u < 0.00100 or u > 0.00290:
            continue
        D = 1.0 / u
        x, y = LEDGE_VP[0] + D, LEDGE_VP[1] + (1.0116 + 0.2584 * v) * D
        sc = D / 640.0
        p = bigp if big else small
        p.moveTo(x + pts[0][0] * sc, y + pts[0][1] * sc)
        for (px, py) in pts[1:]:
            p.lineTo(x + px * sc, y + py * sc)
        p.close()
    with clip(c, LEDGE):
        fill(c, bigp, "#8a8690", a=0.36, blur=1.8)
        fill(c, small, "#6c6a78", a=0.6, blur=0.9)


def draw_glow(c):
    # nothing is laid over Light: the warm haze belongs to the plate (s12_overlook_city.draw_bg)
    return
