"""3): - chips: small glass crumbs drawn as soft grey-white OUTLINES with rounded corners (4..6 sides, 12..45 px, line about 3 px), see-through inside; the most numerous middle-sized thing; - lit chips: the same with one facet filled pale pink-white and a red-pink halo round it; - specks: soft grey-white dots 5..12 px, everywhere, densest over the dark tiles in the middle; - panes: sharp-cornered shards 40..200 px, filled pale pink to near white (a little darker pink at one side), brighter rim, strong red-pink halo; many carry an unlit part drawn as a grey outline (a "wing"); - slivers: panes seen edge-on, thin bright or grey lines; - sparkles: tiny white points with a pink halo; - in the first ten frames (3102..3111) a crowd of big milky translucent panes with white edges and a pink-white haze over everything; later the nearest pieces are large and out of focus. s29_shatter.py); here every piece TRAVELS on burst time instead, so nothing pops and the cadence stays. 1. 2. PIECES: seeded pieces of six kinds, all born while the figure breaks (3099.5..3106) inside the figure's silhouette. Each one is thrown sideways (offset * (1 - exp(-t / tau)): fast at first, then coasting) and flies at the camera (everything about it, its distance from the burst's centre and its size, is multiplied by z = 1 / (1 - t / T); T is how many frames it needs to reach the camera). Far pieces (long T) stay small and drift slowly: they are the dust that is still there at the cut. Nearer pieces grow, light up, go out of focus; the near dust and the panes also go OUT softly one by one from ~3113 on (each over 6..10 frames), which is how the cloud thins. The burst's centre sinks from the figure to the middle of the floor. 3. GLOW: a pink-white haze over the centre as a formula (_burst_glow: grows 3100..3104, full to ~3109, gone by ~3128), and a red-pink halo round every lit piece (a soft disc for the small ones, a blurred fat outline for panes), all screened over the floor. 3140 gave #f1d0d3, #fbced4, #f3d2d5); halo #ff1e50; unlit glass and outlines #d9ccd2 at part opacity (grey over small < 20 px; census() below counts my own pieces the same way): film before:    big ~4, middle ~35, small ~15;                           3130: big 3,  middle ~38, small ~12 film now:       big 8, middle 71, small 112;                             3130: big 2,  middle 40, small 54"""
import math

from dn import *
import skia

EX = 975.0                       # the burst's centre line (the figure hangs at x ~ 975)
T0 = 3099.5                      # the glass starts to fly


def _ey(f):
    """height of the burst's centre: it starts on the figure and sinks towards the middle of the floor"""
    return 250.0 + 330.0 * (1.0 - math.exp(-max(0.0, f - 3099.0) / 13.0))


# ------------------------------------------------------------------ shapes
def _poly(pts_):
    p = skia.Path()
    p.moveTo(*pts_[0])
    for q in pts_[1:]:
        p.lineTo(*q)
    p.close()
    return p


def _rpoly(P, k=0.3):
    """polygon with rounded corners (each corner replaced by a curve that starts k of the way along its edges)"""
    n = len(P)
    p = skia.Path()
    for i in range(n):
        a, b, d = P[i - 1], P[i], P[(i + 1) % n]
        s = (b[0] + (a[0] - b[0]) * k, b[1] + (a[1] - b[1]) * k)
        e = (b[0] + (d[0] - b[0]) * k, b[1] + (d[1] - b[1]) * k)
        if i == 0:
            p.moveTo(*s)
        else:
            p.lineTo(*s)
        p.quadTo(b[0], b[1], e[0], e[1])
    p.close()
    return p


def _unit(P):
    """scale and centre a point list so that its longer side is 1"""
    xs = [q[0] for q in P]
    ys = [q[1] for q in P]
    m = max(max(xs) - min(xs), max(ys) - min(ys))
    cx, cy = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
    return [((x - cx) / m, (y - cy) / m) for x, y in P]


def blade(L, w, bend=0.0):
    """long sliver along +x, butt at -L/2 (width w), sharp tip at +L/2"""
    return _poly([(-L / 2, -w * 0.5), (-L / 2 + w * 0.3, w * 0.5 + bend), (L / 2, 0.0)])


def quad(pts_):
    return _poly(pts_)


