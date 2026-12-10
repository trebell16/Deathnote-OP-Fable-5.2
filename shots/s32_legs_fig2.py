"""the billowing dust in front of the shins. untucked white shirt with folds, dark red belt with a silver clover buckle, thick billowing dust over the shins. blobs, grey mitten shapes, belt a flat pink rectangle, the dust a flat grey band." sil / legl   two closed outlines with fixed point counts on every drawing (so they in-between): the pelvis with the screen-right leg, and the screen-left leg. Filled with the cloth's SHADOW tone (`base`, lit          the lit cloth as crisp shapes with zigzag shadow edges, each with its own gradient through up to Clipped to the two outlines. folds        crisp dark fold wedges over the lit cloth (s32_legs_folds2). ink          thin fold lines. belt, buckle, shirt (pale pieces), shade (grey pieces), shirt_ink (fold strokes), hand (skin shapes). All twelve drawings of the walk are typed; on the two in-between frames after each held drawing the outlines are tweened and the inner shapes of the two neighbours are cross-dissolved (weights 1 - t and t, added)."""
import math

from dn import *
import numpy as np
import skia

SOFT = 0.0          # no per-shape edge blur: the shot's post() softens the whole picture (sigma 1.8), and mask
                    # blurs on the many big shapes cost seconds per 1080p frame
HALO = "#30493b"


# ------------------------------------------------------------------------------------------------ preparation
def _stab(spec, off):
    P, C, E = pts(spec)
    return P - np.array(off, float), C, E


def _grad(tone, off):
    if isinstance(tone, str):
        return ("flat", tone)
    assert 2 <= len(tone) <= 5, tone
    p = np.array([[x - off[0], y - off[1]] for x, y, _ in tone], float)
    d = p[-1] - p[0]
    L2 = float(d @ d) or 1.0
    pos = [float(np.clip((q - p[0]) @ d / L2, 0.0, 1.0)) for q in p]
    for i in range(1, len(pos)):
        pos[i] = max(pos[i], pos[i - 1] + 1e-3)
    pos[-1] = max(pos[-1], 1.0)
    return ("lin", lin(tuple(p[0]), tuple(p[-1]), [t[2] for t in tone], pos))


def prep(POSES, FOLDS, FOLD_TONE, FOLD_A, LIT_A, SHAKE):
    """Poses typed in the screen coordinates of their own frame -> stabilised coordinates, shaders built."""
    out = {}
    for d, p in POSES.items():
        off = SHAKE[p["frame"]]
        q = dict(frame=p["frame"], sil=_stab(p["sil"], off), legl=_stab(p["legl"], off),
                 belt=_stab(p["belt"], off), front=p.get("front", "r"))
        q["base"] = _grad(p["base"], off)
        q["base_l"] = _grad(p.get("base_l", p["base"]), off)
        tones = p.get("tone", {})
        alpha = dict(p.get("alpha", {}))
        alpha.update(LIT_A.get(d, {}))
        grow = p.get("grow", {})
        q["lit"] = [(path(_stab(s, off)), _grad(tones[n], off), alpha.get(n, 1.0), float(grow.get(n, 0.0)))
                    for n, s in p.get("lit", {}).items()]
        ftone = dict(FOLD_TONE)
        ftone.update(p.get("fold_tone", {}))
        fa = FOLD_A.get(d, {})
        q["fold"] = [(path(_stab(s, off)), _grad(ftone.get(n, ftone["*"]), off), fa.get(n, 1.0))
                     for n, s in FOLDS.get(d, {}).items()]
        q["ink"] = [(_stab(s, off), col_, a_) for s, col_, a_ in p.get("ink", [])]
        for g in ("shirt", "shade", "hand"):
            tg = p.get(g + "_tone", {})
            q[g] = [(path(_stab(s, off)), _grad(tg[n], off)) for n, s in p.get(g, {}).items()]
        q["shirt_ink"] = [(_stab(s, off), col_, a_) for s, col_, a_ in p.get("shirt_ink", [])]
        q["belt_tone"] = _grad(p.get("belt_tone", "#8a5a5e"), off)
        q["belt_ink"] = [(_stab(s, off), col_, a_) for s, col_, a_ in p.get("belt_ink", [])]
        bx, by, deg, size = p["buckle"][:4]
        q["buckle"] = np.array([bx - off[0], by - off[1], deg, size], float)
        q["buckle_a"] = p.get("buckle_a", 1.0)
        q["buckle_sq"] = p.get("buckle_sq", 1.0)
        q["buckle_kind"] = p.get("buckle_kind", "clover")
        q["buckle_tone"] = p.get("buckle_tone", "#c4c4bc")
        q["over"] = [(path(_stab(s, off)), _grad(t_, off)) for s, t_ in p.get("over", [])]
        out[d] = q
    return out


