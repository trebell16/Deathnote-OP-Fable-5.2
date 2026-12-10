"""Light's iris before that. Second version (replaces s33_corridor_tilt.py: darker, tiled, about ten times faster). Strictly 2D: one-point perspective by construction. wall and rushes down the tunnel. The vanishing point V is at the lower left; the lamp row climbs from V up the left edge (screen angle `ang`, about -96 .. -92 deg), the foot of the wall runs from V to the right (screen angle `fl`, -9 .. -13 deg, swinging to +6 when the camera rises at the end). Left of the middle the picture is black (the depth of the tunnel); the wall is stained concrete in big panels: #1c1f1a .. #252824 .. #2e302a toward the right, lifted by fog near its foot. 3566 joint 1200,560 -> 1090,200; 3606 1530,700 -> 1400,50; 3641 1270,790 -> 1140,400; 3676 1840,1000 -> 1500,200). Construction: stations t = d + n along the tunnel (d = row phase, falls as the camera advances). lamp n        at  V + K / t * U(ang) wall joint n  at  V + K / (t - 0.5) * U(fl), running up along U(ang - 11); the wall's upper edge is the ray from V along U(fl) + HW * U(ang - 11), so every panel is a quad between two joints and those two rays. Each panel carries its own stain picture (blotches, drips, grime at the joints: procedural, seeded by the panel's number so it stays with its panel while the wall streams past), pinned to the quad's four corners. #2e302a (right) .. #0b0b0b (left), floor #4d5342 .. #676b5c, glow peak #707669, fog #706e6f at V falling to #4f4f4c. every lamp one wide soft patch (far ones thin streaks), pools of lamp light on the floor (floor_pools), the fog rebuilt as a low bank plus seeded puffs drifting toward the camera (fog), a thin veil while the fog is up. The comments at each section say what was read where. Cost: 1.15 - 1.35 s a frame at 1080p (was 0.9 s)."""
import math

from dn import *
import skia

ANG0 = -95.9          # canonical screen angle of the lamp column (the lamp art is typed for this roll)
JOINT_DA = 11.0       # joints lean this many degrees more than the lamp column
HW = 2.6              # height of the wall in units of the joint spacing at the same depth
PAN_W, PAN_H = 256, 400


def _unit(deg):
    r = math.radians(deg)
    return math.cos(r), math.sin(r)


def stations(d, tmin=0.5, n=14):
    i0 = int(math.floor(tmin - d)) + 1
    return [(d + i, i) for i in range(i0, i0 + n)]


def _glow(c, cx, cy, rx, ry, color, a, rot=0.0, mids=0.55):
    c.save()
    c.translate(cx, cy)
    if rot:
        c.rotate(rot)
    c.scale(rx, ry)
    sh = skia.GradientShader.MakeRadial(skia.Point(0, 0), 1.0, [col(color, a), col(color, a * mids), col(color, 0.0)], [0.0, 0.42, 1.0])
    c.drawCircle(0, 0, 1.0, paint(shader=sh, blend="screen"))
    c.restore()


# ------------------------------------------------------------------------------------------------ panel stains
STAIN = 0.55