def _chip_pts(r):
    n = int(r.choice([4, 5, 5, 6]))
    el = r.uniform(1.0, 2.1)
    P = []
    for i in range(n):
        a = (i + r.uniform(-0.3, 0.3)) / n * 2 * math.pi
        rr = r.uniform(0.6, 1.0)
        P.append((math.cos(a) * rr * el, math.sin(a) * rr))
    return _unit(P)


def _pane_pts(r):
    k = r.rand()
    if k < 0.3:                                  # blade
        w = r.uniform(0.14, 0.34)
        return [(-0.5, -w / 2), (-0.5 + r.uniform(0.0, 0.25), w / 2), (0.5, r.uniform(-w / 3, w / 3))]
    if k < 0.8:                                  # four-sided shard
        return _unit([(-0.5, r.uniform(-0.25, -0.08)), (r.uniform(0.0, 0.25), r.uniform(-0.36, -0.2)),
                      (0.5, r.uniform(-0.05, 0.15)), (r.uniform(-0.3, 0.0), r.uniform(0.18, 0.34))])
    return _unit([(-0.5, r.uniform(-0.1, 0.05)), (r.uniform(-0.3, -0.1), r.uniform(-0.34, -0.22)),
                  (r.uniform(0.2, 0.4), r.uniform(-0.3, -0.16)), (0.5, r.uniform(0.0, 0.16)),
                  (r.uniform(-0.2, 0.1), r.uniform(0.22, 0.36))])


def _wing_pts(P, r):
    """the unlit part of a pane: its outline pushed out on one side (a bigger, offset copy)"""
    g = r.uniform(1.1, 1.35)
    ox, oy = r.uniform(-0.12, 0.12), r.uniform(-0.1, 0.1)
    return [(x * g + ox, y * g + oy) for x, y in P]


# lit glass: a little darker pink at one side, near white in the middle (unit coordinates across the pane)
PANE_SH = lin((0, -0.24), (0, 0.24), ["#f2b8c8", "#fff0f3", "#f6d2d8"])
HALO = "#ff1e50"
GLASS = "#d9ccd2"


# ------------------------------------------------------------------ big shards (typed)
# each: (shape in local coords, [(frame, cx, cy, angle_deg, scale), ...])
BIG = [
    (quad([(33, -222), (-95, 170), (-55, 205), (142, -78), (10, 57)]),
     [(3113, 1483, 252, 2, 0.55), (3117, 1473, 292, 1, 0.92), (3122, 1470, 300, 0, 1.0), (3125, 1466, 312, -1, 1.06)]),
    # big pane at the right edge (3125..3135): only its point is in the frame, tip (1565,558) on 3130 and about
    # 190 px wide where it leaves the frame at x 1920 (y 300..490).  It was a 56 px blade that ended at the edge:
    # now a triangle that goes on beyond it (same tip positions and angles as before, centre moved back 100 px).
    (blade(600, 270), [(3124, 1850, 311, 136, 0.7), (3127, 1838, 347, 141, 1.0), (3132, 1837, 433, 157, 1.0),
                       (3135, 1947, 457, 160, 1.25)]),
    # flat shard low centre (3119..3127)
    (quad([(-180, -60), (90, -30), (140, 75), (50, 50), (-120, -20)]),
     [(3118, 930, 740, -4, 0.6), (3122, 950, 860, 0, 1.0), (3126, 985, 1010, 6, 1.35)]),
    # triangle left of centre 3129..3136 (490,545)-(565,600)-(530,710) at 3132
    (quad([(-38, -73), (37, -18), (2, 92)]), [(3128, 560, 550, -5, 0.7), (3132, 528, 618, 0, 1.0),
                                              (3136, 480, 700, 12, 1.25)]),
    # blade top centre 3135..3150: (1008,0)->(900,227) at 3137, (1024,0)->(896,218) 3142, (960,0)->(736,234) 3147
    (blade(250, 34), [(3134, 950, 90, 110, 0.75), (3137, 952, 113, 115, 0.95), (3142, 960, 109, 120, 1.0),
                      (3147, 848, 117, 134, 1.2), (3150, 790, 125, 140, 1.3), (3155, 700, 140, 148, 1.45)]),
    # long blade lower left 3139..3150: (270,540)->(410,950) at 3142, (240,570)->(180,1080) at 3147
    (blade(440, 40), [(3138, 390, 640, 68, 0.7), (3142, 340, 745, 71, 1.0), (3147, 210, 825, 97, 1.15),
                      (3150, 150, 900, 100, 1.3), (3155, 50, 1030, 104, 1.5)]),
    # blade upper left 3129..3135: (136,55)->(73,218) at 3132
    (blade(175, 26), [(3128, 145, 115, 108, 0.75), (3132, 105, 137, 111, 1.0), (3135, 60, 165, 115, 1.2)]),
    # blade top right 3124..3135: (1568..1664, 13..141)
    (blade(150, 26), [(3123, 1590, 110, 118, 0.7), (3127, 1616, 80, 120, 0.95), (3132, 1632, 100, 122, 1.0),
                      (3135, 1660, 110, 125, 1.15)]),
    # triangle mid-left 3119..3125: (650,440)-(800,470)-(690,500) at 3122
    (quad([(-63, -30), (87, 0), (-23, 30)]), [(3118, 720, 420, -8, 0.6), (3122, 713, 470, 0, 1.0),
                                             (3125, 705, 515, 8, 1.15)]),
    # blade left 3118..3126: (318,582)->(382,755) at 3122
    (blade(184, 30), [(3117, 400, 560, 66, 0.7), (3122, 350, 668, 70, 1.0), (3126, 300, 760, 74, 1.2)]),
    # small blade upper left 3119..3125: (490..518, 91..191) at 3122
    (blade(104, 22), [(3118, 520, 150, 92, 0.7), (3122, 504, 141, 95, 1.0), (3125, 492, 130, 98, 1.1)]),
    # burst pieces round the centre at 3112
    (blade(110, 34), [(3106, 870, 300, 60, 0.5), (3112, 836, 314, 55, 1.0), (3116, 790, 345, 50, 1.3)]),
    (blade(140, 40), [(3106, 990, 360, 70, 0.5), (3112, 964, 410, 62, 1.0), (3116, 950, 470, 58, 1.3)]),
    (blade(140, 40), [(3106, 1150, 270, 120, 0.5), (3112, 1190, 310, 125, 1.0), (3116, 1240, 340, 128, 1.3)]),
    (blade(120, 30), [(3106, 1260, 400, 10, 0.5), (3112, 1328, 428, 15, 1.0), (3116, 1400, 450, 18, 1.3)]),
]