def span(KEYS, u):
    """Typed drawings around u and the fraction between them."""
    if u <= KEYS[0]:
        return KEYS[0], KEYS[0], 0.0
    for a, b in zip(KEYS[:-1], KEYS[1:]):
        if u <= b:
            return (a, a, 0.0) if u <= a else (a, b, (u - a) / float(b - a))
    return KEYS[-1], KEYS[-1], 0.0


# ------------------------------------------------------------------------------------------------ drawing
def _tone(c, shape, g, a=1.0, blur=SOFT):
    if a <= 0.004:
        return
    if g[0] == "flat":
        fill(c, shape, g[1], a=a if a < 1.0 else None, blur=blur)
    else:
        fill(c, shape, shader=g[1], a=a if a < 1.0 else None, blur=blur)


def _strokes(c, items, k=1.0):
    for s, col_, a_ in items:
        taper(c, s, color=col_, a=a_ * k)


def _cloth(c, P, body, legl):
    """The trousers of one drawing inside the (possibly in-between) outlines."""
    first, second = ((legl, P["base_l"]), (body, P["base"]))
    if P["front"] == "l":
        first, second = second, first
    _tone(c, first[0], first[1])
    _tone(c, second[0], second[1])
    for shp, g, a, gr in P["lit"]:
        _tone(c, shp, g, a)
        bx0, by0, bx1, by1 = bbox(shp)
        if bx1 - bx0 > 90 and a > 0.5:
            with clip(c, shp):
                c.drawRect(skia.Rect.MakeLTRB(bx0, by0, bx1, by1),
                           paint(shader=lin((bx0, 0), (bx0 + 0.6 * (bx1 - bx0), 0), ["#1f3a3030", "#1f3a3000"])))
        if gr > 0:              # a lit band typed a little thin: the same tone, grown by gr px all round
            if g[0] == "flat":
                stroke(c, shp, g[1], 2.0 * gr, a=a if a < 1.0 else None, closed=True, join="miter", blur=SOFT)
            else:
                stroke(c, shp, "#000", 2.0 * gr, a=a if a < 1.0 else None, closed=True, join="miter", blur=SOFT,
                       shader=g[1])
    for shp, g, a in P["fold"]:
        _tone(c, shp, g, a)
    _strokes(c, P["ink"])