def _panel_art(idx):
    def draw(cv):
        r = rng_for("s33wall", idx)
        # big soft blotches, lighter and darker than the wall
        for k in range(8):
            x, y = r.uniform(0, PAN_W), r.uniform(0, PAN_H)
            rx, ry = r.uniform(45, 120), r.uniform(55, 150)
            light = r.random() < 0.5
            fill(cv, ellipse(x, y, rx, ry, r.uniform(-30, 30)), "#4c5547" if light else "#030403",
                 a=r.uniform(0.10, 0.20) if light else r.uniform(0.16, 0.34), blur=r.uniform(22, 36))
        # water marks running down from the top and from old fixings
        for k in range(3):
            x = r.uniform(8, PAN_W - 8)
            y0 = r.uniform(0, PAN_H * 0.45) if k > 1 else 0.0
            ln = r.uniform(70, 260)
            w = r.uniform(6, 16)
            dx = r.uniform(-6, 6)
            light = r.random() < 0.4
            taper(cv, "%.1f,%.1f,%.1f %.1f,%.1f,%.1f %.1f,%.1f,0.5" % (x, y0, w, x + dx * 0.5, y0 + ln * 0.5, w * 0.8, x + dx, y0 + ln),
                  color="#4e574a" if light else "#050605", a=r.uniform(0.04, 0.08) if light else r.uniform(0.06, 0.12), blur=r.uniform(7.0, 12.0))
        # small marks: chips and patches
        for k in range(4):
            x, y = r.uniform(10, PAN_W - 10), r.uniform(10, PAN_H - 10)
            fill(cv, ellipse(x, y, r.uniform(4, 9), r.uniform(3, 7), r.uniform(0, 180)), "#070807" if r.random() < 0.75 else "#4c5547",
                 a=r.uniform(0.10, 0.2), blur=r.uniform(3.0, 5.0))
        # one long horizontal pour line per panel (where the concrete was cast in lifts): a faint soft line
        y = PAN_H * (0.36 + 0.1 * r.random())
        taper(cv, "0,%.1f,3 %.1f,%.1f,4 %d,%.1f,3" % (y, PAN_W * 0.5, y + r.uniform(-3, 3), PAN_W, y), color="#060706", a=0.2, blur=2.6)
        # grime along both joints and along the foot
        cv.drawRect(skia.Rect.MakeWH(PAN_W, PAN_H), paint(shader=lin((0, 0), (PAN_W, 0), [col("#040504", 0.22), col("#040504", 0.0),
                                                                                         col("#040504", 0.0), col("#040504", 0.2)],
                                                                     [0.0, 0.16, 0.86, 1.0])))
        cv.drawRect(skia.Rect.MakeWH(PAN_W, PAN_H), paint(shader=lin((0, PAN_H - 60), (0, PAN_H), [col("#040504", 0.0), col("#040504", 0.3)])))
        cv.drawRect(skia.Rect.MakeWH(PAN_W, PAN_H), paint(shader=noise(0.013, 0.010, 3, 5.0 + idx, color="#70786a", gain=2.2, bias=-0.3), a=0.10))
    return draw


def _pin(c, img, quad, a):
    """Draw an image pinned to four corners (top-left, top-right, bottom-right, bottom-left)."""
    m = skia.Matrix()
    w, h = float(img.width()), float(img.height())
    if not m.setPolyToPoly([skia.Point(0, 0), skia.Point(w, 0), skia.Point(w, h), skia.Point(0, h)], [skia.Point(*p) for p in quad]):
        return
    c.save()
    c.concat(m)
    c.drawImage(img, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(Alphaf=max(0.0, min(1.0, a))))
    c.restore()


def wall(c, ctx, V, K, d, ufl, uj):
    """Stained panels and their joints.  ufl / uj = unit vectors of the wall's foot and of the joints.
    The joints are faint soft seams (one blurred dark line and a breath of light on its near side), each a little
    stronger or weaker than its neighbours (seeded by the panel's number)."""
    wx, wy = ufl[0] + HW * uj[0], ufl[1] + HW * uj[1]
    for t, i in stations(d, tmin=0.92, n=11):
        t0 = t - 0.5                       # the near joint of panel i
        if t0 <= 0.28:
            continue
        k0, k1 = K / t0, K / (t0 + 1.0)
        A = (V[0] + k1 * ufl[0], V[1] + k1 * ufl[1])
        B = (V[0] + k0 * ufl[0], V[1] + k0 * ufl[1])
        C = (V[0] + k0 * wx, V[1] + k0 * wy)
        D = (V[0] + k1 * wx, V[1] + k1 * wy)
        wpx = k0 - k1
        if wpx > 70:
            img = ctx.cache(("s33pan4", i), PAN_W, PAN_H, _panel_art(i), res=2.0)[0]
            _pin(c, img, (D, C, B, A), STAIN * clamp((wpx - 70) / 300.0))
        w = clamp(0.012 * k0, 1.5, 15.0)
        a = clamp((k0 - 150) / 400.0) * (0.55 + 0.45 * rnd("s33joint", i))
        # (soft without a blur: three strokes of falling width; a blurred stroke this long cost 0.1 s a frame)
        for wk, ak in ((3.4, 0.07), (2.2, 0.09), (1.1, 0.11)):
            c.drawLine(B[0], B[1], C[0], C[1], paint("#040504", a=ak * a, style="stroke", w=w * wk))
        c.drawLine(B[0] + w * 2.2, B[1], C[0] + w * 2.2, C[1], paint("#4c5547", a=0.05 * a, style="stroke", w=w * 1.6))