def _big_extras(shape, i):
    """gradient across the shard and its wing (the unlit part of the pane, a bigger offset outline)"""
    b = shape.getBounds()
    sh = lin((0, b.top()), (0, b.bottom()), ["#f2b8c8", "#fff0f3", "#f6d2d8"])
    r = rng_for("s29bigwing", i)
    m = skia.Matrix()
    g = r.uniform(1.12, 1.3)
    m.setScale(g, g * r.uniform(1.2, 1.6))
    m.postTranslate(-b.width() * r.uniform(0.04, 0.12), b.height() * r.uniform(-0.3, 0.3))
    wing = skia.Path()
    wing.addPath(shape, m)
    return sh, wing, b.width()


BIG_TRACKS = []
for _i, (_shape, _keys) in enumerate(BIG):
    _sh, _wing, _L = _big_extras(_shape, _i)
    BIG_TRACKS.append((_shape, Track([(k[0], k[1:]) for k in _keys]), _keys[0][0], _keys[-1][0], _sh, _wing, _L))


# ------------------------------------------------------------------ seeded pieces
class _P(object):
    __slots__ = ("kind", "b", "T", "tau", "ox", "oy", "dx", "dy", "s0", "rot", "spin", "shape", "facet", "wing",
                 "a", "ph", "om", "base", "amp", "die", "fade")


