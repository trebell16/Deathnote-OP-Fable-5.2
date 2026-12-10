"""Replaces ryuk_claws2 / ryuk4_ruff / ryuk4_head in LAYERS (ryuk_back, ryuk4_arm and ryuk4_body stay under it). hand". oval ear with a white teardrop, a heart and a white ball; the painting's head is DARK, in near profile to the lower left, and only a few narrow planes catch the light. Layers: ryuk5_claws  the clawed hand below the body (frame 400 px): a dark fuzzy back of the hand with knuckle lights and tendon lines, two long fingers lying to the left (one over the other), four fingers hanging to the lower left and three short ones below, the thumb curling in from the right; finger() = one tapered shape per finger (typed spine with per-point widths: wide at the knuckles, narrow between), ink edge, shaded side, one lit side, a crease and a pale speck on every knuckle, a separate curved claw. ryuk5_ruff   the collar and body as 53 separate feathers; quill() = a blade on a typed spine whose outline is ragged (seeded V slits in both edges, a pointed tip with one or two shorter side prongs), ink outline in pencil, a lit vane and a shaded vane either side of the rachis, barbs as fine hatching, a thin cool rim on the lit edge. Rows (each lies over the one before): S 6 short ones at the left edge, C 3 broad lower ones, D 7 + U 6 the body in two rows (mauve at the left to near-black violet at the right; lower contrast), T 8 long ones swept to the left from under the jaw (three of them droop far down-left), A 4 the fan to the lower left, X 7 that cross the others, B 3 long curved ones down the middle, E 9 short collar feathers under the ornaments. Lengths 20-230 px, widths 9-34. On top: a pale lavender glaze at the left, a dark violet one at the right, two restated pencil lines, hatching in the darks. VALUES: the lit left of the ruff still probes ~20 levels darker than the painting (ink outlines and gaps), see the NOTES in s08_adam.py. ryuk5_head   hair = pencil hatching that radiates from the head inside NIGHT, then 15 black spikes swept up and back, each a two-tone blade (cool lit half, black half); 9 short black feathers along the raised forearm (row W), the forearm, the hand bent up at the wrist: the back of the hand with tendons, five bony fingers (finger(): little finger turned out, ring finger curled in, middle longest, index leaning left, thumb low at the left) with curved claws; the neck band, the cord and the bead (an angular faceted bead with one nick, not a ball); the head in near profile to the lower left: dark skull that sinks into the hair at the back, forehead plane with a lit front edge, the dark lock, the dimmer temple band, heavy brow, deep socket with the deep-red eye (a round eye seen from the side: an upright oval, glow, lighter core, the eyeball's back rim), the cheekbone wedge, the long narrow nose (lit ridge, dark nostril hollow, the tip stands 5 px out of the profile), the mouth as a dark slit under the pale tooth line with five small teeth, the grin's corner turned up towards the ear, the pointed chin, the hollow cheek, the jaw's lit rim from the ear to the chin, the pointed ear with its slit, the earring (four chain links, a pointed drop with a lit facet); pencil contours and hatching. #65606e, temple band #4e4c58, socket #381821, eye #732130, cheekbone #6a666c, lip line #544d50, chin #46363e, jaw #413f4e, jaw rim #9a94a6, ear #585764, earring #6d6a7a, bead #8e7e8f / #5f5a69, neck band #53424f, arm #3a3948, finger #464856, palm #2d2a39, feathers #6c5f6a / #70596c / #614a55 / #5a404e / #5d4557 / #5f4f62 / #4d4358 / #2d273a, pale feather edge #968897, lower hand #594746 / #745f5b / #55524e / #383533, its fingers #7b6f6e / #5f4b4a. crisp high-contrast drawing of a soft dark painting). (1) Tones re-picked: every changed colour is a new single cheekbone, fingers, arm and the lower hand are superseded: jaw rim #938f9e -> #544f5f -> #423f4b, earring #7d7585 / #6e6875 / #645f6d, forehead #5b5761, temple #5e5a65, cheekbone #716a70, nose ridge #4d3f47, raised fingers #30313c .. #252532 with #464856 on the lit side, arm #3e384a, hair haze #181323 / #1c1e30, body #564455 / #54465b / #4c4456, lower fingers #746160 / #62413c / #7d6164 / #6e5755, long forms #4c3b3a / #5b4a49, back of the hand #745f5b -> #55524e -> #383533). (2) Softness: layer blur 1.4 art px for the ruff and the lower hand, 1.1 for the head (was 0.6 / 0.55 / 0.5), ink edges, rims and hatching lowered. (3) The two hard forehead bars and the black brow bar are ONE soft lit plane with one soft brow shadow. as an uneven row; the lower long form is the broad dark form of the painting. A glaze of the body's own tone lies over rows D / U, a dim violet haze between the hair spikes."""
import math

from dn import *
import numpy as np
import skia

from .s08_adam_base import *
from .s08_adam_wc import pencil, pencils, pool, bloom, scumble
from .s08_adam_ryuk4 import CORE, UNDER, NIGHT

F4, FR = 440, 400
K4, KR = dict(F=F4), dict(F=FR)
INKB = "#0c0a14"                 # the head's ink: blue-black
INKM = "#1c141d"                 # the feathers' ink: mauve-black
INKH = "#14100e"                 # the lower hand's ink: brown-black
RIM = "#a39db2"                  # the cool rim light


def _frame(xy):
    d = np.gradient(xy, axis=0)
    ll = np.hypot(d[:, 0], d[:, 1]) + 1e-9
    tng = d / ll[:, None]
    nrm = np.stack([-tng[:, 1], tng[:, 0]], 1)
    seg = np.hypot(*np.diff(xy, axis=0).T)
    s = np.concatenate([[0.0], np.cumsum(seg)])
    return tng, nrm, s / (s[-1] + 1e-9), float(s[-1])


def _poly(P_):
    p = skia.Path()
    p.moveTo(float(P_[0][0]), float(P_[0][1]))
    for q in P_[1:]:
        p.lineTo(float(q[0]), float(q[1]))
    p.close()
    return p


def _segs(pairs):
    p = skia.Path()
    for a_, b_ in pairs:
        p.moveTo(float(a_[0]), float(a_[1]))
        p.lineTo(float(b_[0]), float(b_[1]))
    return p


