"""Shot 9, frames 560..631: the dusk sky and the far city (soft grey high-rises leaning toward a point far below the frame, rows of dark window dashes, a yellow glow along the skyline). (near ones more than far ones) while the camera swings. So every drawing of the shot gets its own typed key: plus the point where the verticals of that drawing meet. A wall keeps its name, its tones and its window pattern (generated once per name in pattern space and pinned to the wall's four corners) from drawing to drawing, so the in-between frames are real in-betweens: corners travel on straight lines. draw_city(c, ctx, d0, u)     the sky and the city of drawing d0, u of the way to the next drawing"""
import math

from dn import *
import numpy as np
import skia

from .s09_rooftop_b1_kit import pin4, mat, poly_path

__all__ = ["draw_city", "KEYS", "STYLE"]

CITY2 = True


# ---------------------------------------------------------------------------------------- wall styles
# lit, low: tone at the roof and `drop` floors further down.  pitch: floor height at the roof (px); bay: width of
# a window bay (px); rows: floors painted; p: share of dark bays; run: how often neighbouring dark bays join into
# one band; wa: window opacity; streaks: faint dirt streaks; box: roof boxes as (u0, u1, height in floors, colour).
def _st(lit, low, win="#4a453c", pitch=17.0, bay=30.0, rows=110, drop=34, p=0.65, run=0.6, thick=0.52, wa=0.44,
        streaks=0.0, specks=3, box=()):
    return dict(lit=lit, low=low, win=win, pitch=pitch, bay=bay, rows=rows, drop=drop, p=p, run=run, thick=thick, wa=wa,
                streaks=streaks, specks=specks, box=box)


STYLE = {
    "far": _st("#77726b", "#2b2925", win="#25221e", pitch=22, bay=36, rows=90, drop=24, p=0.62, run=0.58, wa=0.8, streaks=0.5),
    "shade": _st("#454136", "#2a2723", win="#211f1b", pitch=22, bay=40, rows=90, drop=30, p=0.4, wa=0.28),
    "mid": _st("#89837a", "#4e4a44", win="#3d3932", pitch=20, bay=34, rows=100, drop=30, p=0.62, run=0.58, wa=0.66, streaks=0.4),
    "olive": _st("#66634f", "#45423a", pitch=20, bay=34, rows=100, drop=32, p=0.3, wa=0.28),
    "lit": _st("#9b927d", "#57534a", pitch=16, bay=30, drop=40, p=0.68, thick=0.58, wa=0.40),
    "litb": _st("#908b7c", "#5f5b50", pitch=17, bay=30, drop=36, p=0.62, run=0.7),
    "lit2": _st("#9a9689", "#4b4740", pitch=16, bay=30, drop=35, p=0.68, thick=0.58, wa=0.47,
                box=((0.35, 0.68, 1.6, "#8d8878"),)),
    "pale": _st("#a39b90", "#6e6a5f", win="#5a554b", pitch=16, bay=34, drop=38, p=0.55, run=0.58, thick=0.52, wa=0.33),
    "dark": _st("#625f4c", "#262420", win="#2a2822", pitch=18, bay=36, drop=30, p=0.45, wa=0.22),
    "side": _st("#7a7558", "#262420", pitch=17, bay=34, drop=26, p=0.4, wa=0.28),
    "grey": _st("#9a968a", "#3f3d30", pitch=19, bay=40, drop=22, p=0.55, run=0.58, thick=0.55, wa=0.33),
    "wall": _st("#9d9889", "#55514a", win="#4c473e", pitch=19, bay=34, rows=110, drop=62, p=0.62, run=0.58, wa=0.32, streaks=0.3),
    "base": _st("#928e7f", "#3d3a34", win="#433f37", pitch=18, bay=36, rows=90, drop=46, p=0.6, run=0.58, wa=0.30, streaks=0.3),
}