def _make(kind, n, T_lo, T_hi, t_pow, s_lo, s_hi, s_pow, r_max, r_pow, spin, lit_frac=0.0, tag="", die=None):
    """n pieces of one kind.  T_lo..T_hi: frames to reach the camera (T_lo * (T_hi / T_lo) ** (u ** t_pow): a
    t_pow above 1 makes more near pieces); s_lo..s_hi: size in px while far (z = 1); r_max / r_pow: how far
    sideways the burst throws them (90 + r_max * u ** r_pow px); die = (frame, span, power): the piece goes out
    softly (over 6..10 frames) from frame + span * u ** power on: it has dropped out of the light."""
    r = rng_for("s29glass", kind + tag)
    out = []
    for i in range(n):
        p = _P()
        p.kind = kind
        p.b = T0 + 4.5 * r.rand() ** 1.5
        p.T = T_lo * (T_hi / float(T_lo)) ** (r.rand() ** t_pow)
        p.tau = r.uniform(5.0, 9.0)
        a, q = r.uniform(0, 2 * math.pi), math.sqrt(r.rand())
        p.ox, p.oy = math.cos(a) * q * 110.0, math.sin(a) * q * 190.0        # somewhere on the figure
        th = r.uniform(0, 2 * math.pi)
        R = 90.0 + r_max * r.rand() ** r_pow
        p.dx, p.dy = math.cos(th) * R, math.sin(th) * R * 0.72
        p.s0 = s_lo + (s_hi - s_lo) * r.rand() ** s_pow
        p.rot = r.uniform(0, 360)
        p.spin = r.uniform(-spin, spin)
        p.a = r.uniform(0.55, 1.0)
        p.ph = r.uniform(0, 2 * math.pi)
        p.om = r.uniform(0.14, 0.42)
        u = r.rand()
        p.die = die[0] + die[1] * u ** die[2] if die else 1e9
        p.fade = r.uniform(6.0, 10.0)
        p.facet = p.wing = None
        p.base, p.amp = 0.0, 0.0
        if kind == "chip":
            P = _chip_pts(r)
            p.shape = _rpoly(P, 0.22)
            if r.rand() < lit_frac:                         # most of it catches the light, one corner stays glass
                p.facet = _rpoly(P[:len(P) - 1], 0.16)
                p.base, p.amp = 0.8, 0.3
        elif kind == "speck":
            P = _chip_pts(r)
            p.shape = _rpoly(P, 0.45)
            if r.rand() < lit_frac:
                p.facet = p.shape
                p.base, p.amp = 0.75, 0.35
        elif kind == "pane":
            P = _pane_pts(r)
            p.shape = _poly(P)
            if r.rand() < 0.35:
                p.wing = _poly(_wing_pts(P, r))
            p.base, p.amp = 0.72, 0.5
        elif kind == "glass":                               # the big milky panes of the first frames
            P = _pane_pts(r)
            p.shape = _poly(P)
            p.base, p.amp = -0.45, 0.95
        elif kind == "sliver":
            w = r.uniform(0.012, 0.035)
            p.shape = _poly([(-0.5, 0.0), (r.uniform(-0.2, 0.2), -w), (0.5, 0.0), (r.uniform(-0.2, 0.2), w)])
            p.base, p.amp = (0.7, 0.45) if r.rand() < 0.65 else (-0.2, 0.6)
        elif kind == "spark":
            p.shape = None
            p.base, p.amp = 0.6, 0.4
        out.append(p)
    return out


PIECES = (_make("speck", 70, 150, 700, 1.0, 7.0, 14.0, 1.3, 1150, 1.0, 4.0, 0.12, tag="far")
          + _make("speck", 200, 60, 160, 1.0, 7.0, 13.5, 1.3, 1150, 1.0, 4.0, 0.12, tag="near", die=(3113, 30, 1.4))
          + _make("chip", 95, 150, 700, 1.0, 15.0, 38.0, 1.5, 1150, 1.0, 3.0, 0.2, tag="far")
          + _make("chip", 190, 60, 160, 1.0, 15.0, 34.0, 1.5, 1150, 1.0, 3.0, 0.36, tag="near", die=(3114, 44, 1.2))
          + _make("spark", 70, 60, 520, 1.5, 2.0, 4.6, 1.5, 1150, 1.0, 0.0, die=(3112, 60, 1.0))
          + _make("sliver", 10, 30, 200, 1.0, 40.0, 120.0, 1.4, 900, 1.0, 1.2, die=(3116, 30, 1.0))
          + _make("pane", 46, 26, 160, 1.0, 24.0, 70.0, 1.5, 1000, 1.0, 1.6, die=(3120, 26, 1.0))
          + _make("glass", 36, 6, 12, 1.0, 30.0, 90.0, 1.2, 520, 1.0, 2.2))
_SMALL = ("speck", "chip", "spark")