def _buckle(c, bx, by, deg, size, a=1.0, sq=1.0, kind="clover", silver="#c4c4bc"):
    """Silver clover buckle: four open loops round a small centre, turned with the belt; a dark rim under the
    silver so it reads on the red.  size = its full width in px; sq squashes it across the belt (seen from below).
    kind 'ring': the buckle seen nearly edge-on (drawings 0..3): one oval loop and the tip of a second."""
    if a <= 0.01 or size < 3:
        return
    s = size / 60.0
    rim = "#3a2e30"
    with layer(c, a=a, bounds=(bx - size, by - size, bx + size, by + size)):
        with xf(c, bx, by, s=s, rot=deg, about=(0, 0)):
            with xf(c, 0, 0, sx=1.0, sy=sq, about=(0, 0)):
                if kind == "ring":
                    loops = [ellipse(2, -3, 22, 17, 0), ellipse(-20, 19, 9, 7, 30)]
                    for lp in loops:
                        stroke(c, lp, rim, 12.5, closed=True)
                    for lp in loops:
                        stroke(c, lp, silver, 7.0, closed=True)
                    stroke(c, "-12,-17 2,-21 16,-17", mix(silver, "#f4f4ee", 0.55), 2.4)
                    return
                loops = [ellipse(ax, ay, 12.5, 11.5, rot) for ax, ay, rot in
                         ((-15, -13, -40), (15, -13, 40), (-15, 13, 40), (15, 13, -40))]
                for lp in loops:
                    stroke(c, lp, rim, 10.5, closed=True)
                fill(c, circle(0, 0, 9), rim)
                for lp in loops:
                    stroke(c, lp, silver, 6.4, closed=True)
                fill(c, circle(0, 0, 6.0), silver)
                # glints on the upper loops
                hi = mix(silver, "#f4f4ee", 0.55)
                stroke(c, "-23,-20 -15,-24 -7,-21", hi, 2.2)
                stroke(c, "7,-21 15,-24 23,-20", hi, 2.2)


def _top(c, P, k=1.0):
    """Shirt pieces, hands and their fold strokes of one drawing (they hang over the trousers and the belt)."""
    for shp, g in P["shade"]:
        _tone(c, shp, g, k)
    for shp, g in P["hand"]:
        _tone(c, shp, g, k)
    for shp, g in P["shirt"]:
        _tone(c, shp, g, k)
    for shp, g in P["over"]:
        _tone(c, shp, g, k)
    _strokes(c, P["shirt_ink"], k)


def figure(c, POSE, KEYS, u):
    """Draw the figure of drawing parameter u; returns its outline (both legs) for the fog and the light wrap."""
    ka, kb, t = span(KEYS, u)
    A, B = POSE[ka], POSE[kb]
    if t > 0:
        body, legl = path(tween(A["sil"], B["sil"], t)), path(tween(A["legl"], B["legl"], t))
    else:
        body, legl = path(A["sil"]), path(A["legl"])
    sil = union(body, legl)
    x0, y0, x1, y1 = bbox(sil)
    bounds = (x0 - 10, y0 - 10, x1 + 10, min(y1 + 10, 1180))
    hb = (x0 - 110, y0 - 110, x1 + 110, 640)
    with layer(c, bounds=hb):
        hp = paint(HALO, a=0.62, blur=26)
        hp.setStyle(skia.Paint.kStrokeAndFill_Style)        # the outline grown by 20 px, one soft mask
        hp.setStrokeWidth(40)
        hp.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(sil, hp)
        c.drawPaint(paint(shader=lin((0, 400), (0, 620), ["#ffffffff", "#ffffff00"]), blend="dstin"))
    with clip(c, sil):                      # everything inside stays inside the outline
        if t > 0:
            with layer(c, bounds=bounds):
                with layer(c, a=1.0 - t, bounds=bounds):
                    _cloth(c, A, body, legl)
                with layer(c, a=t, blend="add", bounds=bounds):
                    _cloth(c, B, body, legl)
        else:
            _cloth(c, A, body, legl)
    # belt and buckle move with the hips: tweened
    belt = tween(A["belt"], B["belt"], t) if t > 0 else A["belt"]
    if t > 0:
        with layer(c, bounds=bounds):
            with layer(c, a=1.0 - t, bounds=bounds):
                _tone(c, path(belt), A["belt_tone"])
            with layer(c, a=t, blend="add", bounds=bounds):
                _tone(c, path(belt), B["belt_tone"])
    else:
        _tone(c, path(belt), A["belt_tone"])
    _strokes(c, A["belt_ink"], 1.0 - t)
    if t > 0:
        _strokes(c, B["belt_ink"], t)
    bk = [float(v) for v in A["buckle"] + (B["buckle"] - A["buckle"]) * t]
    ba, bsq = lerp(A["buckle_a"], B["buckle_a"], t), lerp(A["buckle_sq"], B["buckle_sq"], t)
    if t > 0 and A["buckle_kind"] != B["buckle_kind"]:
        _buckle(c, *bk, a=ba * (1.0 - t), sq=bsq, kind=A["buckle_kind"], silver=A["buckle_tone"])
        _buckle(c, *bk, a=ba * t, sq=bsq, kind=B["buckle_kind"], silver=B["buckle_tone"])
    else:
        _buckle(c, *bk, a=ba, sq=bsq, kind=A["buckle_kind"], silver=mix(A["buckle_tone"], B["buckle_tone"], t))
    # shirt tails, hands
    if t > 0:
        tb = (x0 - 260, -60, x1 + 260, 340)        # the shirt pieces live in the top band of the frame
        with layer(c, bounds=tb):
            with layer(c, a=1.0 - t, bounds=tb):
                _top(c, A)
            with layer(c, a=t, blend="add", bounds=tb):
                _top(c, B)
    else:
        _top(c, A)
    return sil