# style -> (where the shaded side band starts, share of the face width; its strength)
_SIDE_BAND = {"lit": (0.68, 0.42), "wall": (0.74, 0.38), "lit2": (0.8, 0.3), "mid": (0.8, 0.3)}


def _style(name):
    return STYLE[name.split(":")[0]]


class Wall:
    """One wall on one drawing: the pattern of its style pinned to tl, tr and the vanishing point vp."""

    def __init__(self, name, tl, tr, vp, st=None, wak=1.0):
        self.name, self.wak = name, wak
        st = st or _style(name)
        self.st = st
        tl, tr, vp = np.asarray(tl, float), np.asarray(tr, float), np.asarray(vp, float)
        rows, pitch = st["rows"], st["pitch"]
        wdt = math.hypot(*(tr - tl))
        cols = self.cols = max(1, int(round(wdt / st["bay"])))
        lam_l = rows / (rows + math.hypot(*(vp - tl)) / pitch)
        lam_r = rows / (rows + math.hypot(*(vp - tr)) / pitch)
        lam = (lam_l + lam_r) / 2.0
        bl, br = tl + (vp - tl) * lam, tr + (vp - tr) * lam
        self.quad = [tl, tr, br, bl]
        self.path = poly_path(self.quad)
        self.M = mat(pin4([(0, 0), (cols, 0), (cols, rows), (0, rows)], self.quad))
        m = (tl + tr) / 2.0
        dv = (vp - m) / math.hypot(*(vp - m))
        self.g0, self.g1 = tuple(m), tuple(m + dv * pitch * st["drop"])
        self.boxes = []
        for u0, u1, hf, colr in st["box"]:
            a, b = tl + (tr - tl) * u0, tl + (tr - tl) * u1
            up = -dv * pitch * hf
            self.boxes.append((poly_path([a, a + up, b + up, b]), colr))

    def sil(self):
        p = skia.Path(self.path)
        for bp, _ in self.boxes:
            p.addPath(bp)
        return p

    def draw(self, c):
        st = self.st
        for bp, colr in self.boxes:
            fill(c, bp, colr)
        fill(c, self.path, "#000", shader=lin(self.g0, self.g1, [st["lit"], st["low"]]))
        wins, wins2, spk, stk = _pattern(self.name, st, self.cols)
        c.save()
        c.clipPath(self.path, skia.ClipOp.kIntersect, True)
        c.concat(self.M)
        sb = _SIDE_BAND.get(self.name.split(":")[0])
        if sb and self.cols >= 3:
            u0, al = sb
            x0 = self.cols * u0
            c.drawRect(skia.Rect.MakeLTRB(x0, 0, self.cols, st["rows"]),
                       paint(shader=lin((x0, 0), (x0 + self.cols * 0.08, 0), [col("#4f4d3b", 0.0), col("#4f4d3b", al)])))
        fill(c, stk, mix(st["low"], "#1c1a16", 0.5), a=0.35)
        wa = min(1.0, st["wa"] * self.wak)
        fill(c, wins, st["win"], a=wa)
        fill(c, wins2, st["win"], a=wa * 0.55)
        fill(c, spk, mix(st["lit"], "#f3ecdc", 0.6), a=0.7)
        c.restore()


_PAT = {}


