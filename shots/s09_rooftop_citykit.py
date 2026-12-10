"""What is generated is only what repeats: the rows of windows inside a typed face (seeded, see _chunk) and small jitter. Tw(tl, tr, vp, tone, ...)      one tower: lit face, optional shaded side wall, roof boxes Tw.draw(c)                     paints it in its own space (the caller sets the canvas transform) soft_group(c, fn, res, blur)   fn's picture painted small and enlarged: the softness of the source, cheaply skyline_glow(c, sil, layers)   the yellow that hugs the roofs, laid on the SKY (a blurred picture of the towers) sky_glow(c, sil, layers)       the sunset's haze ON the towers: mixed toward one warm tone where open sky is near sky_soften(surf, sil, ...)     glare: roofs near open sky give way to a blurred copy of themselves darker band broken into bays of uneven darkness (some long dark runs, some blind bays, a few pale panels and tiny bright dots), thin paler piers run down every few bays; the side wall is a darker plain tone with faint floors. Far towers are paler with weaker windows (wa). SPEED: image shaders cost about 50 ms per face in this Skia build, flat fills of paths 0.2 .. 4 ms; so the windows are plain paths in pattern space (x in bays, y in floors), made once per (kind, bays, seed) in chunks of CH floors and drawn through the face's pin matrix; chunks outside the picture are skipped (quickReject)."""
import math

from dn import *
import numpy as np
import skia

__all__ = ["Tw", "pin4", "poly_path", "soft_group", "soft_render", "soft_put", "sky_glow", "skyline_glow", "sky_soften"]

CH = 12                           # floors per chunk of the window pattern
INK = "#1d1a15"                   # the dark of the windows (drawn with alpha, so the wall tone shows through)
PALE = "#efe7d2"                  # pale panels, piers and dots
_PAT = {}

# kind -> (chance that a window runs on into the next bay, share of blind bays, share of deep dark windows,
#          window height / floor, piers every n bays (0: none), longest run)
KINDS = {0: (0.42, 0.14, 0.34, 0.54, 4, 4),        # the common face: short uneven dashes
         1: (0.80, 0.10, 0.45, 0.58, 0, 9),        # long dark runs (balcony floors of the near towers)
         2: (0.10, 0.08, 0.25, 0.50, 2, 2),        # a fine regular grid with piers
         3: (0.95, 0.00, 0.00, 0.36, 0, 40)}       # faint floors only (side walls)


def pin4(src, dst):
    """The 2D projective transform carrying four points onto four points (a flat pattern pinned by its corners)."""
    A, b = [], []
    for (x, y), (u, v) in zip(src, dst):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y])
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y])
        b.extend([u, v])
    h = np.linalg.solve(np.array(A, float), np.array(b, float))
    return np.append(h, 1.0).reshape(3, 3)


def poly_path(P):
    p = skia.Path()
    p.moveTo(float(P[0][0]), float(P[0][1]))
    for q in P[1:]:
        p.lineTo(float(q[0]), float(q[1]))
    p.close()
    return p