# ----------------------------------------------------------------------------- the feather
def quill(c, spec, w, body, F=FR, seed=0, lit=1.0, rim=RIM, ra=0.7, rw=1.1, split=2, notch=2, peak=0.34, root=0.5,
          asym=0.14, ink=INKM, oa=0.85, shade=0.42, barb=2.3, tipdark=0.0, vane=0.16, rootsh=0.3):
    """One feather on a typed spine (root -> tip, frame-F px; w = widest width in frame-F px).  The outline is a
    construction: a blade profile, `notch` seeded V slits in each edge (the vane parted between two barbs: the slit
    runs from the edge inwards and back towards the root, as a barb lies) and a pointed tip with one or two shorter
    side prongs.  Inside: a lit vane and a shaded vane either side of the rachis, barbs as fine hatching, a thin cool
    rim just inside the lit edge.  lit = +1: the lit edge is the left one for a feather that grows downwards (the
    upper one for a feather that grows to the left)."""
    q = K(spec, F)
    wa = D(w, F)
    rg = rng_for("s08quill", seed)
    xy, _ = spline_xy(q, step=1.5)
    tng, nrm, t, length = _frame(xy)
    nrm = nrm * lit
    prof = np.where(t < peak, root + (1 - root) * np.sin(0.5 * math.pi * t / peak),
                    np.cos(0.5 * math.pi * np.clip((t - peak) / (1 - peak), 0, 1)) ** 0.7)
    hl = 0.5 * wa * prof * (1 + asym)
    hr = 0.5 * wa * prof * (1 - asym)
    tc = 1 - rg.uniform(0.10, 0.18)
    ic = max(4, int(np.searchsorted(t, tc)))
    Lp = xy[:ic + 1] + nrm[:ic + 1] * hl[:ic + 1, None]
    Rp = xy[:ic + 1] - nrm[:ic + 1] * hr[:ic + 1, None]
    kb = max(2, int(wa * 0.45 / 1.5))

    def slit(E_, sgn, h):
        out = E_.copy()
        for _ in range(int(rg.randint(max(0, notch - 1), notch + 1))):
            i = int(rg.uniform(0.38, 0.9) * ic)
            if i - kb >= 1 and i < ic:
                out[i] = xy[i - kb] + sgn * nrm[i - kb] * h[i - kb] * rg.uniform(0.2, 0.45)
        return out

    Ls, Rs = slit(Lp, 1.0, hl), slit(Rp, -1.0, hr)
    tipv = xy[-1] - xy[ic]
    tip = []
    left_prong = split >= 3 or (split == 2 and rg.rand() < 0.5)
    if left_prong:
        tip += [Lp[-1] + tipv * rg.uniform(0.35, 0.7) - nrm[-1] * hl[ic] * 0.25,
                xy[ic] + nrm[-1] * hl[ic] * 0.35 + tipv * rg.uniform(-0.1, 0.15)]
    tip.append(xy[-1])
    if split >= 3 or (split == 2 and not left_prong):
        tip += [xy[ic] - nrm[-1] * hr[ic] * 0.35 + tipv * rg.uniform(-0.1, 0.15),
                Rp[-1] + tipv * rg.uniform(0.35, 0.7) + nrm[-1] * hr[ic] * 0.25]
    tip = np.array(tip)
    pp = _poly(np.concatenate([Ls, tip, Rs[::-1]]))
    c.drawPath(pp, paint(ink, oa * 0.45, None, None, 0.8, style="stroke", w=2.0))
    c.drawPath(pp, paint(body, 1.0, None, None, 0.3))
    c.save()
    c.clipPath(pp, skia.ClipOp.kIntersect, True)
    # the root lies in the shadow of the feather over it; a lit vane and a shaded vane either side of the rachis
    c.drawCircle(float(xy[0, 0]), float(xy[0, 1]), wa * 0.6, paint(ink, rootsh, None, None, wa * 0.3))
    c.drawPath(_poly(np.concatenate([xy, Lp[::-1]])), paint(rim, vane, None, None, 0.5))
    c.drawPath(_poly(np.concatenate([xy, Rp[::-1]])), paint(ink, shade, None, None, 0.5))
    if tipdark > 0:
        c.drawCircle(float(xy[-1, 0]), float(xy[-1, 1]), length * 0.35, paint(ink, tipdark, None, None, length * 0.16))
    # barbs: fine hatching from the rachis out to both edges, slanted towards the tip
    kf = max(2, int(wa * 0.5 / 1.5))
    st = max(1, int(round(barb / 1.5)))
    dark, pale = [], []
    for i in range(2, ic - 1, st):
        j = min(len(xy) - 1, i + kf)
        if rg.rand() < 0.8:
            dark.append((xy[i], xy[j] - nrm[j] * hr[j] * 0.95))
        if rg.rand() < 0.7:
            pale.append((xy[i], xy[j] + nrm[j] * hl[j] * 0.95))
    if dark:
        c.drawPath(_segs(dark), paint(ink, 0.30, None, None, 0.25, style="stroke", w=0.55))
    if pale:
        c.drawPath(_segs(pale), paint(ink, 0.18, None, None, 0.25, style="stroke", w=0.5))
    # the thin cool rim just inside the lit edge
    i0 = max(1, int(len(Lp) * 0.07))
    if len(Lp) - i0 > 3 and ra > 0:
        pe = skia.Path()
        ribbon(pe, Lp[i0:] - nrm[i0:ic + 1] * (rw * 0.5 + 0.35), np.full(len(Lp) - i0, rw) * np.linspace(0.5, 1.6, len(Lp) - i0).clip(0.5, 1.0))
        c.drawPath(pe, paint(rim, ra, None, None, 0.4))
    c.restore()
    if len(xy) > 10:
        pencil_draw(c, xy[1:], np.full(len(xy) - 1, 0.7), rg, ink, 0.6, 0.2, 0.04)                 # rachis
        pencil_draw(c, xy[2:ic] + nrm[2:ic] * 0.8, np.full(ic - 2, 0.45), rg, rim, 0.35, 0.2, 0.2)
        pencil_draw(c, np.concatenate([Rs[1:], tip[-1:]]), np.full(len(Rs), 1.05), rg, ink, oa, 0.3, 0.06)
        pencil_draw(c, np.concatenate([Ls[1:], tip[:1]]), np.full(len(Ls), 0.75), rg, ink, oa * 0.8, 0.3, 0.10)


# ----------------------------------------------------------------------------- fingers and claws
def finger(c, spec, body, lit, F=FR, seed=0, side=1.0, ink=INKB, la=0.7, oa=0.9, sa=0.4, speck=None, lw=0.24, ow=2.0, wk=1.0):
    """One bony finger: a typed spine root -> tip with per-point widths ("x,y,w", frame-F px: wide at the knuckles,
    narrow between them).  Ink edge, body, a shaded side, ONE lit side (side = +1: left edge when the finger points
    down), a crease across every knuckle and, with `speck`, a pale light on it."""
    P_, C, E = K(spec, F)
    xy, u = spline_xy((P_, C, E), step=1.1)
    wid = np.interp(u, np.arange(len(E), dtype=float), E) * wk
    tng, nrm, t, _ = _frame(xy)
    nrm = nrm * side
    rg = rng_for("s08finger", seed)
    po = skia.Path()
    ribbon(po, xy, wid + ow)                       # ow = how far the ink edge stands out round the finger
    c.drawPath(po, paint(ink, oa, None, None, 0.45))
    pb = skia.Path()
    ribbon(pb, xy, wid)
    c.drawPath(pb, paint(body, 1.0, None, None, 0.3))
    c.save()
    c.clipPath(pb, skia.ClipOp.kIntersect, True)
    ps = skia.Path()
    ribbon(ps, xy - nrm * (wid * 0.3)[:, None], np.maximum(wid * 0.55, 0.4))
    c.drawPath(ps, paint(ink, sa, None, None, max(0.6, float(wid.max()) * 0.12)))
    pl = skia.Path()
    lw_ = np.maximum(wid * lw, 0.7)
    ribbon(pl, xy + nrm * (wid * 0.5 - lw_ * 0.5 - 0.3)[:, None], lw_)
    c.drawPath(pl, paint(lit, la, None, None, 0.6))
    # knuckles: a crease across the finger at every typed joint, a pale speck beside it
    for j in range(1, len(P_) - 1):
        i = int(np.argmin(np.abs(u - j)))
        a_ = xy[i] + nrm[i] * wid[i] * 0.42 + tng[i] * wid[i] * 0.10
        b_ = xy[i] - nrm[i] * wid[i] * 0.46 - tng[i] * wid[i] * 0.08
        m_ = (a_ + b_) * 0.5 + tng[i] * wid[i] * 0.16
        pencil(c, (np.array([a_, m_, b_]), np.zeros(3, bool), None), 0.7, ink, a=0.55, seed=("kn", seed, j), wob=0.2)
        if speck is not None and j < len(P_) - 2:
            q_ = xy[i] + nrm[i] * wid[i] * 0.2 - tng[i] * wid[i] * 0.2
            c.drawCircle(float(q_[0]), float(q_[1]), max(0.6, wid[i] * 0.13), paint(speck, 0.45, None, None, max(0.5, wid[i] * 0.07)))
    c.restore()
    hw = (wid * 0.5)[:, None]
    pencil_draw(c, xy - nrm * hw, np.full(len(xy), 1.1), rg, ink, oa, 0.45, 0.05)
    pencil_draw(c, xy + nrm * hw, np.full(len(xy), 0.75), rg, ink, oa * 0.75, 0.45, 0.10)