def _pattern(name, st, cols):
    """Window dashes of a wall in pattern space (x: bays 0..cols, y: floors 0..rows); made once per wall."""
    key = (name, cols)
    if key in _PAT:
        return _PAT[key]
    rows, p, run, thick = st["rows"], st["p"], st["run"], st["thick"]
    rg = rng_for("s09b1wall", name)
    wins, wins2, spk, stk = skia.Path(), skia.Path(), skia.Path(), skia.Path()
    for r in range(rows):
        y0 = r + 0.55 - thick / 2.0 + rg.uniform(-0.04, 0.04)
        b = 0
        while b < cols:
            if rg.rand() < p:
                n = 1
                while b + n < cols and rg.rand() < run:
                    n += 1
                x0, x1 = b + rg.uniform(0.05, 0.22), b + n - rg.uniform(0.05, 0.22)
                (wins if rg.rand() < 0.65 else wins2).addRect(skia.Rect.MakeLTRB(x0, y0, x1, y0 + thick))
                b += n
            else:
                b += 1
    for _ in range(st["specks"]):
        x, y = rg.uniform(0.0, max(0.2, cols - 0.4)), rg.uniform(1.0, rows * 0.4)
        spk.addRect(skia.Rect.MakeLTRB(x, y, x + rg.uniform(0.15, 0.3), y + rg.uniform(0.25, 0.5)))
    for _ in range(int(st["streaks"] * cols + 0.5)):
        x, y = rg.uniform(0.1, cols - 0.1), rg.uniform(0.0, rows * 0.3)
        stk.addRect(skia.Rect.MakeLTRB(x, y, x + rg.uniform(0.08, 0.2), y + rg.uniform(rows * 0.12, rows * 0.4)))
    if len(_PAT) > 400:
        _PAT.clear()
    _PAT[key] = (wins, wins2, spk, stk)
    return _PAT[key]


# ---------------------------------------------------------------------------------------- keys
SKY_COLS = ["#ffe2cc", "#ffdbc2", "#ffd8ba", "#fedcae", "#fcdea8"]
SKY_COLS_B = ["#fee0b6", "#fedcae", "#feda9e", "#fdd98e", "#fed489"]
SKY_COLS_C = ["#fdeb96", "#fde98e", "#fde38c", "#fed889", "#fed089"]
SKY_POS = [0.0, 0.4, 0.62, 0.82, 1.0]


def _hex(c):
    return [int(c[i:i + 2], 16) for i in (1, 3, 5)]


def _mixcols(A, B, u):
    out = []
    for a, b in zip(A, B):
        x, y = _hex(a), _hex(b)
        out.append("#%02x%02x%02x" % tuple(int(round(x[i] + (y[i] - x[i]) * u)) for i in range(3)))
    return out
BASE_COLS = ["#5e5b48", "#3f3d31", "#1c1b18"]


class Key:
    """The city on one drawing.  vp: where the verticals meet.  walls: (name, top-left, top-right) back to front.
    base: two points of the line under which the depth between the towers is a dark mass.  sky: the two ends of
    the sky gradient (pale peach high up -> yellow at the skyline)."""

    def __init__(self, vp, walls, base, sky=((0, -260), (0, 420)), cols=None, glow="#ffdc94", atm=(1.0, 1.3, 1.0, 0.0)):
        self.vp, self.walls, self.base, self.sky = tuple(map(float, vp)), list(walls), base, sky
        self.cols, self.glow = cols or SKY_COLS, glow
        a = tuple(atm) + (0.0,) * max(0, 4 - len(atm))
        self.atm = a if len(a) >= 5 else a + (4.5,)
        self.names = [w[0] for w in self.walls]

    def get(self, name):
        for w in self.walls:
            if w[0] == name:
                return w
        return None


def _lerp_pt(a, b, u):
    return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)