def _chunk(kind, cols, seed, k):
    """Floors k*CH .. (k+1)*CH of a window pattern: (all windows, the deep dark ones, pale things), seeded."""
    key = (kind, cols, seed, k)
    if key in _PAT:
        return _PAT[key]
    run, blind, deep, thick, piers, longest = KINDS[kind]
    rg = rng_for("s09citywin", kind, cols, seed, k)
    wa_, wd, wp, ws = skia.Path(), skia.Path(), skia.Path(), skia.Path()
    # grain of the painted wall: small seeded specks (the source is soft in its shapes but grainy in its tones)
    for _ in range(int(cols * CH * 0.22)):
        x, y = rg.uniform(0, cols - 0.3), k * CH + rg.uniform(0, CH - 0.3)
        (ws if rg.rand() < 0.6 else wp).addRect(skia.Rect.MakeXYWH(x, y, rg.uniform(0.12, 0.34), rg.uniform(0.12, 0.3)))
    # weathering: a few darker streaks and patches per chunk (the painted walls are uneven, not one flat tone)
    for _ in range(1 + int(cols / 5)):
        x, y = rg.uniform(-0.5, cols), k * CH + rg.uniform(0, CH)
        if rg.rand() < 0.6:
            ws.addRect(skia.Rect.MakeXYWH(x, y, rg.uniform(0.25, 1.1), rg.uniform(3.0, 11.0)))      # a streak
        else:
            ws.addRect(skia.Rect.MakeXYWH(x, y, rg.uniform(1.5, 4.5), rg.uniform(1.0, 3.2)))       # a patch
    for r in range(k * CH, (k + 1) * CH):
        y0 = r + 0.5 - thick / 2.0 + rg.uniform(-0.05, 0.05)
        y1 = y0 + thick * rg.uniform(0.85, 1.1)
        if kind != 3 and rg.rand() < 0.07:                     # now and then a whole floor is one dark band
            wa_.addRect(skia.Rect.MakeLTRB(0.05, y0, cols - 0.05, y1))
            wd.addRect(skia.Rect.MakeLTRB(0.05, y0, cols - 0.05, y1))
            continue
        b = 0
        while b < cols:
            n = 1
            while b + n < cols and n < longest and rg.rand() < run:
                n += 1
            u = rg.rand()
            x0, x1 = b + rg.uniform(0.05, 0.16), b + n - rg.uniform(0.05, 0.16)
            if u < blind:
                if n == 1 and rg.rand() < 0.3:
                    wp.addRect(skia.Rect.MakeLTRB(x0, y0 + 0.05, x1, y1 - 0.05))
            else:
                wa_.addRect(skia.Rect.MakeLTRB(x0, y0, x1, y1))
                if u > 1.0 - deep:
                    wd.addRect(skia.Rect.MakeLTRB(x0, y0, x1, y1))
            b += n
        if kind != 3 and rg.rand() < 0.16:                     # a tiny bright dot
            x = rg.uniform(0.0, max(0.1, cols - 0.5))
            wp.addRect(skia.Rect.MakeXYWH(x, y0 + 0.08, rg.uniform(0.2, 0.45), thick * 0.6))
    if piers:
        for b in range(piers - (seed % piers), cols, piers):
            if 0 < b < cols:
                wp.addRect(skia.Rect.MakeLTRB(b - 0.07, k * CH, b + 0.07, (k + 1) * CH))
    if len(_PAT) > 6000:
        _PAT.clear()
    _PAT[key] = (wa_, wd, wp, ws)
    return _PAT[key]


_LIN = skia.SamplingOptions(skia.FilterMode.kLinear)


def soft_group(c, draw_fn, res=0.5, a=1.0, blur=0.0):
    """draw_fn's picture painted small and laid back enlarged (soft_render + soft_put)."""
    soft_put(c, soft_render(c, draw_fn, res, blur), a)


def soft_put(c, img, a=1.0):
    p = skia.Paint()
    if a < 1.0:
        p.setAlphaf(a)
    c.drawImageRect(img, skia.Rect.MakeWH(img.width(), img.height()), skia.Rect.MakeWH(1920, 1080), _LIN, p)


def soft_render(c, draw_fn, res=0.5, blur=0.0):
    """draw_fn(canvas) painted at `res` times the resolution of the canvas c and laid back enlarged.  The source
    picture is soft (about 4 px at 1080p), and a small picture enlarged costs far less than a blurred layer (a
    full-frame blur is about 0.15 s in this Skia build).  c must carry a plain scale (the renderer's)."""
    m = c.getTotalMatrix()
    k = math.hypot(m.getScaleX(), m.getSkewY()) * res
    w, h = max(8, int(math.ceil(1920 * k))), max(8, int(math.ceil(1080 * k)))
    surf = new_surface(w, h)
    cv = surf.getCanvas()
    cv.clear(0)
    cv.scale(w / 1920.0, h / 1080.0)
    if draw_fn(cv) == "soften":                  # the caller asks for the roofs near open sky to be put out of focus
        sky_soften(surf, *_SOFTEN.pop("args"))
    img = surf.makeImageSnapshot()
    if blur > 0.0:                               # blurred while still small (cheap); blur = px of the 1080p picture
        s2 = new_surface(w, h)
        bp = skia.Paint()
        sg = blur * w / 1920.0
        bp.setImageFilter(skia.ImageFilters.Blur(sg, sg, skia.TileMode.kClamp))
        c2 = s2.getCanvas()
        c2.clear(0)
        c2.drawImage(img, 0, 0, _LIN, bp)
        img = s2.makeImageSnapshot()
    return img