def claw(c, spec, w, body, lit, F=FR, seed=0, side=1.0, ink=INKB, la=0.7):
    """A curved pointed claw (root -> tip): broad at the root, a needle at the tip, a pale line on its outer curve."""
    q = K(spec, F)
    wa = D(w, F)
    xy, _ = spline_xy(q, step=1.0)
    wid = wprofile(xy, wa, 1.0, 0.0, 0.06)
    tng, nrm, t, _ = _frame(xy)
    nrm = nrm * side
    po = skia.Path()
    ribbon(po, xy, wid + 1.4)
    c.drawPath(po, paint(ink, 0.9, None, None, 0.35))
    pb = skia.Path()
    ribbon(pb, xy, wid)
    c.drawPath(pb, paint(body, 1.0, None, None, 0.25))
    m = max(3, int(len(xy) * 0.8))
    pl = skia.Path()
    ribbon(pl, (xy + nrm * (wid * 0.26)[:, None])[:m], np.maximum(wid * 0.26, 0.45)[:m])
    c.drawPath(pl, paint(lit, la, None, None, 0.35))


# ----------------------------------------------------------------------------- the lower hand (400 px)
HANDB = ("1500,588 1530,570 1566,560 1606,564 1642,580 1668,606 1684,644 1688,692 1676,734 1652,764 1620,780 1592,772 "
         "1568,750 1556,726 1546,704 1530,686 1514,668 1504,646 1500,618")
# (spine with widths, body, shaded-side alpha) root -> tip.  Drawn in this order: the thumb and the three short
# fingers below, the four that hang from the long forms (their roots go under them), later the two long forms.
HANG_FINGERS = (
    ("1656,734,26 1632,758,24 1604,777,20 1578,790,15 1558,798,10 1546,800,5", "#534643", 0.4),
    ("1584,712,16 1575,734,13 1567,752,10 1562,766,5", "#7b6f6e", 0.5),
    ("1568,704,16 1557,728,14 1549,750,10 1545,766,5", "#7b6f6e", 0.4),
    ("1552,694,18 1538,718,16 1529,742,13 1524,764,8 1522,780,4.5", "#7b6f6e", 0.3),
    ("1466,640,20 1462,664,18 1460,686,16 1459,708,13 1460,728,9 1464,744,4.5", "#746160", 0.3),
    ("1446,646,22 1436,668,20 1428,690,17 1420,712,13 1413,734,9 1408,752,4.5", "#62413c", 0.25),
    ("1452,646,18 1428,660,17 1408,672,15 1392,688,11 1382,704,7 1376,716,4", "#7d6164", 0.3),
    ("1414,614,14 1400,624,13 1386,636,11 1374,650,8 1366,664,4", "#6e5755", 0.3))
# the lower one is the broad dark form of the painting, the upper one lies along its top
LONG_FINGERS = (("1566,622,46 1522,620,38 1486,617,28 1456,613,20 1434,611,12 1416,609.5,5", "#4c3b3a", 0.35),
                ("1566,592,30 1520,595,23 1482,599,17 1450,602,13 1426,605,9 1408,606.5,5", "#5b4a49", 0.3))
LOW_CLAWS = (("1560,797 1550,801 1543,800 1537,793", 9), ("1563,762 1560,773 1560,783", 7), ("1546,762 1543,773 1542,784", 7),
             ("1523,776 1521,787 1522,799", 7), ("1461,730 1463,742 1468,750", 7), ("1412,738 1408,750 1407,762", 7),
             ("1381,706 1376,716 1373,727", 6), ("1367,662 1362,688 1361,712", 4.5), ("1420,609.5 1403,609 1386,613", 7),
             ("1412,606.5 1395,605 1378,608", 7))


def ryuk5_claws(c):
    with layer(c, blur=1.4):
        _claws5(c)


def _claws5(c):
    # the dark haze only behind the back of the hand (it lay over the lit fingers and the fan before the tone pass)
    wash(c, "1500,580 1570,560 1660,596 1704,700 1664,804 1580,800 1530,740 1500,680", "#1c1616", a=0.3, blur=12, **KR)
    for i, (spec, body, sa) in enumerate(HANG_FINGERS):
        finger(c, spec, body, "#7d6b6b", F=FR, seed=("low", i), side=-1.0 if i == 0 else 1.0, ink=INKH, la=0.5, oa=0.55, sa=sa * 0.4,
               speck="#7d6b6b", lw=0.2, ow=1.2)
    # the back of the hand over their roots: dark, fuzzy, a few knuckle lights, tendons
    hb = P(HANDB, FR)
    c.drawPath(hb, paint(shader=lin(A(1510, 596, FR), A(1620, 700, FR), ["#745f5b", "#55524e", "#383533"]), blur=3.5))
    with clip(c, hb):
        bloom(c, hb, "r5hand", ["#1c1818", "#5a554e", "#141010", "#46413c"], 34, size=(6, 16), a=(0.06, 0.16), blur=3.5, F=FR)
        wash(c, "1600,650 1640,640 1668,670 1664,710 1630,724 1604,700", "#151211", a=0.25, blur=9, **KR)
        for s_, a_ in (("1592,594 1602,590 1610,598 1604,608 1594,606", 0.6), ("1564,576 1574,572 1580,580 1572,588", 0.45),
                       ("1644,624 1654,622 1658,632 1650,638", 0.4), ("1580,724 1590,720 1596,730 1588,738", 0.55)):
            wash(c, s_, "#a39a94", a=a_, blur=2.6, **KR)
        pencils(c, [("1556,604 1584,614 1614,636 1640,668", 1.3, 0.6), ("1552,632 1578,642 1606,664 1628,696", 1.3, 0.55),
                    ("1530,668 1556,680 1586,702 1606,730", 1.2, 0.5), ("1596,596 1622,610 1648,634 1664,664", 1.1, 0.45),
                    ("1560,700 1584,716 1604,742", 1.1, 0.5), ("1626,588 1634,580 1642,588 1634,594 1626,588", 0.9, 0.5)], 1.2, INKH, **KR)
    # fur: hatching that follows the fingers' direction, over the back and out past its lower edge
    scumble(c, P("1500,640 1560,606 1660,636 1692,720 1644,792 1574,782 1530,724", FR), "r5fur", 118, 150,
            ["#15110f", "#2a2420", "#3a3430"], a=0.35, length=(D(12, FR), D(30, FR)), width=(0.5, 1.3), jitter=24, bend=(-0.2, 0.2),
            clip_to=P("1440,560 1720,560 1720,820 1440,820", FR))
    pencil(c, "1500,588 1530,570 1566,560 1606,564 1642,580 1668,606 1684,644", 1.4, INKH, a=0.6, **KR)
    for i, (spec, body, sa) in enumerate(LONG_FINGERS):
        finger(c, spec, body, "#7d6b6b", F=FR, seed=("long", i), side=-1.0, ink=INKH, la=0.45, oa=0.55, sa=sa * 0.4, speck="#7d6b6b", lw=0.18, ow=1.2)
    for s_ in ("1422,626 1432,623 1440,630 1436,640 1426,638", "1443,640 1451,638 1455,645 1450,651 1444,648", "1396,614 1404,611 1410,618 1404,626 1397,622"):
        wash(c, s_, "#7d5c5c", a=0.8, blur=2.0, **KR)
    wash(c, "1540,574 1580,566 1600,600 1594,632 1556,636 1538,612", "#473c3a", a=0.7, blur=6, **KR)
    for i, (spec, w_) in enumerate(LOW_CLAWS):
        claw(c, spec, w_, "#473c3a", "#7d6b6b", F=FR, seed=i, side=1.0, ink=INKH, la=0.4)
    # the tail-like arc below
    L(c, "1465,845 1480,870 1510,889 1560,898 1610,893 1642,880", 8, "#2e211c", a=0.95, F=FR, w0=0.6, w1=0.8)
    pencil(c, "1470,848 1486,869 1512,884 1560,892 1606,888", 2.0, "#7a6a5c", a=0.6, **KR)