def _between(k0, k1, u):
    """In-between of two keys: walls that both have travel on straight lines; a wall that only one key has stays
    with its own key's half of the move and is carried along with the average travel of the others."""
    if k1 is None or u <= 0.0:
        return k0
    if u >= 1.0:
        return k1
    vp = _lerp_pt(k0.vp, k1.vp, u)
    order = k0.walls if u < 0.5 else k1.walls
    pairs = [(k0.get(n), k1.get(n)) for n in k0.names if k1.get(n)]
    if pairs:
        dx = sum((b[1][0] + b[2][0] - a[1][0] - a[2][0]) / 2.0 for a, b in pairs) / len(pairs)
        dy = sum((b[1][1] + b[2][1] - a[1][1] - a[2][1]) / 2.0 for a, b in pairs) / len(pairs)
    else:
        dx = dy = 0.0
    out = []
    for w in order:
        a, b = k0.get(w[0]), k1.get(w[0])
        if a and b:
            out.append((w[0], _lerp_pt(a[1], b[1], u), _lerp_pt(a[2], b[2], u)))
        else:
            s = u if u < 0.5 else u - 1.0
            out.append((w[0], (w[1][0] + dx * s, w[1][1] + dy * s), (w[2][0] + dx * s, w[2][1] + dy * s)))
    base = (_lerp_pt(k0.base[0], k1.base[0], u), _lerp_pt(k0.base[1], k1.base[1], u))
    sky = (_lerp_pt(k0.sky[0], k1.sky[0], u), _lerp_pt(k0.sky[1], k1.sky[1], u))
    atm = tuple(a + (b - a) * u for a, b in zip(k0.atm, k1.atm))
    return Key(vp, out, base, sky, _mixcols(k0.cols, k1.cols, u), k0.glow if u < 0.5 else k1.glow, atm)


def _paint(cv, key):
    glow, soft = key.glow, key.atm[4]
    cv.drawPaint(paint(shader=lin(key.sky[0], key.sky[1], key.cols, SKY_POS)))
    dim, haze, wak, lightl = key.atm[:4]
    walls = [Wall(n, tl, tr, key.vp, wak=wak) for n, tl, tr in key.walls]
    (x0, y0), (x1, y1) = key.base
    k = (y1 - y0) / float(x1 - x0)
    bp = poly_path([(-800, y0 + k * (-800 - x0)), (2800, y0 + k * (2800 - x0)), (2800, 1500), (-800, 1500)])
    # the low sun behind the skyline: a yellow glow that hugs the towers
    for a, blur in ((0.95, 46.0), (0.6, 16.0)):
        with layer(cv, a=a, blur=blur):
            cv.drawPath(bp, paint(glow))
            for w in walls:
                cv.drawPath(w.sil(), paint(glow))
    with layer(cv, blur=soft):               # the city is out of focus
        # the depth between the towers: one long shaded front with its own dim windows
        fill(cv, bp, "#201f1c")
        Wall("base:0", (-800, y0 + k * (-800 - x0)), (2800, y0 + k * (2800 - x0)), key.vp, wak=wak).draw(cv)
        for w in walls:
            w.draw(cv)
        # haze: the glow of the low sun lies over the upper part of the city (only over what is painted here)
        cv.drawPaint(paint(shader=lin((0, 0), (0, 760), [col(key.glow, min(1.0, 0.30 * haze)), col("#cfc6a8", min(1.0, 0.16 * haze)),
                                                         col("#cfc6a8", 0.0)], [0, 0.45, 1.0]), blend="srcatop"))
        if dim < 1.0:
            cv.drawPaint(paint(col("#1b1915", 1.0 - dim), blend="srcatop"))
        if lightl > 0.0:
            cv.drawPaint(paint(shader=lin((0, 0), (1050, 0), [col("#d8cfb4", lightl), col("#d8cfb4", 0.0)]), blend="srcatop"))


_BETWEEN = {}


def draw_city(c, ctx, d0, u):
    if CITY2:
        import sys
        from . import s09_rooftop_b1_city2 as _c2
        return _c2.draw_city2(c, ctx, d0, u, sys.modules[__name__])
    k0, k1 = KEYS.get(d0), KEYS.get(d0 + 5)
    if k0 is None and k1 is None:
        return False
    if k0 is None:
        k0, k1, u = k1, None, 0.0
    if u <= 0.0 or k1 is None:
        img, ppa = ctx.cache("s09b1_city_k%d" % d0, 1920, 1080, lambda cv: _paint(cv, k0), res=0.75)
        draw_image(c, img, 0, 0, 1920, 1080)
    else:
        kk = (d0, round(u, 3))
        if kk not in _BETWEEN:
            if len(_BETWEEN) > 40:
                _BETWEEN.clear()
            _BETWEEN[kk] = _between(k0, k1, u)
        img, ppa = ctx.cache("s09b1_city_b%d_%.3f" % kk, 1920, 1080, lambda cv: _paint(cv, _BETWEEN[kk]), res=0.5)
        draw_image(c, img, 0, 0, 1920, 1080)
    return True