def _state(p, f):
    """(x, y, size, angle, alpha, z) of a piece on burst frame f, or None when it is not in the picture"""
    t = f - p.b
    if t <= 0.0:
        return None
    u = t / p.T
    if u >= 0.88:
        return None
    z = 1.0 / (1.0 - u)
    e = 1.0 - math.exp(-t / p.tau)
    x = EX + (p.ox + p.dx * e) * z
    y = _ey(f) + (p.oy + p.dy * e) * z
    s = p.s0 * z * (0.35 + 0.65 * min(1.0, t / 3.0))
    if x < -s or x > 1920.0 + s or y < -s or y > 1080.0 + s:
        return None
    a = min(1.0, t / 1.2) * min(1.0, (0.88 - u) / 0.08)
    if f > p.die:
        q = (f - p.die) / p.fade
        if q >= 1.0:
            return None
        a *= 1.0 - q * q * (3.0 - 2.0 * q)
    if p.kind in _SMALL:
        # crumbs do not come close as big rings: they thin out as they pass out of focus
        a *= 1.0 - min(1.0, max(0.0, (z - 2.0) / 1.8)) ** 2
    else:
        a /= 1.0 + 0.35 * max(0.0, z - 2.4)
    return x, y, s, p.rot + p.spin * t, a, z


def _lit(p, f):
    return max(0.0, min(1.0, p.base + p.amp * math.sin(p.ph + p.om * (f - p.b))))


def census(f, x0=480, y0=270, x1=1440, y1=810):
    """my own pieces inside a box by longest side: (big > 80 px, middle 20..80 px, small < 20 px)"""
    big = mid = small = 0
    sizes = []
    for p in PIECES:
        st = _state(p, f)
        if st is None or st[4] < 0.15:
            continue
        x, y, s = st[0], st[1], st[2]
        if x0 <= x <= x1 and y0 <= y <= y1:
            sizes.append(s * (3.4 if p.kind == "spark" else 1.0))
    for shape, tr, f0, f1, sh, wing, L in BIG_TRACKS:
        if f0 - 0.5 <= f <= f1 + 0.5:
            cx, cy, ang, sc = tr(f)
            if x0 <= cx <= x1 and y0 <= cy <= y1:
                sizes.append(L * sc)
    for s in sizes:
        if s > 80:
            big += 1
        elif s >= 20:
            mid += 1
        else:
            small += 1
    return big, mid, small


# ------------------------------------------------------------------ drawing
# Cost note: on this machine a full-frame blurred layer costs ~0.6 s at 1080p and even a plain full-frame image
# composite ~0.2 s, so nothing here uses layers: halos are soft discs and blurred copies of single shapes
# (a mask blur only works on the shape's own box), sharp pieces go into a few combined paths.
def _mat(x, y, s, rot):
    a = math.radians(rot)
    cs, sn = math.cos(a) * s, math.sin(a) * s
    m = skia.Matrix()
    m.setAll(cs, -sn, x, sn, cs, y, 0.0, 0.0, 1.0)
    return m


_DISC_SH = rad((0, 0), 1.0, ["#ff2a5c", "#ff1e5090", "#ff1e5000"], [0.0, 0.5, 1.0])
_SCREEN = BLEND["screen"]


def _disc(c, x, y, r, a):
    """soft red-pink disc of light (the halo of a small lit piece)"""
    p = skia.Paint(AntiAlias=True)
    p.setShader(_DISC_SH)
    p.setAlphaf(max(0.0, min(1.0, a)))
    p.setBlendMode(_SCREEN)
    c.save()
    c.translate(x, y)
    c.scale(r, r)
    c.drawCircle(0.0, 0.0, 1.0, p)
    c.restore()


def _burst_glow(c, f):
    t = f - T0
    if t <= 0.0:
        return
    k = min(1.0, t / 4.0) * math.exp(-max(0.0, t - 9.0) / 6.0)
    if k < 0.03:
        return
    r = 340.0 + 22.0 * min(t, 28.0)
    cx, cy = EX, _ey(f) - 40.0
    c.drawCircle(cx, cy, r, paint(shader=rad((cx, cy), r, ["#ffd3e0", "#ff7fa6a0", "#ff3a6a40", "#ff3a6a00"],
                                             [0.0, 0.3, 0.65, 1.0]), a=0.42 * k, blend="screen"))


def _blur_of(z):
    """how far out of focus a piece is (blur in art px): sharp while far, soft from z ~1.8 on, very soft right
    in front of the camera.  Continuous, so nothing changes its look from one frame to the next."""
    if z < 1.8:
        return 0.0
    if z < 2.6:
        return (z - 1.8) / 0.8 * 3.0
    return min(10.0, 3.0 + (z - 2.6) * 3.0)