PUFF0_A = 0.65      # the pale puff of the old fog between the legs on the first drawing (was 0.8: too pale)
WRAP_A = 0.38       # light wrap round the figure's right edge (was 0.6: read as a white outline)

_DT = [(150.0, "#575750"), (500.0, "#7f8178"), (800.0, "#a6b29a"), (1300.0, "#bfd1b2")]


def _rgb_of(hexcol):
    s = hexcol.lstrip("#")
    return int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16), 255


def _dust_tone(x):
    if x <= _DT[0][0]:
        return _DT[0][1]
    for (x0, c0), (x1, c1) in zip(_DT[:-1], _DT[1:]):
        if x <= x1:
            return mix(c0, c1, (x - x0) / (x1 - x0))
    return _DT[-1][1]


def _lump(c, x, y, r, a, lift=0.22, shade=0.30):
    """One billow: darker under side, paler top."""
    tone = _dust_tone(x)
    tone = mix(tone, "#a6b29a", 0.55 * clamp((y - 650.0) / 400.0))
    dark = mix(tone, "#2c2c26", shade)
    pale = mix(tone, "#d9decb", lift)
    c.drawCircle(x + 0.10 * r, y + 0.34 * r, 0.92 * r,
                 paint(shader=rad((x + 0.10 * r, y + 0.34 * r), 0.92 * r,
                                  [col(dark, 0.55 * a), col(dark, 0.30 * a), col(dark, 0.0)], [0, 0.55, 1.0])))
    c.drawCircle(x - 0.12 * r, y - 0.16 * r, r,
                 paint(shader=rad((x - 0.12 * r, y - 0.16 * r), r,
                                  [col(pale, a), col(tone, 0.72 * a), col(tone, 0.0)], [0, 0.5, 1.0])))


def _top_at(tops, x):
    """Top line of the bank (s32_legs.FOG gives it at x = 120 / 400 / 650)."""
    yl, ym, yr = [float(v) for v in tops]
    if x <= 120:
        return yl
    if x <= 400:
        return yl + (ym - yl) * (x - 120) / 280.0
    if x <= 650:
        return ym + (yr - ym) * (x - 400) / 250.0
    return yr


def _row(c, key, u, tops, n, x0, x1, dy0, dy1, r0, r1, a, lift, shade, thin=None):
    """A row of lumps hanging dy0..dy1 below the bank's top line; they boil with the drawing parameter u.
    thin = (xa, xb): the lumps fade out between these x (towards the lit panel)."""
    for i in range(n):
        rg = rng_for("s32 dust", key, i)
        bx = x0 + (x1 - x0) * (i + rg.uniform(0.1, 0.9)) / n
        dy = rg.uniform(dy0, dy1)
        r = rg.uniform(r0, r1)
        ph = rg.uniform(0, 6.283)
        aa = a * rg.uniform(0.75, 1.0)
        x = bx - 9.0 * u + 14.0 * math.sin(0.9 * u + ph)
        y = _top_at(tops, x) + dy + 12.0 * math.sin(1.3 * u + 1.7 * ph)
        rr = r * (1.0 + 0.10 * math.sin(1.7 * u + ph))
        if thin is not None:
            aa *= 0.25 + 0.75 * clamp((thin[1] - x) / float(thin[1] - thin[0]))
        _lump(c, x, y, rr, aa, lift, shade)