KEYS = {
    559: Key((1820, 4180), [
        ("far:r1c", (1740, -150), (2100, -150)), ("shade:r1b", (1665, -150), (1740, -150)), ("far:r1", (1545, -150), (1665, -150)),
        ("shade:r0", (1500, -100), (1545, -100)), ("mid:r2", (885, -100), (1500, -100)), ("lit:tc", (700, -40), (885, -40)),
        ("side:tbs", (635, 95), (700, 20)), ("lit2:tb", (490, 255), (635, 95))],
        base=((300, 340), (900, 220))),
    564: Key((1840, 2780), [
        ("far:r1c", (1780, -200), (2100, -200)), ("shade:r1b", (1748, -200), (1780, -200)), ("far:r1", (1300, -200), (1748, -200)),
        ("mid:r2", (1050, -150), (1300, -150)), ("mid:r2b", (900, -100), (1050, -100)), ("litb:te", (810, 30), (900, 0)),
        ("lit:tc", (630, 105), (810, 30)), ("lit2:tb3", (530, 225), (630, 195)), ("side:tb2", (497, 150), (560, 185)),
        ("lit2:tb", (350, 165), (497, 150)), ("side:tbs", (315, 182), (352, 165))],
        base=((0, 310), (900, 200))),
    569: Key((1500, 2650), [
        ("far:r1c", (1750, -260), (2100, -260)), ("far:r1", (1400, -260), (1750, -260)), ("shade:r1b", (1305, -260), (1402, -260)),
        ("mid:r2", (1040, -200), (1307, -200)), ("olive:r3", (1000, -200), (1042, -200)), ("litb:te", (880, 22), (1002, -30)),
        ("olive:tes", (848, 32), (882, 22)), ("pale:td", (742, 152), (850, 108)), ("lit:tc", (555, 100), (724, 76)),
        ("lit2:tb", (385, 256), (556, 196)), ("side:tbs", (298, 256), (387, 240)), ("grey:ta", (-260, 30), (190, 36))],
        base=((0, 262), (900, 240))),
    574: Key((2040, 5000), [
        ("far:r1c", (1745, -200), (2100, -200)), ("shade:r1b", (1680, -200), (1745, -200)), ("far:r1", (1395, -200), (1680, -200)),
        ("shade:r0", (1335, -150), (1395, -150)), ("mid:r2", (1050, -150), (1335, -150)), ("litb:te", (855, 22), (1050, 5)),
        ("olive:tes", (835, 30), (857, 22)), ("lit:tc", (630, 165), (855, 132)), ("lit2:tb", (225, 218), (382, 188)),
        ("dark:ta", (322, 15), (600, -5)), ("dark:l0", (-100, 95), (55, 90))],
        base=((0, 222), (900, 172))),
    579: Key((1900, 4500), [
        ("far:r1c", (1800, -200), (2100, -200)), ("shade:r1b", (1740, -200), (1800, -200)), ("far:r1", (1500, -200), (1740, -200)),
        ("mid:r2", (1185, 100), (1500, 60)), ("lit:tc", (960, 135), (1185, 112)), ("lit2:tb", (600, 142), (840, 120)),
        ("side:tbs", (530, 185), (600, 150)), ("dark:ta", (720, -30), (900, -30)), ("wall:tl", (60, -60), (500, -60)),
        ("dark:l0", (-200, 120), (60, 100))],
        base=((0, 200), (1400, 150))),
    584: Key((1500, 4000), [
        ("lit:m3", (1725, 62), (1960, 40)), ("wall:w3", (1500, -50), (1725, -50)), ("lit:m2", (1215, 135), (1500, 105)),
        ("dark:d2", (1110, -50), (1215, -50)), ("wall:w2", (1005, -50), (1110, -50)), ("lit2:m1", (810, 150), (1005, 135)),
        ("wall:w1", (398, -50), (810, -50)), ("dark:d1", (195, 150), (390, 125)), ("mid:mL", (-200, 360), (140, 345))],
        base=((0, 352), (1900, 150)), sky=((0, -200), (0, 380)), cols=SKY_COLS_B, glow='#fde29a', atm=(1.0, 0.8, 1.6)),
    589: Key((1500, 5000), [
        ("wall:w3", (1840, -50), (2100, -50)), ("lit:m2", (1500, 125), (1840, 100)), ("dark:d2", (1380, -50), (1500, -50)),
        ("wall:w2", (1245, -50), (1380, -50)), ("lit2:m1", (1035, 150), (1245, 128)), ("wall:w1", (660, -50), (1035, -50)),
        ("lit:m0", (315, 312), (570, 290)), ("dark:d1", (500, 140), (665, 125)), ("wall:w0", (-150, 60), (285, 45))],
        base=((0, 320), (1900, 150)), sky=((0, -200), (0, 380)), cols=SKY_COLS_B, glow='#fde29a', atm=(0.9, 0.5, 2.0, 0.0, 4.0)),
    594: Key((1700, 5500), [
        ("wall:w3", (1870, -50), (2100, -50)), ("lit:m2", (1725, 85), (1880, 70)), ("dark:d2", (1530, -50), (1725, -50)),
        ("wall:w2", (1440, -50), (1530, -50)), ("lit2:m1", (1200, 130), (1440, 105)), ("wall:w1", (830, -50), (1200, -50)),
        ("lit:m0", (500, 292), (700, 268)), ("dark:d1", (675, 135), (830, 110)), ("wall:w0b", (218, 62), (485, 58)),
        ("wall:w0", (40, 52), (200, 75)), ("dark:d0", (-200, 40), (45, 45))],
        base=((0, 300), (1900, 120)), sky=((0, -200), (0, 380)), cols=SKY_COLS_B, glow='#fde29a', atm=(0.9, 0.5, 2.0, 0.0, 4.0)),
    599: Key((1880, 5500), [
        ("dark:d2", (1600, -50), (2100, -50)), ("lit2:m1", (1388, 75), (1600, 50)), ("wall:w1", (998, -50), (1388, -50)),
        ("lit:m0", (652, 270), (900, 240)), ("dark:d1", (832, 105), (998, 68)), ("wall:w0b", (420, 40), (660, 22)),
        ("wall:w0", (225, 38), (420, 65)), ("dark:d0", (68, 68), (225, 38)), ("lit:mL", (-50, 362), (160, 338))],
        base=((0, 365), (1900, 80)), sky=((0, -200), (0, 380)), cols=SKY_COLS_B, glow='#fde29a', atm=(0.9, 0.5, 2.0, 0.0, 4.0)),
    604: Key((1920, 4200), [
        ("wall:w1", (1190, -50), (1760, -50)), ("lit:m0", (800, 225), (1000, 195)), ("dark:d1", (985, 75), (1190, 40)),
        ("wall:w0", (420, 30), (800, 10)), ("dark:d0", (285, 50), (420, 25)), ("lit:mL", (-50, 340), (250, 300))],
        base=((0, 345), (1900, 150)), sky=((0, -200), (0, 380)), cols=SKY_COLS_C, glow='#fdea92', atm=(0.78, 0.4, 2.1, 0.0, 3.8)),
    609: Key((1790, 3700), [
        ("wall:w1", (1340, -50), (2100, -50)), ("lit:m1", (960, 185), (1200, 150)), ("dark:d1", (1160, -50), (1340, -50)),
        ("wall:w0", (600, -50), (960, -50)), ("dark:d0", (480, 20), (600, -10)), ("lit:m0", (380, 290), (660, 262)),
        ("wall:wL", (-60, 112), (260, 85))],
        base=((0, 300), (1900, 150)), sky=((0, -200), (0, 380)), cols=SKY_COLS_C, glow='#fdea92', atm=(0.7, 0.3, 2.2, 0.0, 3.7)),
    614: Key((2080, 5800), [
        ("wall:w1", (1540, -50), (2100, -50)), ("lit:m1", (1110, 100), (1380, 70)), ("dark:d1", (1330, -50), (1540, -50)),
        ("wall:w0b", (790, -50), (1120, -50)), ("dark:d0", (690, -50), (790, -50)), ("lit:m0", (520, 225), (700, 200)),
        ("wall:w0", (300, 70), (490, 55)), ("wall:wL", (100, 115), (300, 85)), ("lit:mL", (-100, 230), (110, 200))],
        base=((0, 240), (1900, 110)), sky=((0, -200), (0, 380)), cols=SKY_COLS_C, glow='#fdea92', atm=(0.7, 0.3, 2.2, 0.2, 3.7)),
    619: Key((2100, 6000), [
        ("wall:w1", (1750, -50), (2100, -50)), ("lit:m1", (1240, 75), (1500, 50)), ("dark:d1", (1500, -50), (1750, -50)),
        ("wall:w0b", (930, -50), (1250, -50)), ("dark:d0", (830, -50), (930, -50)), ("lit:m0", (640, 195), (880, 172)),
        ("litb:w0c", (450, 40), (630, 25)), ("wall:w0", (290, 95), (450, 80)), ("wall:wL", (-150, -50), (260, -50)),
        ("lit:mL", (-120, 330), (150, 300))],
        base=((0, 220), (1900, 90)), sky=((0, -200), (0, 380)), cols=SKY_COLS_C, glow='#fdea92', atm=(0.7, 0.3, 2.2, 0.32, 3.7)),
    624: Key((2150, 6000), [
        ("wall:w1", (1850, -50), (2200, -50)), ("lit:m1", (1360, 80), (1620, 55)), ("dark:d1", (1610, -50), (1850, -50)),
        ("wall:w0b", (1040, -50), (1360, -50)), ("dark:d0", (930, -50), (1040, -50)), ("lit:m0", (760, 205), (960, 185)),
        ("litb:w0c", (560, 50), (740, 30)), ("wall:w0", (420, 95), (570, 80)), ("wall:wL", (120, -50), (400, -50)),
        ("lit:mL2", (-60, 60), (100, 50)), ("lit:mL", (-60, 320), (230, 290))],
        base=((0, 230), (1900, 95)), sky=((0, -200), (0, 380)), cols=SKY_COLS_C, glow='#fdea92', atm=(0.7, 0.3, 2.2, 0.4, 3.7)),
    629: Key((2200, 6000), [
        ("wall:w1", (1960, -50), (2300, -50)), ("lit:m1", (1450, 70), (1720, 45)), ("dark:d1", (1710, -50), (1960, -50)),
        ("wall:w0b", (1115, -50), (1450, -50)), ("dark:d0", (1000, -50), (1115, -50)), ("lit:m0", (820, 205), (1000, 190)),
        ("litb:w0c", (650, 40), (820, 30)), ("wall:w0", (500, 105), (660, 95)), ("wall:wL", (240, -50), (470, -50)),
        ("lit:mL2", (60, 140), (220, 125)), ("lit:mL", (170, 300), (330, 275))],
        base=((0, 300), (1900, 95)), sky=((0, -200), (0, 380)), cols=SKY_COLS_C, glow='#fdea92', atm=(0.7, 0.3, 2.2, 0.4, 3.7)),
}