_SRCIN = skia.BlendMode.kSrcIn
_SOFTEN = {}


_MTOP = 34            # rows of the small sky mask that stand for the 272 px ABOVE the frame


def _sky_mask(draw_sil, sigma):
    """A small picture of the open sky (white, alpha 1 where no tower stands), blurred by sigma px of the 1080p
    picture: 240 x 135 for the frame plus _MTOP rows for what is above it (a tower that ends just above the frame
    still has the sky over its roof; one that runs on far above it does not)."""
    w, h = 240, 135 + _MTOP
    s1 = new_surface(w, h)
    cv = s1.getCanvas()
    cv.clear(skia.ColorWHITE)
    cv.translate(0, _MTOP)
    cv.scale(w / 1920.0, 135 / 1080.0)
    er = skia.Paint(AntiAlias=True)
    er.setBlendMode(skia.BlendMode.kClear)
    draw_sil(cv, er)
    s2 = new_surface(w, h)
    bp = skia.Paint()
    bp.setImageFilter(skia.ImageFilters.Blur(sigma / 8.0, sigma / 8.0, skia.TileMode.kClamp))
    c2 = s2.getCanvas()
    c2.clear(0)
    c2.drawImage(s1.makeImageSnapshot(), 0, 0, _LIN, bp)
    return s2.makeImageSnapshot()


def sky_soften(surf, draw_sil, sigma, amount, small=0.3):
    """Glare: where open sky is near, the picture on `surf` (towers on clear) gives way to a copy of itself painted
    `small` times as large and enlarged again, by the blurred sky mask times `amount`.  So roofs against the sky lose
    their sharp edge and their windows, as in the source, while the walls lower down keep theirs."""
    W, H = surf.width(), surf.height()
    img = surf.makeImageSnapshot()
    w2, h2 = max(4, int(W * small)), max(4, int(H * small))
    st = new_surface(w2, h2)
    ct = st.getCanvas()
    ct.clear(0)
    ct.drawImageRect(img, skia.Rect.MakeWH(W, H), skia.Rect.MakeWH(w2, h2), _LIN, skia.Paint())
    tiny = st.makeImageSnapshot()
    mask = _sky_mask(draw_sil, sigma)
    full = skia.Rect.MakeWH(W, H)
    c = surf.getCanvas()
    c.save()
    c.resetMatrix()
    pm = skia.Paint()
    pm.setAlphaf(min(1.0, amount))
    pm.setBlendMode(skia.BlendMode.kDstOut)
    msrc = skia.Rect.MakeLTRB(0, _MTOP, mask.width(), mask.height())
    c.drawImageRect(mask, msrc, full, _LIN, pm)       # sharp *= 1 - m
    lp = skia.Paint()
    lp.setBlendMode(skia.BlendMode.kPlus)
    c.saveLayer(None, lp)
    c.drawImageRect(tiny, skia.Rect.MakeWH(w2, h2), full, _LIN, skia.Paint())
    pm2 = skia.Paint()
    pm2.setAlphaf(min(1.0, amount))
    pm2.setBlendMode(skia.BlendMode.kDstIn)
    c.drawImageRect(mask, msrc, full, _LIN, pm2)      # soft *= m
    c.restore()
    c.restore()