def dust_back(c, u, tops, dens):
    """Billows of the bank behind the legs."""
    with layer(c, a=min(1.0, 0.55 + 0.45 * dens)):
        _row(c, "deep", u, tops, 7, -150, 1500, 250, 420, 190, 280, 0.36, 0.16, 0.22)
        _row(c, "mid", u, tops, 9, -120, 1450, 110, 250, 130, 200, 0.50, 0.20, 0.20)
        _row(c, "top", u, tops, 6, -100, 1400, 40, 190, 130, 240, 0.34, 0.24, 0.18)
        # long wisps lying across the bank
        for i in range(5):
            rg = rng_for("s32 wisp", i)
            x = rg.uniform(0, 1150) - 12.0 * u + 20.0 * math.sin(0.8 * u + i)
            y = _top_at(tops, x) + rg.uniform(60, 420) + 8.0 * math.sin(1.1 * u + 2.0 * i)
            rx, ry = rg.uniform(260, 460), rg.uniform(22, 44)
            tone = mix(_dust_tone(x), "#d9decb", 0.30)
            with xf(c, x, y, sx=1.0, sy=ry / rx, about=(0, 0)):
                c.drawCircle(0, 0, rx, paint(shader=rad((0, 0), rx, [col(tone, 0.30), col(tone, 0.16), col(tone, 0.0)],
                                                        [0, 0.55, 1.0])))
        hz = pulse(u, 3.2, 4.0, 11.5, 12.0)
        if hz > 0.01:
            tone = _dust_tone(850)
            with xf(c, 850, 470, sx=1.0, sy=0.28, about=(0, 0)):
                c.drawCircle(0, 0, 430, paint(shader=rad((0, 0), 430, [col(tone, 0.34 * hz), col(tone, 0.2 * hz),
                                                                       col(tone, 0.0)], [0, 0.55, 1.0])))
        # the bank thins out towards the lit panel at the right
        c.drawPaint(paint(shader=lin((1150, 0), (1500, 0), ["#ffffffff", "#ffffff00"]), blend="dstin"))


def dust_front(c, sil, u, tops, dens, front):
    """Dust in front of the shins: a floor haze the feet sink into and billows low in the frame.  Drawn straight
    on the frame without layers (a full-frame layer costs more than the lumps); sil is not used."""
    k = clamp((front - 0.3) / 0.7)
    if k <= 0.01:
        return
    # floor haze: the dust's tones left to right (thinning out towards the lit panel) times an opacity that is
    # nothing at y 770 and most of it at the frame bottom; two gradients multiplied in one shader
    r_, g_, b_, _a = _rgb_of(_DT[3][1])
    tone_sh = lin((150, 0), (1560, 0), [_DT[0][1], _DT[1][1], _DT[2][1], _DT[3][1], (r_, g_, b_, 64)],
                  [0.0, 0.248, 0.461, 0.816, 1.0])
    alpha_sh = lin((0, 770), (0, 1090), ["#ffffff00", "#ffffff5c", "#ffffffc0"], [0, 0.5, 1.0])
    c.drawRect(skia.Rect.MakeLTRB(-200, 770, 2120, 1300),
               paint(shader=skia.Shaders.Blend(skia.BlendMode.kDstIn, tone_sh, alpha_sh), a=k))
    _row(c, "front", u, (860, 860, 860), 8, -150, 1500, 40, 190, 130, 210, 0.30 * k, 0.22, 0.22, thin=(1200, 1560))
    _row(c, "feet", u, (980, 980, 980), 6, -100, 1450, 0, 90, 150, 230, 0.34 * k, 0.18, 0.18, thin=(1200, 1560))
