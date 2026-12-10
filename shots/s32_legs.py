"""Shot 32 (frames 3328..3384): low angle on legs in teal trousers walking past the camera in a dark corridor, a ceiling beam and bright lines top left, a lit wall panel at the right, billowing grey-green dust. The figure: twelve 3383 (s32_legs_poses2.py, drawn by s32_legs_fig2.py)."""
import math

from dn import *
import numpy as np
import skia

NEW_FIGURE = True
if NEW_FIGURE:
    from .s32_legs_poses2 import POSES
    from .s32_legs_folds2 import FOLDS, FOLD_TONE, FOLD_A, LIT_A
    from . import s32_legs_fig2 as FIG2
else:
    from .s32_legs_poses import POSES
    from .s32_legs_folds import FOLDS, FOLD_TONE, FOLD_A, LIT_A


SHAKE = {
    3328: (0.0, 0.0), 3329: (-0.4, 0.0), 3330: (-2.3, -0.1), 3331: (-4.2, -0.6), 3332: (-7.5, -1.3),
    3333: (-12.2, -1.9), 3334: (-14.3, -1.8), 3335: (-18.7, -1.2), 3336: (-23.5, 1.6), 3337: (-27.0, 4.1),
    3338: (-32.0, 9.7), 3339: (-33.1, 12.0), 3340: (-35.4, 16.5), 3341: (-30.3, 21.3), 3342: (-24.3, 23.8),
    3343: (-13.3, 28.4), 3344: (-12.0, 28.2), 3345: (-9.4, 27.9), 3346: (-7.5, 26.6), 3347: (-4.6, 26.0),
    3348: (-1.3, 24.1), 3349: (1.2, 23.4), 3350: (2.2, 21.3), 3351: (1.9, 19.5), 3352: (0.5, 18.6),
    3353: (1.9, 17.4), 3354: (-0.6, 15.8), 3355: (-4.2, 12.4), 3356: (-6.8, 10.0), 3357: (-9.0, 8.6),
    3358: (-12.8, 6.4), 3359: (-15.8, 6.3), 3360: (-22.4, 6.0), 3361: (-27.7, 5.9), 3362: (-29.4, 6.1),
    3363: (-34.0, 6.3), 3364: (-33.7, 7.7), 3365: (-33.2, 10.4), 3366: (-31.4, 12.6), 3367: (-30.2, 13.6),
    3368: (-28.2, 15.6), 3369: (-25.7, 14.6), 3370: (-17.8, 12.9), 3371: (-13.1, 10.7), 3372: (-11.4, 9.5),
    3373: (-8.7, 6.6), 3374: (-8.0, 4.9), 3375: (-5.0, 1.5), 3376: (-4.2, -2.0), 3377: (-3.9, -3.7),
    3378: (-1.4, -6.5), 3379: (-2.0, -8.3), 3380: (-3.0, -12.0), 3381: (-3.6, -13.8), 3382: (-8.8, -14.1),
    3383: (-14.4, -14.4), 3384: (-14.4, -14.4),
}
_SH = Track([(k, v) for k, v in sorted(SHAKE.items())])


def shake(f):
    v = _SH(f)
    return float(v[0]), float(v[1])