# ----------------------------------------------------------------------------- the ruff (400 px)
B_T = ("#86788a", "#8a7286", "#826c80", "#78606e", "#725c70")
B_D = ("#564455", "#54465b", "#4c4456", "#4d4358", "#3b3346", "#2e2838", "#231e2e")
# (spine root -> tip, width, body, rim alpha, prongs)
ROW_S = (("1438,250 1416,256 1398,269", 10, "#5a4658", 0.45, 2), ("1426,286 1405,295 1388,311", 11, "#5a4658", 0.45, 2),
         ("1420,320 1400,332 1385,350", 10, "#5e4a5c", 0.5, 3), ("1432,348 1416,364 1405,385", 11, "#5a4658", 0.4, 2),
         ("1447,382 1433,400 1425,421", 10, "#564356", 0.4, 2), ("1470,408 1458,428 1453,449", 10, "#564356", 0.35, 2))
ROW_C = (("1566,446 1557,478 1541,504 1521,527 1498,545", 30, "#6a5266", 0.35, 3),
         ("1552,424 1538,458 1519,490 1497,517 1474,534", 32, "#6e566a", 0.4, 3),
         ("1540,404 1521,432 1499,458 1475,480 1449,497", 29, "#725a6e", 0.5, 3))
ROW_D = (("1762,290 1774,314 1780,340 1777,362", 22, B_D[6], 0.22, 2), ("1740,304 1752,330 1759,360 1760,390", 27, B_D[5], 0.28, 3),
         ("1712,298 1722,330 1728,362 1727,388", 33, B_D[4], 0.32, 2), ("1686,308 1692,338 1697,372 1697,408", 28, B_D[3], 0.36, 3),
         ("1658,298 1661,334 1663,368 1659,398", 34, B_D[2], 0.4, 2), ("1631,306 1631,338 1630,374 1625,410", 27, B_D[1], 0.45, 3),
         ("1604,298 1600,332 1597,366 1596,398", 30, B_D[0], 0.5, 2))
ROW_U = (("1733,266 1745,288 1755,308", 20, B_D[5], 0.25, 2), ("1703,262 1711,290 1716,322", 26, B_D[4], 0.3, 2),
         ("1676,266 1680,290 1685,312", 23, B_D[3], 0.34, 3), ("1647,258 1646,290 1650,326", 28, B_D[2], 0.38, 2),
         ("1620,262 1617,288 1617,312", 23, B_D[1], 0.42, 2), ("1594,254 1589,284 1586,313 1589,338", 25, B_D[0], 0.5, 3))
ROW_T = (("1540,210 1506,206 1476,208 1452,216 1436,227", 11, "#53464f", 0.3, 2),             # the top one first
         ("1548,224 1508,220 1466,225 1428,238 1396,258 1376,280", 14, "#736872", 0.45, 3),
         ("1550,238 1512,238 1476,246 1446,258 1424,273", 13, "#6c5d65", 0.5, 2),
         ("1552,250 1512,254 1470,264 1430,281 1394,305 1368,330 1358,346", 18, B_T[1], 0.8, 3),
         ("1548,264 1510,272 1476,282 1448,292 1422,300 1398,304", 12, B_T[2], 0.65, 2),
         ("1546,280 1504,290 1464,306 1430,328 1402,354 1384,380 1378,396", 17, B_T[2], 0.75, 3),
         ("1548,294 1514,306 1484,320 1458,338 1440,357", 12, B_T[3], 0.55, 2),
         ("1546,302 1508,318 1474,340 1446,368 1426,400 1416,428 1416,444", 15, B_T[3], 0.7, 2))
ROW_A = (("1544,308 1516,330 1494,356 1478,384 1470,410 1467,431", 13, B_T[3], 0.6, 3),
         ("1548,314 1526,340 1508,366 1496,389", 11, B_T[4], 0.5, 2),
         ("1540,330 1520,356 1506,386 1500,414 1502,441", 13, B_T[4], 0.6, 2),
         ("1500,352 1477,372 1459,398 1451,424 1452,445", 10, "#5a404e", 0.5, 2))
ROW_B = (("1572,276 1550,298 1534,326 1524,356 1519,386 1521,412", 12, "#5f4f62", 0.9, 2),
         ("1584,284 1564,310 1550,342 1544,374 1545,404 1551,428", 15, "#5a4a5c", 0.8, 3),
         ("1594,290 1576,322 1563,360 1555,400 1553,436 1557,466 1566,490", 17, "#584757", 0.85, 2))
ROW_X = (("1522,262 1492,286 1468,316 1453,346", 10, "#644f60", 0.65, 2), ("1562,300 1549,330 1529,354 1505,373", 10, "#5a4658", 0.55, 2),
         ("1502,244 1470,238 1440,240 1414,248", 9, "#665764", 0.5, 2), ("1596,318 1612,350 1620,384 1616,412", 11, "#4f4458", 0.4, 2),
         ("1520,392 1500,418 1488,446 1486,470", 11, "#564354", 0.45, 3), ("1470,296 1448,318 1436,346 1434,368", 9, "#614a55", 0.55, 2),
         ("1668,300 1650,330 1640,362 1640,388", 10, "#463e52", 0.35, 2))