def _halo_pane(c, shp, x, y, s, rot, a, wide=16.0):
    """the light round a lit pane: its outline drawn fat and blurred (wide, red-pink), then a tighter hot rim"""
    with xf(c, x, y, s=s, rot=rot):
        k = 1.0 / s
        stroke(c, shp, HALO, 1.6 * wide * k, a=0.85 * a, blend="screen", closed=True, blur=wide * k)
        fill(c, shp, "#ff4f7e", a=0.8 * a, blend="screen", blur=5.0 * k)


def _draw_pane(c, shp, x, y, s, rot, lit, a, wing=None, sh=PANE_SH, soft=0.0):
    """one pane of glass: milky body with a pale edge, the wing as a grey outline, the lit face on top with a
    white rim (line widths in art pixels: the shape is scaled by s).  soft = blur in art px: as a pane goes out
    of focus its edge lines and its wing melt away and only the soft body and lit face stay."""
    with xf(c, x, y, s=s, rot=rot):
        k = 1.0 / s
        b = soft * k if soft >= 0.4 else 0.0
        e = 1.0 - min(1.0, soft / 3.0)
        if wing is not None and e > 0.05:
            fill(c, wing, GLASS, a=0.10 * a * e, blur=b)
            stroke(c, wing, GLASS, 3.2 * k, a=0.5 * a * e, closed=True, blur=b)
        fill(c, shp, GLASS, a=(0.30 - 0.06 * e) * a, blur=b)
        if e > 0.05:
            stroke(c, shp, "#eee2e7", 2.4 * k, a=0.55 * a * e, closed=True, blur=b)
        if lit > 0.02:
            fill(c, shp, shader=sh, a=lit * a, blur=b)
            if e > 0.05:
                stroke(c, shp, "#ffffff", 1.8 * k, a=0.85 * lit * a * e, closed=True, blur=b)