def timeline(f):
    """Frame -> drawing parameter u (0..11): each drawing is held 3 frames, then 2 in-between frames."""
    n = min(max(f - 3328.0, 0.0), 56.0)
    d = int(n // 5)
    off = n - d * 5
    if off <= 2.0:
        t = 0.0
    elif off <= 3.0:
        t = 0.25 * (off - 2.0)
    elif off <= 4.0:
        t = 0.25 + 0.27 * (off - 3.0)
    else:
        t = 0.52 + 0.48 * (off - 4.0)
    return min(d + t, 11.0)


# ---------------------------------------------------------------------------------------- poses -> stabilised
def _stab(spec, off):
    P, C, E = pts(spec)
    return P - np.array(off, float), C, E


def _prep(p, d):
    off = SHAKE[p["frame"]]
    q = dict(frame=p["frame"], sil=_stab(p["sil"], off), belt=_stab(p["belt"], off))
    for g in ("lit", "dark", "shirt", "shade"):
        q[g] = {n: _stab(s, off) for n, s in p.get(g, {}).items()}
    q["ink"] = [_stab(s, off) for s in p.get("ink", [])]
    q["alpha"] = dict(p.get("alpha", {}))
    q["alpha"].update(LIT_A.get(d, {}))
    q["alpha"].update(FOLD_A[d])
    q["fold"] = {n: _stab(s, off) for n, s in FOLDS[d].items()}
    bx, by, deg, size = p["buckle"]
    q["buckle"] = np.array([bx - off[0], by - off[1], deg, size], float)
    return q


KEYS = sorted(POSES)
if NEW_FIGURE:
    POSE = FIG2.prep(POSES, FOLDS, FOLD_TONE, FOLD_A, LIT_A, SHAKE)
else:
    POSE = {d: _prep(POSES[d], d) for d in KEYS}


def _span(u):
    """Typed drawings around u and the fraction between them."""
    if u <= KEYS[0]:
        return KEYS[0], KEYS[0], 0.0
    for a, b in zip(KEYS[:-1], KEYS[1:]):
        if u <= b:
            return a, b, (u - a) / float(b - a)
    return KEYS[-1], KEYS[-1], 0.0


def _shapes(A, B, t, group, fa=None, fb=None):
    """[(shape, opacity)] of a group for the in-between of poses A and B: shared names tween, the others fade
    (fa / fb: opacity of shapes only A / only B has; they live for one drawing step next to their own key)."""
    ga, gb = A[group], B[group]
    aa, ab = A["alpha"], B["alpha"]
    if t <= 0.0:
        return [(s, aa.get(n, 1.0)) for n, s in ga.items()]
    fa = 1.0 - t if fa is None else fa
    fb = t if fb is None else fb
    out = []
    for n in list(ga) + [n for n in gb if n not in ga]:
        a, b = ga.get(n), gb.get(n)
        if a is not None and b is not None and len(a[0]) == len(b[0]):
            out.append((tween(a, b, t), lerp(aa.get(n, 1.0), ab.get(n, 1.0), t)))
        else:
            if a is not None and fa > 0:
                out.append((a, fa * aa.get(n, 1.0)))
            if b is not None and fb > 0:
                out.append((b, fb * ab.get(n, 1.0)))
    return out


# ---------------------------------------------------------------------------------------- figure
JEANS_SH = "#375748"
JEANS_DK = "#1f352c"
BELT = "#b0626c"
SHIRT = "#d9dccb"
SHIRT_SH = "#7c8377"


def _buckle(c, bx, by, deg, size):
    """Clover buckle: four small rings round a centre, turned with the belt."""
    s = size / 37.0
    with xf(c, bx, by, s=s, rot=deg, about=(0, 0)):
        for ax, ay in ((-11, -9), (11, -9), (-11, 9), (11, 9)):
            stroke(c, ellipse(ax, ay, 9, 8), "#d9d6cf", 4.5, closed=True, blur=0.8)
        fill(c, circle(0, 0, 5), "#d9d6cf", blur=0.8)


SH_FOG = lin((560, 0), (1250, 0), ["#627060", "#738471", "#84978a", "#8ea596"], [0, 0.4, 0.75, 1.0])
LIT_FOG = lin((650, 0), (1400, 0), ["#7a8b7a", "#98ac98", "#b4c9b6", "#c6decd"], [0, 0.35, 0.68, 1.0])


def _sink(c, shader, top, a, bounds, blend=None):
    """Lay the in-fog tone over what is drawn so far: nothing above the bank's top, nearly all of it by the floor."""
    with layer(c, a=a, blend=blend, bounds=bounds):
        c.drawPaint(paint(shader=shader))
        c.drawPaint(paint(shader=lin((0, top - 70), (0, top + 290), ["#ffffff00", "#ffffff70", "#ffffffe6"], [0, 0.4, 1.0]),
                          blend="dstin"))


def figure(c, u, top=520.0, front=1.0):
    if NEW_FIGURE:
        return FIG2.figure(c, POSE, KEYS, u)
    ka, kb, t = _span(u)
    A, B = POSE[ka], POSE[kb]
    fa, fb = clamp(1.0 - (u - ka)), clamp(1.0 - (kb - u))      # shapes of one key only: gone one drawing away
    sil = path(tween(A["sil"], B["sil"], t) if t > 0 else A["sil"])
    x0, y0, x1, y1 = bbox(sil)
    fill(c, sil, shader=lin((0, 120), (0, 600), ["#4d7061", "#557162", "#648071", "#6e8474"], [0, 0.44, 0.69, 1.0]), blur=2.0)
    bb = (x0 - 12, max(y0, top - 80) - 12, x1 + 12, 1170)
    with clip(c, sil):
        _sink(c, SH_FOG, top, front, bb)
        # the soft folds (s32_legs_folds.py): full strength above the fog bank, thinning out inside it
        with layer(c, bounds=(x0 - 12, y0 - 12, x1 + 12, 1170)):
            for n in ("F4", "F3", "F2", "F1"):
                fa_, fb_ = A["fold"][n], B["fold"][n]
                fold = tween(fa_, fb_, t) if t > 0 else fa_
                fill(c, path(fold), FOLD_TONE[n], a=lerp(A["alpha"][n], B["alpha"][n], t), blur=6)
            c.drawPaint(paint(shader=lin((0, top + 60), (0, top + 400), ["#ffffffff", "#ffffff38"]), blend="dstin"))
        with layer(c, bounds=(x0 - 12, y0 - 12, x1 + 12, 1170)):
            # lit cloth: #8bb29d (thigh of 3358), #9ec7b2 (thigh of 3383), #b5d7c7 (towards the panel, 3368)
            lit_sh = lin((x0, 0), (x1, 0), ["#7fa594", "#8bb29d", "#9ec7b2", "#b5d7c7"], [0, 0.45, 0.8, 1.0])
            for s, a in _shapes(A, B, t, "lit", fa, fb):
                if a > 0.01:
                    fill(c, path(s), shader=lit_sh, a=a, blur=3.2)
            _sink(c, LIT_FOG, top, front, bb, blend="srcatop")
        for P, a in ((A, fa if t > 0 else 1.0), (B, fb if t > 0 else 0.0)):
            if a > 0.01:
                for s in P["ink"]:
                    taper(c, s, color="#334a3c", a=a * 0.8, blur=1.6)
    # belt and buckle
    belt = tween(A["belt"], B["belt"], t) if t > 0 else A["belt"]
    fill(c, poly(belt[0]), BELT, blur=1.5)
    bk = A["buckle"] + (B["buckle"] - A["buckle"]) * t
    _buckle(c, *[float(v) for v in bk])
    # shirt pieces hang over the jeans and the belt
    for s, a in _shapes(A, B, t, "shade", fa, fb):
        fill(c, path(s), SHIRT_SH, a=a, blur=3)
    for s, a in _shapes(A, B, t, "shirt", fa, fb):
        fill(c, path(s), SHIRT, a=a, blur=2.5)
    return sil


# ---------------------------------------------------------------------------------------- background
BEAM = path("548,-100! 413,-6 243,109 133,184 60,225! 90,245! 213,164 343,109 513,-6 648,-100!")
BEAM_CORE = path("470,-30! 400,18 290,92 215,142! 240,150! 330,100 440,28 520,-30!")
LINE1 = "-60,48,9 13,66,8 263,129,7 513,209,4.5 713,294,2 760,312,0"
LINE2 = "-60,238,5 13,256,5 213,304,4.5 383,344,2 420,352,0"
LINE2B = "-60,248,3 13,264,3 313,339,2.5 480,372,0"
LINE3 = "560,-30,2 603,-6,3 713,39,3 800,78,0"
# lit wall panel at the right
WALL_BAND = path("1245,468! 1960,292! 1960,382! 1352,512! 1245,505!")
WALL_LINE = "1318,491,0 1340,486,3.5 1600,424,3.5 1960,338,3"
FRAME_V = path("1245,468! 1352,512! 1352,1100! 1245,1100!")
PANEL = path("1352,512! 1960,382! 1960,1120! 1352,1120!")


PANEL_SH = lin((1352, 512), (1900, 1000), ["#9fbea3", "#b4d2ae", "#e6f3ca", "#f3f7db"],
                [0.11, 0.35, 0.65, 0.97])


def background(c):
    # dark wall, a little lifted towards the middle of the frame
    c.drawPaint(paint(shader=lin((0, 0), (700, 0), ["#12100d", "#16150f", "#23221c"], [0, 0.3, 1.0])))
    # dark green haze of the far wall, upper right
    with layer(c):
        c.drawPaint(paint(shader=lin((1500, -150), (1580, 430), ["#1f2a20", "#29382a", "#3a5b43", "#44674b", "#4c6f52"],
                                     [0, 0.43, 0.69, 0.85, 1.0])))
        c.drawPaint(paint(shader=lin((760, 0), (1250, 0), ["#ffffff00", "#ffffffff"]), blend="dstin"))
    # ceiling beam and the bright lines, top left
    fill(c, BEAM, shader=lin((60, 235), (560, -60), ["#2a3829", "#465f47", "#587658", "#557155", "#4a5f4c"],
                             [0, 0.3, 0.55, 0.8, 1.0]), a=0.8, blur=10)
    fill(c, BEAM_CORE, "#6c9070", a=0.4, blur=12)
    taper(c, LINE3, color="#3a3b37", blur=1.5)
    taper(c, LINE2B, color="#2c2e29", blur=1.5)
    taper(c, LINE2, color="#3d403a", blur=1.5)
    taper(c, LINE1, shader=lin((0, 0), (720, 0), ["#b4bfb0", "#8f9c8c", "#5f6a5e", "#2c2e2b"], [0, 0.35, 0.7, 1.0]),
          blur=1.6)
    # lit panel: light pours in from the lower right
    fill(c, PANEL, shader=PANEL_SH, blur=5)
    fill(c, FRAME_V, shader=lin((0, 470), (0, 1000), ["#9dbfa8", "#9bbda8", "#b4cbb2", "#c4d4b8"], [0, 0.3, 0.7, 1.0]),
         blur=8)
    fill(c, WALL_BAND, shader=lin((1245, 480), (1960, 330), ["#a3c1a9", "#8fb38b", "#9ab990", "#b4d0a8"],
                                  [0, 0.35, 0.75, 1.0]), blur=3)
    taper(c, WALL_LINE, color="#5d8660", blur=1.5)
    # green glow hanging above the wall edge
    with glow_layer(c, 40, a=0.4):
        fill(c, path("1245,440! 1960,265! 1960,330! 1245,500!"), "#5c8a62")
    # faint upright streak on the far wall
    taper(c, "288,636,0 290,660,4 291,700,4 290,744,0", color="#8d9486", a=0.3, blur=2)


# ---------------------------------------------------------------------------------------- fog
# per drawing: top of the lower fog bank at x = 120 / 400 / 650 (stabilised y), its density, veil bands (y0, y1,
# opacity), and how much of the bank lies in front of the legs
FOG = {
    0: ((880, 900, 760), 0.62, (), 0.5),
    1: ((560, 540, 520), 0.62, ((95, 1200, 0.60),), 0.8),
    2: ((500, 500, 500), 0.70, ((40, 285, 0.74),), 1.0),
    3: ((560, 540, 500), 0.70, ((322, 1200, 0.42),), 1.0),
    4: ((520, 518, 500), 0.76, (), 1.0),
    5: ((585, 555, 512), 0.82, (), 1.0),
    6: ((514, 514, 512), 0.95, (), 1.0),
    7: ((594, 546, 522), 0.92, (), 1.0),
    8: ((560, 540, 510), 0.92, ((336, 1200, 0.42),), 1.0),
    9: ((594, 574, 530), 0.86, (), 1.0),
    10: ((560, 540, 510), 0.86, ((348, 1200, 0.42),), 1.0),
    11: ((514, 512, 502), 0.86, (), 1.0),
}
FOG_SH = lin((0, 0), (1500, 0), ["#7e8272", "#8f9585", "#a0aa98", "#aabca8", "#b4ccb400"], [0, 0.3, 0.55, 0.82, 1.0])
# the pale puff that hangs between the legs on the first drawing (it is gone under the veil of drawing 1)
PUFF0 = path("640,300 760,250 900,270 1010,420 1080,640 1100,900 1060,1150! 520,1150! 500,900 560,640 600,440")


def _lumps(u, seed, a0=0.55):
    """Soft cloud texture as an opacity mask (drawn with dstin): drifts a little with every drawing."""
    sh = noise(0.0016, 0.0032, 2, seed, color="#ffffff", gain=1.15, bias=a0 - 0.5 + 0.2)
    return sh.makeWithLocalMatrix(skia.Matrix.Translate(-46.0 * u, 9.0 * math.sin(u * 1.7)))


def _fog_bank(c, tops, dens, u):
    yl, ym, yr = tops
    p = path("-150,%.1f 120,%.1f 400,%.1f 650,%.1f 900,%.1f 1250,%.1f 1700,%.1f! 1700,1300! -150,1300!"
             % (yl, yl, ym, yr, yr - 6, yr + 10, yr + 10))
    with layer(c, a=dens):
        fill(c, p, shader=FOG_SH, blur=30)
        # thin at its top edge, dense towards the floor
        top = min(yl, ym, yr)
        c.drawPaint(paint(shader=lin((0, top - 30), (0, top + 330), ["#ffffff59", "#ffffffff"]), blend="dstin"))
        c.drawPaint(paint(shader=_lumps(u, 3.0, 0.72), blend="dstin"))


def _veil(c, band, a=1.0):
    y0, y1, va = band
    with layer(c, a=va * a):
        fill(c, rect(-150, y0, 1500, y1 - y0), "#7b8070", blur=30)
        c.drawPaint(paint(shader=lin((1000, 0), (1330, 0), ["#ffffffff", "#ffffff00"]), blend="dstin"))


def _fog_state(u):
    d0 = int(math.floor(u))
    d1 = min(d0 + 1, 11)
    t = u - d0
    ta, tb = np.array(FOG[d0][0], float), np.array(FOG[d1][0], float)
    return d0, d1, t, ta + (tb - ta) * t, lerp(FOG[d0][1], FOG[d1][1], t), lerp(FOG[d0][3], FOG[d1][3], t)


def fog_back(c, u):
    d0, d1, t, tops, dens, front = _fog_state(u)
    for band in FOG[d0][2]:
        _veil(c, band, 1.0 - t)
    if t > 0:
        for band in FOG[d1][2]:
            _veil(c, band, t)
    if u < 1.0:
        with layer(c, a=(FIG2.PUFF0_A if NEW_FIGURE else 0.8) * (1.0 - u)):
            fill(c, PUFF0, shader=lin((560, 0), (1080, 0), ["#878c7d", "#a3ab9c", "#b9c8b6"]), blur=38)
            c.drawPaint(paint(shader=_lumps(u, 9.0, 0.8), blend="dstin"))
    _fog_bank(c, tops, dens, u)
    if NEW_FIGURE:
        FIG2.dust_back(c, u, tops, dens)
    # the bank thickens towards the floor, most in the middle of the frame
    with layer(c):
        c.drawPaint(paint(shader=lin((0, 760), (0, 1080), ["#c4d0b600", "#c4d0b63a"])))
        c.drawPaint(paint(shader=lin((0, 0), (520, 0), ["#ffffff30", "#ffffffff"]), blend="dstin"))
    # bright haze where the fog catches the light of the panel
    c.drawPaint(paint(shader=rad((1330, 1010), 520, ["#d0dcc070", "#c8d8ba50", "#c4d8ba22", "#c4d8ba00"], [0, 0.4, 0.75, 1.0])))


def fog_front(c, sil, u):
    """Wisps of the bank drifting in front of the legs, and the haze that lifts the shadows of the near leg."""
    d0, d1, t, tops, dens, front = _fog_state(u)
    if NEW_FIGURE:
        return FIG2.dust_front(c, sil, u, tops, dens, front)
    x0, y0, x1, y1 = bbox(sil)
    with clip(c, sil):
        with layer(c, a=0.3 * front, bounds=(x0 - 12, float(tops[2]) - 12, x1 + 12, 1170)):
            c.drawPaint(paint(shader=FOG_SH))
            c.drawPaint(paint(shader=lin((0, float(tops[2])), (0, 1080), ["#ffffff00", "#ffffffff"]), blend="dstin"))
            c.drawPaint(paint(shader=_lumps(u, 5.0, 0.45), blend="dstin"))
        c.drawPaint(paint(shader=lin((lerp(x0, x1, 0.45), 0), (x1, 0), ["#bcd4c200", "#bcd4c230"])))
        # the fog veils the feet: the bank's own tone over the legs, from nothing at y 800 to most of it at the floor
        # (not on the first drawing: the bank has not reached the legs there, the rear leg stays dark to the floor)
        with layer(c, a=0.85 * clamp((front - 0.5) * 2.0), bounds=(x0 - 12, 780, x1 + 12, 1170)):
            c.drawPaint(paint(shader=FOG_SH))
            c.drawPaint(paint(shader=lin((0, 800), (0, 1090), ["#ffffff00", "#ffffffcc"]), blend="dstin"))


def light_wrap(c, sil, u):
    """Light from the panel spilling round the figure's right edge."""
    x0, y0, x1, y1 = bbox(sil)
    xm = lerp(x0, x1, 0.62)
    with layer(c, a=FIG2.WRAP_A if NEW_FIGURE else 0.6, blend="screen", blur=24, bounds=(xm - 90, y0 - 80, x1 + 90, 1180)):
        with clip(c, sil):
            stroke(c, sil, "#bfe0cc", 34, closed=True)
            fill(c, rect(-200, -200, xm + 200, 1600), "#000")


# ---------------------------------------------------------------------------------------- dust
def _specks_of(c, d, a):
    rg = rng_for("s32 specks", d)
    for i in range(int(rg.randint(5, 10))):
        x = rg.uniform(80, 1880)
        y = rg.uniform(330, 1000)
        L = rg.uniform(7, 24)
        ang = rg.uniform(-1.4, 1.4)
        w = rg.uniform(3.0, 7.5)
        dx, dy = math.cos(ang) * L, math.sin(ang) * L
        bend = rg.uniform(-0.35, 0.35) * L
        taper(c, [(x, y), (x + dx * 0.5 - dy / L * bend, y + dy * 0.5 + dx / L * bend), (x + dx, y + dy)], w, "#2b3026",
              a=a * rg.uniform(0.35, 0.75), w0=0.3, w1=0.2, peak=rg.uniform(0.3, 0.7), blur=1.3)


def specks(c, u):
    d = int(math.floor(u))
    t = u - d
    _specks_of(c, d, 1.0 - t)
    if t > 0:
        _specks_of(c, d + 1, t)


# ---------------------------------------------------------------------------------------- frame
PAD = 80            # the plates are drawn this much larger than the frame so the shake never shows their edge


def _plate(c, ctx, key, fn, res):
    """A soft, slow layer drawn once at reduced resolution (per output size) and laid in as an image."""
    def draw_fn(cv):
        cv.translate(PAD, PAD)
        fn(cv)
    img, ppa = ctx.cache(key, 1920 + 2 * PAD, 1080 + 2 * PAD, draw_fn, res=res)
    draw_image(c, img, -PAD, -PAD, 1920 + 2 * PAD, 1080 + 2 * PAD)


def draw(c, f, ctx):
    sx, sy = shake(f)
    u = timeline(f)
    c.drawPaint(paint("#12100d"))
    with xf(c, sx, sy):
        with clip(c, rect(-PAD, -PAD, 1920 + 2 * PAD, 1080 + 2 * PAD)):
            _plate(c, ctx, "s32 bg", background, 0.6)
            _plate(c, ctx, ("s32 fog", round(u, 3)), lambda cv: fog_back(cv, u), 0.3)
            fs = _fog_state(u)
            sil = figure(c, u, float(fs[3][2]), fs[5])
            fog_front(c, sil, u)
            light_wrap(c, sil, u)
            specks(c, u)


def post(rgb, f, ctx):
    return fx.soften(rgb, ctx, 1.8)