ROW_E = (("1584,232 1576,250 1563,267", 12, "#463e52", 0.3, 2), ("1603,236 1599,256 1592,276", 13, "#403a4c", 0.28, 2),
         ("1624,244 1624,263 1620,282", 13, "#3a3647", 0.25, 2), ("1648,248 1652,267 1654,287", 13, "#342f40", 0.22, 2),
         ("1672,206 1676,227 1685,248 1690,266", 16, "#3a3446", 0.55, 2), ("1695,208 1703,229 1714,249 1721,266", 16, "#2c2838", 0.5, 3),
         ("1719,212 1731,231 1746,248", 15, "#30293e", 0.4, 2), ("1743,216 1759,233 1776,246", 14, "#25202e", 0.3, 2),
         ("1767,222 1785,235 1802,246", 12, "#1a1724", 0.22, 2))


def ryuk5_ruff(c):
    with layer(c, blur=1.4):
        _ruff5(c)


def _ruff5(c):
    core = P(CORE, FR)
    c.drawPath(core, paint(shader=lin(A(1450, 450, FR), A(1770, 320, FR), ["#665264", "#584a5e", "#3e364a", "#221d2c"]), blur=2.5))
    pool(c, core, INKM, w=5, a=0.5, blur=1.8)
    fill(c, P(UNDER, F4), "#5e4e5e", a=0.96, blur=2.0)
    # the fan seen in the gap between rows A and B (a pink triangle)
    fill(c, P("1498,338 1520,334 1524,392 1508,398 1494,372", FR), "#875e66", a=0.95, blur=1.2)
    pencil(c, "1500,350 1512,362 1518,384", 1.2, "#3a2428", a=0.6, **KR)
    # the dark between the body's right end and the trunk (the fan showed through here)
    wash(c, "1680,396 1740,384 1764,340 1800,328 1812,420 1790,470 1740,488 1690,470 1672,430", "#423c48", a=0.95, blur=5, **KR)
    n = 0
    for row, lit, sh in ((ROW_S, 1.0, 0.22), (ROW_C, 1.0, 0.2), (ROW_D, 1.0, 0.3), (ROW_U, 1.0, 0.3), (ROW_T, 1.0, 0.15),
                         (ROW_A, 1.0, 0.18), (ROW_X, 1.0, 0.22), (ROW_B, 1.0, 0.2), (ROW_E, 1.0, 0.4)):
        for spec, w, body, ra, split in row:
            soft = row is ROW_D or row is ROW_U          # the body's feathers lie flat and close: low contrast (tone pass)
            quill(c, spec, w, body, F=FR, seed=n, lit=lit, ra=ra * (0.3 if soft else 0.85), split=split, shade=0.16 if soft else sh,
                  oa=0.38 if soft else 0.7, rootsh=0.1 if soft else 0.3,
                  notch=3 if (row is ROW_T or row is ROW_B or row is ROW_C) else 2,
                  rw=1.8 if (row is ROW_T or row is ROW_B) else 1.0,
                  tipdark=0.08 if (row is ROW_D or row is ROW_U) else 0.0,
                  vane=0.4 if (row is ROW_T or row is ROW_A or row is ROW_S or row is ROW_B) else 0.16)
            n += 1
    # watercolour over the pencil: a pale lavender glaze where the light falls on the left, a dark violet one at the
    # right; two restated pencil lines along the main rhythm of the ruff
    wash(c, "1400,230 1500,210 1560,240 1570,330 1540,420 1470,440 1410,380 1380,300", "#b8a8c6", a=0.15, blur=14, **KR)
    wash(c, "1700,250 1800,240 1800,400 1720,410 1680,330", "#0c0a14", a=0.3, blur=14, **KR)
    wash(c, "1580,246 1640,244 1652,270 1600,278", "#3a3647", a=0.22, blur=8, **KR)
    wash(c, "1640,246 1700,240 1742,262 1722,286 1660,288 1630,270", "#2e2637", a=0.3, blur=8, **KR)
    wash(c, "1590,292 1640,286 1700,292 1724,330 1716,388 1640,398 1596,394 1584,340", "#54465b", a=0.5, blur=10, **KR)
    pencil(c, "1596,288 1578,322 1565,360 1557,400 1555,436 1559,466 1568,490", 1.1, INKM, a=0.5, restate=0.7, **KR)
    pencil(c, "1552,234 1510,233 1470,240 1438,251 1408,267", 1.0, INKM, a=0.45, restate=0.7, **KR)
    # the body's lower edge, the pink wedge, hatching in the darks at the right and under the collar
    pencils(c, [("1602,405 1660,407 1722,399 1766,379", 1.6, 0.6), ("1640,380 1668,392 1700,394", 1.1, 0.4)], 1.4, INKM, **KR)
    w_ = P("1655,396 1668,384 1680,374 1690,367 1691,378 1684,392 1670,399", FR)
    fill(c, w_, "#7c6a72", blur=0.6)
    pencil(c, "1657,394 1669,383 1681,373 1690,367", 1.6, "#a4969c", a=0.8, **KR)
    pencil(c, "1655,396 1670,399 1684,392 1691,378", 1.1, INKM, a=0.7, **KR)
    scumble(c, P("1690,262 1790,250 1800,340 1770,392 1700,404 1680,330", FR), "r5ruffR", 62, 70, [INKM, "#0f0c16"], a=0.4,
            length=(D(10, FR), D(24, FR)), width=(0.4, 0.9), jitter=12)
    scumble(c, P("1560,246 1690,240 1700,268 1640,282 1570,276", FR), "r5ruffU", 78, 44, [INKM], a=0.22,
            length=(D(8, FR), D(18, FR)), width=(0.4, 0.8), jitter=14)


# ----------------------------------------------------------------------------- hair (440 px)
def spike5(c, spec, w, rim, ra, F=F4, seed=0, lit=-1.0):
    """One stiff hair spike as a two-tone blade: the lit half a cool grey, the other half black, broad at the root
    and a needle at the tip, a thin pale line on the lit edge."""
    q = K(spec, F)
    wa = D(w, F)
    xy, _ = spline_xy(q, step=1.5)
    wid = wprofile(xy, wa * 1.45, 1.0, 0.0, 0.08)
    tng, nrm, t, _ = _frame(xy)
    nrm = nrm * lit
    rg = rng_for("s08spike5", seed)
    pl = skia.Path()
    ribbon(pl, xy + nrm * (wid * 0.22)[:, None], wid * 0.56)
    c.drawPath(pl, paint(rim, ra, None, None, 1.1))
    pb = skia.Path()
    ribbon(pb, xy - nrm * (wid * 0.22)[:, None], wid * 0.6)
    c.drawPath(pb, paint("#040212", 0.7, None, None, 0.5))
    pencil_draw(c, xy + nrm * (wid * 0.48)[:, None], np.full(len(xy), 0.6), rg, mix(rim, "#9a9cae", 0.45), ra * 0.55, 0.25, 0.12)
    pencil_draw(c, xy - nrm * (wid * 0.05)[:, None], np.full(len(xy), 0.6), rg, "#05040a", 0.7, 0.25, 0.06)