GLOW = "#a9b09f"
LAMP_ROT = -7.0


def _lamp_glow(c, cx, cy, rx, ry, a, rot):
    c.save()
    c.translate(cx, cy)
    c.rotate(rot)
    c.scale(rx, ry)
    sh = skia.GradientShader.MakeRadial(skia.Point(0, 0), 1.0, [col(GLOW, a), col(GLOW, a * 0.66), col(GLOW, a * 0.27), col(GLOW, a * 0.08),
                                                                 col(GLOW, 0.0)], [0.0, 0.24, 0.5, 0.76, 1.0])
    c.drawCircle(0, 0, 1.0, paint(shader=sh, blend="screen"))
    c.restore()


def lamps(c, d, K, gain=1.0):
    """The row of ceiling lamps climbing from V (V at the origin, canonical roll ANG0)."""
    ux, uy = _unit(ANG0)
    for t, _ in reversed(stations(d, tmin=0.75)):
        k = K / t
        cx, cy = k * ux, k * uy
        a = clamp(0.42 + 0.7 / t, 0.0, 0.95) * gain * clamp(0.1 + k / 300.0)
        q = clamp((k - 250.0) / 350.0)       # 1 = near lamp (a wide soft patch), 0 = far lamp (a thin tilted streak)
        rot = LAMP_ROT - 5.0 * (1.0 - q)
        if t < 1.3:
            a *= clamp((t - 0.75) / 0.4)
        # the lit ceiling round the lamp: wide and soft, in a faint broad halo
        _glow(c, cx, cy - 0.03 * k, 1.05 * k, (0.1 + 0.2 * q) * k, GLOW, a * 0.17, rot=rot, mids=0.4)
        _lamp_glow(c, cx + 0.01 * k, cy - (0.02 + 0.025 * q) * k, (0.52 + 0.14 * q) * k, (0.05 + 0.075 * q) * k, min(1.0, a * 1.08), rot)
        # the small bright core at the lens
        _glow(c, cx, cy + 0.01 * k, 0.085 * k, 0.03 * k, "#b4bcaa", a * 0.5, rot=rot, mids=0.5)
        if k > 150:
            f_ = clamp((k - 150) / 200.0)
            # hanging rod (it catches the light just above the lamp), drip of light under the lens, dark bell, bright lens
            rx, ry = -0.075 * 2.6 * k, -2.6 * k
            c.drawLine(cx, cy - 0.01 * k, cx + rx, cy + ry, paint("#3b4138", a=0.3 * f_, style="stroke", w=max(1.5, 0.014 * k), blur=0.01 * k))
            c.drawLine(cx, cy - 0.01 * k, cx + rx * 0.12, cy + ry * 0.12, paint("#8f9788", a=0.2 * f_, style="stroke", w=max(2.0, 0.035 * k), blur=0.03 * k))
            c.drawLine(cx + 0.004 * k, cy + 0.04 * k, cx + 0.012 * k, cy + 0.12 * k, paint("#8f9788", a=0.4 * f_, style="stroke", w=max(2.0, 0.034 * k), blur=0.024 * k))
            fill(c, ellipse(cx + 0.004 * k, cy + 0.020 * k, 0.020 * k, 0.012 * k), "#1c1e1a", a=0.8 * f_, blur=0.004 * k)
            fill(c, ellipse(cx + 0.004 * k, cy + 0.031 * k, 0.015 * k, 0.005 * k), "#c9d0c0", a=0.62 * f_, blur=0.004 * k)


BASE_BOX = (-1500.0, -1800.0, 4200.0, 2800.0)      # x, y, w, h round V


def _base_art(cv):
    cv.translate(-BASE_BOX[0], -BASE_BOX[1])
    big = skia.Rect.MakeLTRB(-3000, -3000, 5000, 4000)
    # the wall: black at the left (the depth of the tunnel), grey-green toward the right
    cv.drawRect(big, paint(shader=lin((250, 0), (1750, 0), ["#050505", "#080808", "#20231f", "#373a32"], [0.0, 0.2, 0.52, 1.0])))
    # floor: everything below the wall's foot
    fl_ = skia.Rect.MakeLTRB(-4000, 0, 6000, 4000)
    cv.drawRect(fl_, paint(shader=lin((0, 0), (0, 300), ["#3b3e36", "#474c40", "#4b5043"], [0.0, 0.3, 1.0])))
    cv.drawRect(fl_, paint(shader=lin((-200, 0), (500, 0), [col("#141513", 0.5), col("#141513", 0.0)])))
    # the floor right at the wall lies in shadow: a dark wedge about 3 deg wide (60 px at 1140 px from V on 3576)
    cv.drawPath(poly("0,0! 6000,0! 6000,300! "), paint("#1d1f1b", a=0.5, blur=10))
    # the soft shadow where the wall meets the floor (wide, no hard line), and a breath of light on the floor's edge
    cv.drawRect(skia.Rect.MakeLTRB(200, -34, 6000, 10), paint(shader=lin((200, 0), (1300, 0), [col("#0b0c0b", 0.0), col("#0b0c0b", 0.6)]), blur=11))