def skyline_glow(c, draw_sil, layers, colr="#ffd070"):
    """The yellow of the low sun that hugs the skyline: laid over the SKY before the towers are painted.
    draw_sil(canvas, paint) draws every silhouette of the city; layers: (reach px at 1080p, strength)."""
    w, h = 240, 135
    s1 = new_surface(w, h)
    cv = s1.getCanvas()
    cv.clear(0)
    cv.scale(w / 1920.0, h / 1080.0)
    draw_sil(cv, skia.Paint(AntiAlias=True, Color=skia.ColorWHITE))
    mask = s1.makeImageSnapshot()
    for sigma, amp in layers:
        s2 = new_surface(w, h)
        bp = skia.Paint()
        bp.setImageFilter(skia.ImageFilters.Blur(sigma / 8.0, sigma / 8.0, skia.TileMode.kClamp))
        c2 = s2.getCanvas()
        c2.clear(0)
        c2.drawImage(mask, 0, 0, _LIN, bp)
        p = skia.Paint()
        p.setColorFilter(skia.ColorFilters.Blend(col(colr), _SRCIN))
        p.setAlphaf(min(1.0, amp))
        c.drawImageRect(s2.makeImageSnapshot(), skia.Rect.MakeWH(w, h), skia.Rect.MakeWH(1920, 1080), _LIN, p)


def sky_glow(c, draw_sil, layers, colr="#ffdc8c"):
    """The low sun's haze on the towers: what is already painted in c is mixed toward `colr` where open sky is near.
    draw_sil(canvas, paint) must draw every silhouette of the city with that paint (it erases them from a small
    picture of the frame, 1/8 size: what is left is the open sky); layers: (reach in px at 1080p, strength 0..1), each
    a blur of that sky mask.  Mixing toward one colour (not adding light) keeps the soft edge of a roof from turning
    brighter than the sky behind it."""
    for sigma, amp in layers:
        mask = _sky_mask(draw_sil, sigma)
        p = skia.Paint()
        p.setColorFilter(skia.ColorFilters.Blend(col(colr), _SRCIN))
        p.setAlphaf(min(1.0, amp))
        p.setBlendMode(skia.BlendMode.kSrcATop)
        c.drawImageRect(mask, skia.Rect.MakeLTRB(0, _MTOP, mask.width(), mask.height()), skia.Rect.MakeWH(1920, 1080), _LIN, p)