SPIKES5 = (("1397,150 1392,124 1390,98 1393,70", 12, "#3a3a44", 0.8), ("1412,144 1415,108 1420,72 1428,34", 16, "#4a4b56", 0.9),
           ("1404,148 1400,128 1401,108", 8, "#34343e", 0.7), ("1428,138 1438,104 1452,70 1470,42 1490,24", 14, "#3e3e4a", 0.8),
           ("1420,140 1424,120 1430,102", 8, "#3a3a46", 0.6), ("1442,140 1462,108 1492,84 1524,68", 15, "#33324a", 0.75),
           ("1454,148 1484,132 1516,122 1546,120", 11, "#262338", 0.6), ("1504,118 1514,84 1530,50 1548,26", 13, "#1e1b30", 0.5),
           ("1556,118 1562,82 1574,48 1588,22", 13, "#1e1b30", 0.55), ("1604,128 1608,98 1614,62 1623,22", 15, "#33353f", 0.8),
           ("1634,116 1640,84 1650,52 1662,20", 13, "#2a2c38", 0.7), ("1660,114 1680,88 1706,62 1736,40", 13, "#262836", 0.65),
           ("1668,118 1700,96 1740,78 1790,60 1822,52", 16, "#2c2e3c", 0.75), ("1688,132 1730,116 1776,106 1824,98", 13, "#232432", 0.6),
           ("1716,142 1752,134 1790,132", 10, "#1c1b2c", 0.5))


# ----------------------------------------------------------------------------- the head (400 px)
SKULL5 = ("1492,84 1498,75 1510,72 1524,75 1536,80 1546,88 1552,100 1556,116 1559,132 1562,148 1566,160 1570,168 1562,180 "
          "1550,190 1536,196 1522,199 1511,199 1502,196! 1498,188 1495,180 1493,173 1491,167! 1484,163! 1487,154 1493,144 "
          "1493,134 1491,122 1488,110! 1490,101 1491,92")
EAR5 = "1559,133 1562,123 1567,115 1576,108! 1583,119 1589,131 1592,146 1591,160 1586,170 1579,176! 1573,172 1575,162 1571,150 1563,142"
DROP5 = "1554,206! 1560,202 1566,204 1570,209! 1572,218 1569,227 1564,234 1560,239! 1556,233 1551,226 1549,217 1550,210"
BEAD5 = "1612,227! 1620,208! 1640,191! 1658,195! 1669,212! 1667,232! 1654,246! 1632,246! 1616,238!"
ARM5 = "1612,124,8 1634,133,11 1656,146,13 1680,158,13 1702,165,13 1722,173,12 1738,184,12 1750,196,13"
PALM5 = "1738,190 1744,181 1756,177 1768,179 1775,187 1776,199 1769,208 1756,211 1744,206"
UP_FINGERS = (("1769,190,11 1775,175,10 1781,161,9 1786,150,7.4 1789,142,5.6", "#30313c"),     # (1652,196)
              ("1762,187,11.5 1766,170,10.6 1768,155,10 1766,145,8.6 1762,140,6", "#323243"),  # (1640,216)
              ("1754,186,12 1755,167,11 1754,150,10.2 1751,136,8.2 1749,128,6", "#2f2f43"),    # (1626,222)
              ("1746,190,12 1740,173,10.8 1735,157,10 1731,145,8 1729,137,5.8", "#262639"),    # (1618,214)
              ("1742,200,10.5 1734,194,9.4 1727,186,7.8 1723,179,5.6", "#252532"))             # (1612,196)
UP_CLAWS = (("1789,144 1792,136 1797,129", 6.2), ("1763,141 1757,138 1753,141", 6.2), ("1749,130 1747,120 1748,112", 6.6),
            ("1729,139 1725,130 1725,122", 6.4), ("1723,181 1719,174 1718,166", 6.0))
# short black feathers along the raised arm (its wing edge): roots on the arm
ROW_W = (("1640,134 1656,128 1672,127", 8, "#1c1a28"), ("1664,146 1682,138 1700,137", 8, "#1e1c2a"), ("1690,160 1708,151 1726,150", 8, "#201e2c"),
         ("1632,136 1640,152 1652,168 1664,179", 11, "#1a1826"), ("1650,146 1660,162 1674,176 1688,185", 12, "#1c1a28"),
         ("1668,156 1680,170 1696,182 1712,189", 12, "#1e1c2a"), ("1688,162 1700,176 1716,188 1730,197", 11, "#201e2c"),
         ("1708,168 1718,182 1730,194 1742,205", 10, "#22202e"), ("1724,176 1730,190 1738,202 1746,213", 9, "#232130"))


def ryuk5_head(c):
    with layer(c, blur=1.1):          # tone pass: softer, but the eye and the profile must stay readable
        _head5(c)