POOL_TILT = -3.4
K_FLOOR = math.sin(math.radians(3.4))
POOL_O = (0.46, 0.27, 0.08, -0.07, -0.22)       # depth past the lamp (stations): far edge, ..., middle, ..., near edge
POOL_A = (0.0, 0.5, 1.0, 0.6, 0.0)              # light at those five depths
POOLC = "#a4ad9a"


def floor_pools(c, K, d, a=1.0):
    """Lamp pools on the floor; canvas: V at the origin, the wall's foot along +x."""
    if a <= 0.01:
        return
    kf = K_FLOOR * K
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(-4000, 0, 6000, 4000))
    c.saveLayer(None, skia.Paint(BlendMode=skia.BlendMode.kScreen))
    c.save()
    c.rotate(POOL_TILT)
    for t, _ in stations(d, tmin=-0.44, n=3):
        far = clamp((1.3 - t) / 0.35)
        if far <= 0.0:
            continue
        ys = [kf / max(0.03, t + o) for o in POOL_O]                 # far edge first (small y), near edge last
        if ys[0] > 2500.0:
            continue
        y0, y1 = ys[0], min(ys[-1], 4000.0)
        pos = [clamp((y - y0) / (y1 - y0)) for y in ys]
        c.drawRect(skia.Rect.MakeLTRB(-4000, y0, 6000, y1),
                   paint(shader=lin((0, y0), (0, y1), [col(POOLC, 0.56 * a * far * v) for v in POOL_A], pos)))
        # the dark line inside the pool's far half
        yl = kf / (t + 0.24)
        w = clamp(0.03 * yl, 1.5, 9.0)
        c.drawLine(-200, yl, 6000, yl, paint("#20231d", a=0.5 * far * clamp((yl - 60) / 110.0), style="stroke", w=w, blur=0.5 * w))
    c.restore()
    # the pools belong to the near floor: nothing of them at the far end
    c.drawRect(skia.Rect.MakeLTRB(-4000, -10, 6000, 4000), paint(shader=lin((250, 0), (1000, 0), ["#00000000", "#000000ff"]), blend="dstin"))
    c.restore()        # (the layer: composited as light)
    c.restore()


FOGC = "#a3a4a0"
FOG_BOX = (-1300.0, -460.0, 3300.0, 900.0)
PUFF = 256
N_PUFF = 6
FOG_BIG, FOG_FINE = 13, 24
FOG_T0, FOG_T1 = 0.85, 6.6          # the conveyor's near and far end (stations)
FOG_RATE = 0.02
FOG_TN = Track([(3546, 1.7), (3561, 1.45), (3581, 1.3), (3601, 0.95), (3606, 1.1), (3611, 1.6), (3616, 2.4), (3621, 3.8),
                (3626, 6.0)])
FOG_AMT = Track([(3546, 1.0), (3606, 1.0), (3621, 0.62), (3651, 0.62)])
HAZE = Track([(3546, 1.0), (3606, 1.0), (3621, 0.0)])      # the thin veil all over the picture while the fog is up