def draw_shards(c, f):
    if f < T0:
        return
    line = {}            # (width class, alpha class) -> outlines of sharp chips
    body = {}            # alpha class -> sharp specks
    face = {}            # alpha class -> lit facets of sharp chips and specks
    near = []            # chips and specks going out of focus: (piece, x, y, s, rot, a, blur, lit)
    discs = []           # (x, y, r, a) halos of small lit pieces
    streak = skia.Path() # short motion streaks
    cores = skia.Path()
    flares = skia.Path()
    panes = []           # (shape, x, y, s, rot, lit, a, wing, blur)

    hk = 0.3 + 0.7 * min(1.0, max(0.0, (f - 3106.0) / 11.0))
    ck = 0.5 + 0.5 * min(1.0, max(0.0, (f - 3106.0) / 12.0))
    early = 3.2 * (1.0 - min(1.0, max(0.0, (f - 3108.0) / 7.0)))

    for p in PIECES:
        st = _state(p, f)
        if st is None:
            continue
        x, y, s, rot, a, z = st
        if a < 0.02:
            continue
        kind = p.kind
        if kind == "spark":
            lit = _lit(p, f) * a
            r = s * 0.5
            cores.addCircle(x, y, r)
            discs.append((x, y, r * 4.0 + 8.0, 0.7 * lit))
            if p.a > 0.86 and lit > 0.5:                     # a small cross flare on the brightest
                L = r * 5.5
                flares.moveTo(x - L, y)
                flares.lineTo(x + L, y)
                flares.moveTo(x, y - L)
                flares.lineTo(x, y + L)
            continue
        soft = _blur_of(z)
        if kind == "chip" or kind == "speck":
            # a facet lights up as the crumb comes nearer (far dust stays grey)
            lit = _lit(p, f) * a * min(1.0, max(0.0, (z - 1.1) / 0.3)) if p.facet is not None else 0.0
            if lit > 0.05:
                discs.append((x, y, s * 1.2 + 22.0, lit))
            if soft >= 0.4:
                near.append((p, x, y, s, rot, a, soft, lit))
                continue
            m = _mat(x, y, s, rot)
            ac = 1 if p.a * a > 0.72 else 0
            if kind == "chip":
                key = (0 if s < 22 else (1 if s < 42 else 2), ac)
                q = line.get(key)
                if q is None:
                    q = line[key] = skia.Path()
                q.addPath(p.shape, m)
            else:
                q = body.get(ac)
                if q is None:
                    q = body[ac] = skia.Path()
                q.addPath(p.shape, m)
            if lit > 0.05:
                lc = 1 if lit > 0.6 else 0
                q = face.get(lc)
                if q is None:
                    q = face[lc] = skia.Path()
                q.addPath(p.facet, m)
            continue
        lit = _lit(p, f)
        soft = max(soft, early)
        if kind == "glass":
            a *= 0.6
            soft = max(soft, 3.0)                # the milky panes of the first frames are never crisp
        panes.append((p.shape, x, y, s, rot, lit, a, p.wing, soft))
        if lit > 0.3 and soft < 6.0:
            # a short streak behind the fast ones (where it was half a frame ago)
            st0 = _state(p, f - 0.5)
            if st0 is not None:
                vx, vy = (x - st0[0]) * 2.0, (y - st0[1]) * 2.0
                v = math.hypot(vx, vy)
                if v > 11.0:
                    L = min(2.4 * v, 190.0) * min(1.0, (v - 11.0) / 6.0)
                    nx, ny = -vy / v, vx / v
                    hw = min(0.2 * s, 16.0)
                    streak.moveTo(x + nx * hw, y + ny * hw)
                    streak.lineTo(x - nx * hw, y - ny * hw)
                    streak.lineTo(x - vx / v * L, y - vy / v * L)
                    streak.close()

    bigs = []
    for shape, tr, f0, f1, sh, wing, L in BIG_TRACKS:
        if f0 - 0.5 <= f <= f1 + 0.5:
            cx, cy, ang, sc = tr(f)
            bigs.append((shape, cx, cy, ang, sc, pulse(f, f0 - 0.5, f0 + 2.5, f1 - 2.5, f1 + 0.5), sh, wing))

    # ---- light: the haze of the burst, then the halo of every lit thing (they lift the floor's reds near the glass)
    _burst_glow(c, f)
    for x, y, r, a in discs:
        _disc(c, x, y, r, a * hk)
    for shp, x, y, s, rot, lit, a, wing, soft in panes:
        if lit > 0.08:
            _halo_pane(c, shp, x, y, s, rot, lit * a * hk, 16.0 + 1.5 * soft)
    for shape, cx, cy, ang, sc, a, sh, wing in bigs:
        _halo_pane(c, shape, cx, cy, sc, ang, a, 24.0)

    # ---- the glass in focus
    if not streak.isEmpty():
        fill(c, streak, "#ffc9d6", a=0.2)
    for ac, q in body.items():
        fill(c, q, "#c3b6bc", a=0.78 if ac else 0.5)
    for (wc, ac), q in line.items():
        fill(c, q, GLASS, a=0.10)
        stroke(c, q, "#cfc2c8", (2.3, 2.9, 3.7)[wc], a=(0.74 if ac else 0.5) * ck, closed=True)
    for lc, q in face.items():
        fill(c, q, "#f8dce2", a=0.95 if lc else 0.6)
    for shp, x, y, s, rot, lit, a, wing, soft in panes:
        if soft < 0.4:
            _draw_pane(c, shp, x, y, s, rot, lit, a, wing)
    for shape, cx, cy, ang, sc, a, sh, wing in bigs:
        _draw_pane(c, shape, cx, cy, sc, ang, 1.0, a, wing, sh=sh)
    if not cores.isEmpty():
        fill(c, cores, "#fff4f7", a=0.95)
    if not flares.isEmpty():
        stroke(c, flares, "#ffe3ea", 1.3, a=0.6)

    # ---- the glass out of focus: the pieces nearer to the camera, soft, on top
    for p, x, y, s, rot, a, soft, lit in near:
        with xf(c, x, y, s=s, rot=rot):
            k = 1.0 / s
            if p.kind == "chip":
                stroke(c, p.shape, "#cfc2c8", 3.6 * k, a=0.7 * p.a * a * ck, closed=True, blur=soft * k)
            else:
                fill(c, p.shape, "#c3b6bc", a=0.7 * p.a * a, blur=soft * k)
            if lit > 0.05:
                fill(c, p.facet, "#f8dce2", a=lit, blur=soft * k)
    for shp, x, y, s, rot, lit, a, wing, soft in panes:
        if soft >= 0.4:
            _draw_pane(c, shp, x, y, s, rot, lit, a, wing, soft=soft)