class Tw:
    """One tower.

    tl, tr     top corners of the lit face (typed; in the caller's space)
    vp         the point its verticals run to (typed per drawing / per master); or `foot` = (a point further down
               the left edge, a point further down the right edge) typed directly
    tone       wall colour (a single picked colour); wa: strength of the windows (near towers about 0.6, far hazy
               ones 0.15); pitch: floor height at the roof in px of the caller's space; bay: width of a window bay
               (None: pitch * 1.2)
    side       a third roof corner: the far top corner of the shaded side wall (it joins the nearer of tl / tr);
               side_tone: its colour (None: the wall tone darkened)
    kind       which window pattern (KINDS); seed varies the pattern
    boxes      roof boxes: (u0, u1, height in floors) along the roof line
    lam        how far down toward vp the tower is painted (share of the way)
    rim        strength of the pale line along the roof edge"""

    def __init__(self, tl, tr, vp=None, tone="#8d887c", wa=0.5, pitch=18.0, bay=None, side=None, side_tone=None,
                 kind=0, seed=0, boxes=(), lam=0.5, foot=None, rim=0.0, name=None):
        tl, tr = np.asarray(tl, float), np.asarray(tr, float)
        self.name = name
        if foot is not None:
            fl, fr = np.asarray(foot[0], float), np.asarray(foot[1], float)
            dl, dr = fl - tl, fr - tr
            k = 2400.0 / max(1.0, math.hypot(*dl))
            bl, br = tl + dl * k, tr + dr * k
            rows = max(CH, int(round(2400.0 / float(pitch))))
        else:
            vp = np.asarray(vp, float)
            n0 = math.hypot(*(vp - (tl + tr) / 2.0)) / float(pitch)
            rows = max(CH, int(round(n0 * lam / (1.0 - lam))))     # floors shrink toward vp as in a real pin
            bl, br = tl + (vp - tl) * lam, tr + (vp - tr) * lam
        self.quad = [tl, tr, br, bl]
        self.path = poly_path(self.quad)
        wdt = math.hypot(*(tr - tl))
        bay = float(bay) if bay else float(pitch) * 1.2
        cols = max(1, int(round(wdt / bay)))
        self.cols, self.rows, self.kind, self.wa, self.tone, self.rim = cols, rows, kind, wa, tone, rim
        self.seed = int(seed) if name is None else (sum(ord(ch) * (i + 1) for i, ch in enumerate(str(name))) + int(seed)) % 9973
        self.M = skia.Matrix.MakeAll(*[float(v) for v in pin4([(0, 0), (cols, 0), (cols, rows), (0, rows)], self.quad).ravel()])
        self.top = (tl, tr)
        self.side = None
        dv = (bl + br) / 2.0 - (tl + tr) / 2.0
        dv = dv / max(1e-6, math.hypot(*dv))
        if side is not None:
            sd = np.asarray(side, float)
            a, a_b = (tl, bl) if math.hypot(*(sd - tl)) < math.hypot(*(sd - tr)) else (tr, br)
            sb = sd + (a_b - a) if foot is not None else sd + (vp - sd) * lam
            self.side = poly_path([a, sd, sb, a_b])
            self.side_tone = side_tone if side_tone is not None else mix(tone, "#1f1c18", 0.5)
            self.scols = max(1, int(round(math.hypot(*(sd - a)) / bay)))
            self.Ms = skia.Matrix.MakeAll(*[float(v) for v in pin4([(0, 0), (self.scols, 0), (self.scols, rows), (0, rows)],
                                                                 [a, sd, sb, a_b]).ravel()])
        self.boxes = []
        up = -dv * float(pitch)
        for u0, u1, hf in boxes:
            p0, p1 = tl + (tr - tl) * u0, tl + (tr - tl) * u1
            self.boxes.append(poly_path([p0, p0 + up * hf, p1 + up * hf, p1]))

    def sil(self):
        p = skia.Path(self.path)
        if self.side is not None:
            p.addPath(self.side)
        for b in self.boxes:
            p.addPath(b)
        return p

    def draw_sil(self, c, p):
        """Every part of the silhouette with the paint p, each as its own path (parts wound the other way round
        would cut holes into one joined path)."""
        c.drawPath(self.path, p)
        if self.side is not None:
            c.drawPath(self.side, p)
        for b in self.boxes:
            c.drawPath(b, p)

    def _wins(self, c, M, kind, cols, wa):
        c.save()
        c.concat(M)
        pa, pd, pp = paint(INK, a=min(1.0, wa * 0.90)), paint(INK, a=min(1.0, wa * 0.75)), paint(PALE, a=min(1.0, 0.12 + wa * 0.4))
        ps = paint(INK, a=min(1.0, 0.06 + wa * 0.22))
        for k in range((self.rows + CH - 1) // CH):
            if c.quickReject(skia.Rect.MakeLTRB(0, k * CH, cols, (k + 1) * CH)):
                continue
            wa_, wd, wp, ws = _chunk(kind, cols, self.seed, k)
            c.drawPath(ws, ps)
            c.drawPath(wa_, pa)
            if kind != 3:
                c.drawPath(wd, pd)
                c.drawPath(wp, pp)
        c.restore()

    def draw(self, c, wak=1.0, tint=None, k=0.0):
        """wak scales the windows; tint / k: every tone mixed toward `tint` by k (haze set by the caller)."""
        if c.quickReject(self.path) and (self.side is None or c.quickReject(self.side)):
            return
        tone = self.tone
        st = self.side_tone if self.side is not None else None
        if tint is not None and k > 0.0:
            tone = mix(tone, tint, k)
            st = mix(st, tint, k) if st is not None else None
        wa = min(1.0, self.wa * wak)
        for b in self.boxes:
            c.drawPath(b, paint(mix(tone, "#2a2722", 0.22)))
        if self.side is not None:
            c.drawPath(self.side, paint(st))
            if wa > 0.02:
                self._wins(c, self.Ms, 3, self.scols, wa * 0.8)
        c.drawPath(self.path, paint(tone))
        if wa > 0.02:
            self._wins(c, self.M, self.kind, self.cols, wa)
        if self.rim > 0.0:                                     # the roof edge catches the sky
            tl, tr = self.top
            c.drawLine(float(tl[0]), float(tl[1]) + 1.0, float(tr[0]), float(tr[1]) + 1.0,
                       paint(PALE, a=self.rim, style="stroke", w=2.2, cap="butt"))