def _bank_art(seed):
    def draw(cv):
        cv.translate(-FOG_BOX[0], -FOG_BOX[1])
        r = skia.Rect.MakeXYWH(*FOG_BOX)
        cv.drawRect(r, paint(FOGC, a=0.3))
        cv.drawRect(r, paint(shader=noise(0.0016, 0.0042, 3, seed, color=FOGC, gain=1.8, bias=0.1), a=0.5, blend="screen"))
        cv.drawRect(r, paint(shader=noise(0.0042, 0.0095, 3, seed + 8.0, color=FOGC, gain=1.6, bias=0.05), a=0.3, blend="screen"))
        # densest low at V, thinning to the right along the floor and upward
        cv.save()
        cv.scale(1.0, 0.26)
        m = skia.GradientShader.MakeRadial(skia.Point(60, -60), 1250.0, [skia.Color(0, 0, 0, 255), skia.Color(0, 0, 0, 205), skia.Color(0, 0, 0, 105),
                                                                           skia.Color(0, 0, 0, 30), skia.Color(0, 0, 0, 0)], [0.0, 0.2, 0.46, 0.76, 1.0])
        cv.drawRect(skia.Rect.MakeLTRB(-6000, -9000, 8000, 9000), paint(shader=m, blend="dstin"))
        cv.restore()
        # it stands over the foot of the wall: little of it on the floor in front (the camera looks along the floor)
        cv.drawRect(r, paint(shader=lin((0, -20), (0, 130), ["#000000ff", "#00000030"]), blend="dstin"))
    return draw


def _puff_art(seed):
    """One puff: a soft round cloud whose opacity is broken up by noise, so its edge is lumpy."""
    def draw(cv):
        h = PUFF * 0.5
        sh = skia.GradientShader.MakeRadial(skia.Point(h, h), h, [col(FOGC, 1.0), col(FOGC, 0.8), col(FOGC, 0.4), col(FOGC, 0.1), col(FOGC, 0.0)],
                                            [0.0, 0.25, 0.52, 0.8, 1.0])
        cv.drawRect(skia.Rect.MakeWH(PUFF, PUFF), paint(shader=sh))
        cv.drawRect(skia.Rect.MakeWH(PUFF, PUFF), paint(shader=noise(0.009, 0.011, 3, seed, color="#000000", gain=2.5, bias=0.24), blend="dstin"))
    return draw


def _fog_lumps():
    r = rng_for("s33fog", 11)
    span = FOG_T1 - FOG_T0
    out = []
    for kind, n in (("big", FOG_BIG), ("fine", FOG_FINE)):
        for j in range(n):
            big = kind == "big"
            out.append(dict(
                tau=(j + r.uniform(-0.3, 0.3)) * span / n,
                h=r.uniform(0.08, 0.36) if big else r.uniform(-0.04, 0.1),        # height of the centre over the foot / x
                s=r.uniform(0.26, 0.42) if big else r.uniform(0.08, 0.15),         # radius / x
                asp=r.uniform(1.3, 1.9) if big else r.uniform(1.8, 2.6),           # wider than tall
                rot=r.uniform(-14, 14), var=int(r.random() * N_PUFF), a=r.uniform(0.17, 0.27) if big else r.uniform(0.13, 0.22),
                ph=r.uniform(0, 6.283), wf=r.uniform(0.035, 0.06), big=big))
    return out


_LUMPS = _fog_lumps()


FOG_RES = 0.4         # the fog is soft: it is drawn at 0.4 x the output resolution and laid over the picture as light


def fog(c, ctx, V, fl, f, strength=1.0, K=1520.0):
    """The fog: bank round V and along the foot of the wall, big and small puffs drifting toward the camera.
    Drawn into a reduced-resolution picture of the frame (same canvas matrix), which is then screened over the frame:
    the big puffs cost six times less that way (screening the puffs one by one or all at once is the same sum)."""
    amt = strength * float(FOG_AMT(f))
    if amt <= 0.01:
        return
    surf = new_surface(max(2, int(ctx.w * FOG_RES)), max(2, int(ctx.h * FOG_RES)))
    fc = surf.getCanvas()
    fc.clear(0)
    fc.scale(FOG_RES, FOG_RES)
    fc.concat(c.getTotalMatrix())
    _fog_draw(fc, ctx, V, fl, f, amt, K)
    hz = 0.07 * strength * float(HAZE(f))          # the thin veil all over the picture while the fog is up
    if hz > 0.002:
        fc.drawPaint(paint(FOGC, a=hz, blend="screen"))
    c.save()
    c.resetMatrix()
    draw_image(c, surf.makeImageSnapshot(), 0, 0, ctx.w, ctx.h, blend="screen")
    c.restore()