def _head5(c):
    wash(c, "1404,150 1400,90 1420,40 1470,20 1530,30 1560,70 1550,116 1500,126 1450,140", "#181323", a=1.0, blur=10, **K4)
    wash(c, "1600,128 1610,60 1660,24 1740,30 1830,60 1830,110 1740,140 1660,126", "#1c1e30", a=0.9, blur=12, **K4)
    hx, hy = A(1520, 120, FR)
    h_ = Hatch("r5hair")
    h_.add(P(NIGHT, F4), 300, lambda x, y: np.degrees(np.arctan2(y - hy, x - hx)), length=(D(14, FR), D(44, FR)), width=(0.5, 1.2),
           jitter=9, bend=(-0.08, 0.08))
    h_.draw(c, ["#1b1932", "#24223c", "#15132a"], a=0.55, clip_to=P(NIGHT, F4))
    for i, (spec, w, rim, a_) in enumerate(SPIKES5):
        spike5(c, spec, w, rim, min(1.0, a_ * 1.15), seed=i)
    # the black mass they grow from: over the crown and behind the ear
    wash(c, "1500,70 1530,62 1560,72 1586,96 1600,124 1604,160 1592,186 1574,176 1560,150 1550,110 1530,84", "#161123", a=0.9, blur=3, **KR)
    # ---- the raised forearm with short black feathers along it, the hand bent up at the wrist
    for i, (spec, w, body) in enumerate(ROW_W):
        quill(c, spec, w, body, F=FR, seed=("w", i), rim="#3e384a", ra=0.5, split=2, notch=2, ink="#05040a", shade=0.5, vane=0.10, rw=0.9)
    P_, C, E = K(ARM5, FR)
    xy, u = spline_xy((P_, C, E), step=1.2)
    wid = np.interp(u, np.arange(len(E), dtype=float), E)
    tng, nrm, t, _ = _frame(xy)
    po = skia.Path()
    ribbon(po, xy, wid + 2.0)
    c.drawPath(po, paint(INKB, 0.85, None, None, 0.6))
    pb = skia.Path()
    ribbon(pb, xy, wid)
    c.drawPath(pb, paint("#211e2a", 1.0, None, None, 0.4))
    with clip(c, pb):
        pl = skia.Path()
        ribbon(pl, xy - nrm * (wid * 0.24)[:, None], np.maximum(wid * 0.42, 0.8))
        c.drawPath(pl, paint("#3e384a", 0.85, None, None, 1.0))
        # hatching along the under side of the arm (strokes run with the arm)
        scumble(c, pb, "r5arm", 26, 46, [INKB], a=0.5, length=(D(6, FR), D(12, FR)), width=(0.35, 0.6), jitter=10)
    rg = rng_for("s08arm5")
    pencil_draw(c, xy + nrm * (wid * 0.5)[:, None], np.full(len(xy), 1.0), rg, INKB, 0.9, 0.4, 0.05)
    pencil_draw(c, xy - nrm * (wid * 0.5)[:, None], np.full(len(xy), 0.7), rg, INKB, 0.6, 0.4, 0.10)
    pencils(c, [("1700,160 1716,166 1730,174", 0.7, 0.5), ("1660,144 1676,152 1690,156", 0.7, 0.4)], 0.7, INKB, **KR)   # sinew lines
    finger(c, UP_FINGERS[0][0], UP_FINGERS[0][1], "#464856", F=FR, seed=("up", 0), side=-1.0, ink=INKB, la=0.95, oa=0.6, sa=0.15, lw=0.5, ow=1.4, wk=1.2)
    claw(c, UP_CLAWS[0][0], UP_CLAWS[0][1], "#23222e", "#464856", F=FR, seed=0, side=-1.0, la=0.4)
    # the back of the hand: a wedge from the wrist to the knuckles, lit along its upper left
    pm = P(PALM5, FR)
    c.drawPath(pm, paint("#333142", 1.0, None, None, 1.0))
    with clip(c, pm):
        scumble(c, P("1752,192 1776,188 1776,202 1766,210 1752,208", FR), "r5palm", 80, 12, [INKB], a=0.5,
                length=(D(5, FR), D(9, FR)), width=(0.35, 0.6), jitter=10)
        pencils(c, [("1748,200 1750,190 1754,182", 0.6, 0.5), ("1758,202 1760,192 1763,183", 0.6, 0.5), ("1767,202 1768,193 1770,186", 0.6, 0.45)],
                0.6, INKB, **KR)                                                                 # tendons to the knuckles
    for i in (1, 2, 3, 4):
        spec, body = UP_FINGERS[i]
        finger(c, spec, body, "#464856", F=FR, seed=("up", i), side=-1.0, ink=INKB, la=1.0, oa=0.6, sa=0.15, lw=0.5, ow=1.4, wk=1.2)
        claw(c, UP_CLAWS[i][0], UP_CLAWS[i][1], "#23222e", "#464856", F=FR, seed=i, side=-1.0, la=0.4)
    # ---- neck band, cord, bead
    fill(c, P("1576,192 1594,186 1614,187 1630,193 1620,212 1604,219 1586,214 1576,203", FR), "#53424f", a=0.95, blur=1.0)
    fill(c, P("1582,194 1598,189 1612,191 1606,200 1590,203", FR), "#6a5462", a=0.5, blur=1.2)
    pencils(c, [("1578,203 1588,213 1604,218 1620,211", 1.1, 0.6), ("1578,192 1594,187 1614,188", 0.9, 0.45)], 1.0, INKB, **KR)
    L(c, "1643,186 1631,199 1620,213 1611,227", 3.4, "#150f17", a=0.9, w0=0.5, w1=0.6, **KR)
    bd = P(BEAD5, FR)
    c.drawPath(bd, paint(INKB, 0.8, None, None, 0.6, style="stroke", w=2.2))
    c.drawPath(bd, paint(shader=lin(A(1620, 200, FR), A(1666, 244, FR), ["#8e8090", "#746777", "#504a58", "#322e3c"]), blur=0.4))
    with clip(c, bd):
        fill(c, P("1617,217! 1627,203 1640,194! 1647,201 1639,213 1627,224!", FR), "#aa9eac", a=0.35, blur=1.0)    # the lit facet
        fill(c, P("1646,202! 1660,199 1667,211! 1657,220 1645,214!", FR), "#5c5666", a=0.7, blur=0.6)             # the far facet
        fill(c, P("1638,224! 1645,214 1657,220! 1660,236 1650,246 1638,246!", FR), "#3a3542", a=0.6, blur=0.8)     # the under facet
        fill(c, P("1629,224! 1633,221 1637,226! 1634,232 1629,230", FR), "#211b27", blur=0.4)                      # the nick
        scumble(c, P("1638,220 1668,210 1669,238 1652,247 1630,244", FR), "r5bead", 60, 30, [INKB], a=0.5,
                length=(D(5, FR), D(11, FR)), width=(0.35, 0.6), jitter=8)
    pencils(c, [("1612,227 1616,214 1626,201 1640,191", 1.2, 0.85), ("1640,191 1652,192 1662,198 1668,210 1669,226", 0.9, 0.6),
                ("1669,226 1664,238 1654,246 1640,247 1626,243 1616,236 1612,227", 1.2, 0.85), ("1640,194 1646,202 1645,214 1638,224", 0.7, 0.5),
                ("1627,224 1639,213 1657,220", 0.7, 0.4), ("1645,214 1650,228 1648,244", 0.6, 0.4)], 1.0, INKB, **KR)
    # ---- the head: a dark skull in near profile; only narrow planes catch the light
    sk = P(SKULL5, FR)
    c.drawPath(sk, paint(shader=lin(A(1492, 130, FR), A(1564, 138, FR), ["#443f4a", "#39333d", "#1c1921", "#161123"]), blur=0.5))
    with clip(c, sk):
        wash(c, "1491,91 1497,82 1508,80 1522,83 1533,88 1532,100 1529,113 1521,118 1508,111 1496,108 1490,104", "#5b5761", a=0.95, blur=2.4, **KR)
        wash(c, "1516,94 1527,90 1533,97 1530,110 1527,124 1529,136 1522,134 1518,122 1516,106", "#5e5a65", a=0.8, blur=2.2, **KR)
        wash(c, "1490,85 1500,77 1514,75 1530,79 1538,85 1524,85 1508,83 1496,87", "#3a363e", a=0.7, blur=1.6, **KR)
        L(c, "1514,75 1514,88 1515,100 1516,110", 2.2, "#3a363e", a=0.35, w0=0.8, w1=0.3, peak=0.2, blur=1.2, **KR)          # a faint lock
        L(c, "1541,84 1542,100 1546,118 1552,136", 5.0, "#161123", a=0.8, w0=0.8, w1=0.3, peak=0.2, blur=0.8, **KR)
        # the eye socket under the heavy brow
        fill(c, P("1490,110 1500,109 1510,111 1517,116 1518,128 1514,137 1505,140 1496,138 1492,131 1490,119", FR), "#1c1016", blur=1.0)
        fill(c, P("1509,139! 1518,136 1528,138 1537,143! 1528,148 1519,152 1512,150! 1508,145", FR), "#716a70", a=0.9, blur=1.3)
        # the hollow cheek under it, the jaw's side plane
        fill(c, P("1512,153 1524,154 1536,150 1544,158 1546,172 1538,182 1524,185 1516,177 1512,165", FR), "#3a3642", a=0.6, blur=1.0)
        wash(c, "1518,157 1530,155 1538,161 1540,172 1532,180 1522,178", "#17121a", a=0.45, blur=2.0, **KR)
        fill(c, P("1522,191 1536,185 1548,177 1558,167 1565,158 1570,166 1561,180 1549,190 1536,196 1524,198", FR), "#302933", a=0.85, blur=1.0)
        # the nostril hollow behind the ridge of the nose
        fill(c, P("1496,147 1504,151 1509,160 1505,164 1496,162 1491,157", FR), "#151015", a=0.9, blur=0.6)
        # the chin and lower lip under the mouth
        fill(c, P("1492,170 1499,173 1507,178 1515,183 1524,188 1534,190 1528,197 1518,199 1510,199 1502,196 1498,188 1495,180", FR),
             "#3e3038", a=0.95, blur=0.6)
        fill(c, P("1496,179 1502,182 1509,188 1506,194 1500,189", FR), "#5c4a52", a=0.5, blur=0.8)
        # the mouth: a dark slit that runs back along the jaw
        fill(c, P("1493,167.5 1499,169 1507,171.5 1514,175 1518,180.5 1525,185 1533,187 1524,187.8 1514,184 1505,179 1497,174.5", FR),
             "#0d080c", a=0.95, blur=0.35)
    # the eye: small, deep red, glowing
    ex, ey = A(1503.2, 123.0, FR)
    with glow_layer(c, 3.2, 0.6):
        fill(c, ellipse(ex, ey, D(5.4, FR), D(9.0, FR)), "#8e1828")
    fill(c, ellipse(ex, ey, D(4.2, FR), D(8.2, FR), -5), "#74222f", blur=0.6)
    fill(c, ellipse(ex + 0.3, ey - 0.6, D(2.6, FR), D(5.6, FR), -5), "#a82c40", blur=0.6)
    fill(c, ellipse(ex + 0.5, ey - 2.0, D(1.2, FR), D(2.4, FR), -5), "#dc6676", a=0.75, blur=0.5)
    wash(c, "1487,105 1498,104 1510,107 1519,113 1521,123 1512,116 1500,112 1489,111", "#30292f", a=0.9, blur=1.8, **KR)
    L(c, "1495.5,138 1493,147 1489,155 1485.5,162", 3.4, "#4d3f47", a=0.95, w0=0.5, w1=0.8, peak=0.7, **KR)
    L(c, "1485.5,163 1489,165 1493,166", 2.0, "#4d3f47", a=0.8, w0=0.8, w1=0.6, **KR)
    L(c, "1493.5,165.6 1499,166.6 1505,168 1512,170.6 1516,174", 2.2, "#544d50", a=0.9, w0=0.8, w1=0.5, **KR)
    for x_, y_ in ((1496.5, 166.9), (1500.5, 167.8), (1504.5, 168.8), (1508.5, 170.2), (1512.5, 171.8)):
        fill(c, P("%g,%g! %g,%g! %g,%g!" % (x_ - 1.1, y_ - 0.2, x_ + 1.1, y_ + 0.4, x_ - 0.1, y_ + 2.6), FR), "#544d50", a=0.8, blur=0.3)
    # pencil contours: forehead, socket, nose, mouth, chin and jaw; hatching in the hollow cheek and at the side
    pencils(c, [("1492,84 1491,92 1490,101 1488,110", 1.3, 0.7), ("1488,110 1491,122 1493,134 1493,144", 1.1, 0.6),
                ("1493,144 1487,154 1484,163", 1.2, 0.8), ("1484,163 1491,167 1493,173 1495,180 1498,188 1502,196", 1.2, 0.7),
                ("1502,196 1511,199 1522,199 1536,196 1550,190 1562,180 1570,168", 1.2, 0.5),
                ("1492,84 1498,75 1510,72 1524,75 1536,80", 1.0, 0.3), ("1518,129 1514,138 1505,141 1496,139", 0.9, 0.5),
                ("1509,139 1518,136 1528,138 1537,143", 0.8, 0.5), ("1525,185 1533,187 1541,185 1547,179", 0.9, 0.7)], 1.2, INKB, **KR)
    pencil(c, "1508.5,115 1510.5,123 1508.5,132", 0.7, "#6e6874", a=0.5, **KR)                 # the eyeball's back rim
    scumble(c, P("1516,154 1542,154 1548,172 1538,184 1522,184", FR), "r5cheek", 62, 30, [INKB], a=0.3,
            length=(D(6, FR), D(12, FR)), width=(0.35, 0.6), jitter=8)
    scumble(c, P("1536,96 1556,104 1562,150 1546,152 1538,128", FR), "r5side", 80, 30, [INKB], a=0.3,
            length=(D(6, FR), D(14, FR)), width=(0.35, 0.6), jitter=8)
    scumble(c, P("1497,178 1512,186 1530,190 1524,197 1508,196 1500,188", FR), "r5chin", 30, 14, [INKB], a=0.25,
            length=(D(5, FR), D(9, FR)), width=(0.3, 0.5), jitter=8)
    # ---- the pointed ear with its slit; the jaw's lit rim from the ear towards the chin
    e_ = P(EAR5, FR)
    c.drawPath(e_, paint(INKB, 0.8, None, None, 0.6, style="stroke", w=2.0))
    c.drawPath(e_, paint(shader=lin(A(1562, 124, FR), A(1592, 170, FR), ["#22212b", "#3c3b47", "#2e2d38"]), blur=0.4))
    with clip(c, e_):
        fill(c, P("1577,142 1584,138 1589,147 1589,160 1584,168 1579,165 1578,154", FR), "#5d5868", a=0.85, blur=1.2)
        fill(c, P("1564,135 1568,129 1572,133 1574,146 1572,158 1568,160 1565,149", FR), "#0e0b14", blur=0.4)
        scumble(c, P("1568,112 1588,126 1586,140 1574,134", FR), "r5ear", 70, 12, [INKB], a=0.5, length=(D(4, FR), D(8, FR)), width=(0.3, 0.5), jitter=8)
    pencils(c, [("1576,108 1583,119 1589,131 1592,146 1591,160 1586,170 1579,176", 0.9, 0.6), ("1559,133 1562,123 1567,115 1576,108", 1.1, 0.8)], 1.0, INKB, **KR)
    c.drawPath(P("1572,160! 1566,164 1558,171 1549,179 1541,187 1537,192! 1546,189.5 1555,183.5 1564,175.5 1571,167.5 1574.5,162.5!", FR),
               paint(shader=lin(A(1573, 161, FR), A(1538, 192, FR), ["#938f9e", "#544f5f", "#423f4b"]), blur=0.9))
    pencil(c, "1575,163.5 1571,168.5 1564,176.5 1555,184.5 1546,190.5", 1.0, INKB, a=0.5, **KR)
    # ---- the earring: links of chain, then the pointed drop with a lit facet
    for x_, y_ in ((1576.5, 180.0), (1573.0, 186.5), (1569.5, 193.0), (1565.0, 199.5)):
        fill(c, ellipse(*A(x_, y_, FR), D(1.4, FR), D(2.2, FR), 30), "#6e6875", a=0.7, blur=0.3)
    dr = P(DROP5, FR)
    c.drawPath(dr, paint(INKB, 0.6, None, None, 0.6, style="stroke", w=1.8))
    c.drawPath(dr, paint(shader=lin(A(1551, 205, FR), A(1571, 237, FR), ["#7d7585", "#6e6875", "#645f6d"]), blur=0.6))
    with clip(c, dr):
        fill(c, P("1562,215! 1571,213 1569,227 1563,235 1561,229!", FR), "#645f6d", a=0.5, blur=0.8)
    pencils(c, [("1560,203 1561,214 1560,227 1560,239", 0.8, 0.6), ("1554,206 1550,210 1549,217 1551,226 1556,233 1560,239", 1.0, 0.8),
                ("1560,239 1564,234 1569,227 1572,218 1570,209 1566,204", 0.9, 0.7)], 1.0, INKB, **KR)