def _fog_draw(c, ctx, V, fl, f, amt, K):
    c.save()
    c.translate(V[0], V[1])
    c.rotate(fl)
    # (1) the bank: two copies of the noise picture sliding slowly against each other
    grow = 1.0 + 0.25 * ramp(f, 3546.0, 3606.0)
    for i, seed in enumerate((3.0, 21.0)):
        img = ctx.cache(("s33bank3", seed), FOG_BOX[2], FOG_BOX[3], _bank_art(seed), res=0.5)[0]
        dx = (0.9 if i == 0 else -0.6) * (f - 3600.0)
        sx = grow * (1.0 + 0.03 * math.sin(f * 0.031 + 2.0 * i))
        c.save()
        c.scale(sx, grow)
        draw_image(c, img, FOG_BOX[0] + dx, FOG_BOX[1], FOG_BOX[2], FOG_BOX[3], a=min(1.0, 0.52 * amt), blend="screen")
        c.restore()
    # the dense low core at the end of the tunnel
    _glow(c, 90, -6, 380, 60, FOGC, 0.34 * amt * (0.3 + 0.7 * float(HAZE(f))), mids=0.55)
    # (2) the puffs
    span = FOG_T1 - FOG_T0
    tn = max(FOG_T0, float(FOG_TN(f)))
    D = -FOG_RATE * (f - 3546.0)
    hk = 1.0 + 0.5 * ramp(f, 3546.0, 3572.0, 1.0, 0.0)        # the first pictures: a taller plume right of the far end
    for L in _LUMPS:
        t = FOG_T0 + (L["tau"] + D) % span
        a = L["a"] * amt * clamp((FOG_T1 - t) / 1.6) * min(1.0, (1.6 / t) ** 1.3) * smooth(clamp((t - tn) / (0.45 * tn)))
        if a <= 0.004:
            continue
        x = K / t
        wob = math.sin(f * L["wf"] + L["ph"])
        hb = hk if L["big"] else 1.0
        r = L["s"] * x * (1.0 + 0.07 * wob) * (0.5 + 0.5 * hb)
        y = -L["h"] * hb * x - 0.015 * x * math.cos(f * L["wf"] * 0.7 + L["ph"])
        img = ctx.cache(("s33puff2", L["var"]), PUFF, PUFF, _puff_art(40.0 + 9.0 * L["var"]), res=1.0)[0]
        c.save()
        c.translate(x, y)
        c.rotate(L["rot"] + 3.0 * wob)
        draw_image(c, img, -r * L["asp"], -r, 2.0 * r * L["asp"], 2.0 * r, a=min(1.0, a), blend="screen")
        if L["big"]:        # the top of a billow catches the lamp light
            draw_image(c, img, -r * L["asp"] * 0.7, -r * 1.02, 1.4 * r * L["asp"], 1.15 * r, a=min(1.0, 0.45 * a), blend="screen")
        c.restore()
    c.restore()


def view(c, ctx, V, ang, K, d, fl=None, f=0.0, fogk=1.0, gain=1.0, figures=None):
    """The whole tilted view.  V = vanishing point on screen, ang = screen angle of the lamp column seen from V
    (degrees), K = size (px x stations), d = phase of the lamp row, fl = screen angle of the wall's foot (default:
    86.15 deg from the column, the value of the first 75 frames).  figures(c) draws the figures standing in the
    tunnel (screen coordinates), under the fog."""
    if fl is None:
        fl = ang + 86.15
    ufl, uj = _unit(fl), _unit(ang - JOINT_DA)
    c.drawPaint(paint("#080808"))
    c.save()
    c.translate(V[0], V[1])
    c.rotate(fl)
    draw_image(c, ctx.cache("s33base4", BASE_BOX[2], BASE_BOX[3], _base_art, res=0.5)[0], *BASE_BOX)
    floor_pools(c, K, d, a=ramp(f, 3643.5, 3651.0, 1.0, 0.0))
    c.restore()
    wall(c, ctx, V, K, d, ufl, uj)
    c.save()
    c.translate(V[0], V[1])
    c.rotate(fl)
    c.drawRect(skia.Rect.MakeLTRB(-3000, -3000, 1150, 0), paint(shader=lin((300, 0), (1150, 0), [col("#040404", 0.8), col("#040404", 0.0)])))
    c.restore()
    c.save()
    c.translate(V[0], V[1])
    c.rotate(ang - ANG0)
    lamps(c, d, K, gain)
    c.restore()
    if figures is not None:
        figures(c)
    fog(c, ctx, V, fl, f, fogk, K)
