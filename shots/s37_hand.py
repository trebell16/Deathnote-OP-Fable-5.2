"""Shot 37 (frames 4031..4120): Misa's wet hand and black-sleeved forearm reach across a teal storm sky in the rain."""
from dn import *
import skia

from .s37_hand_bg import draw_sky, draw_rain
from .s37_hand_rig import blend_items, draw_items, PAL0, _shape
from .s37_hand_slv import sleeve_back, sleeve_front, lerp_lm
from .s37_hand_k0 import D0
from .s37_hand_k1 import D1
from .s37_hand_k2 import D2, D3
from .s37_hand_k4 import D4
from .s37_hand_k5 import D5
from .s37_hand_k6 import D6
from .s37_hand_k7 import D7
from .s37_hand_k8 import D8
from .s37_hand_k9 import D9
from .s37_hand_k10 import D10
from .s37_hand_k11 import D11
from .s37_hand_k13 import D12, D13, D14, D15, D16, D17


KEYS = [(4031, 4034, D0), (4039, 4041, D1), (4044, 4046, D2), (4049, 4051, D3), (4054, 4056, D4), (4059, 4061, D5), (4064, 4066, D6), (4069, 4071, D7), (4074, 4076, D8), (4079, 4081, D9), (4084, 4086, D10), (4089, 4091, D11), (4094, 4096, D12), (4099, 4101, D13),
        (4104, 4106, D14), (4109, 4111, D15), (4114, 4116, D16), (4119, 4121, D17)]

SLV_LM = [
    ((2020, 453), (1905, 808), (2300, 562)),    # D0  4032 (cuff still outside the frame: estimated)
    ((1775, 460), (1708, 815), (1920, 514)),    # D1  4040
    ((1678, 481), (1598, 841), (1900, 564)),    # D2  4045
    ((1574, 490), (1500, 862), (1800, 562)),    # D3  4050
    ((1508, 500), (1461, 879), (1800, 625)),    # D4  4055
    ((1447, 513), (1390, 900), (1800, 671)),    # D5  4060
    ((1396, 525), (1352, 900), (1800, 711)),    # D6  4065
    ((1373, 520), (1328, 907), (1800, 723)),    # D7  4070
    ((1365, 516), (1320, 904), (1800, 724)),    # D8  4075
    ((1330, 517), (1280, 897), (1800, 734)),    # D9  4080
    ((1301, 513), (1268, 909), (1800, 739)),    # D10 4085
    ((1258, 522), (1228, 920), (1800, 739)),    # D11 4090
    ((1235, 525), (1200, 922), (1800, 752)),    # D12 4095
    ((1224, 522), (1188, 922), (1800, 760)),    # D13 4100
    ((1168, 492), (1123, 902), (1800, 774)),    # D14 4105
    ((1143, 480), (1104, 898), (1800, 761)),    # D15 4110
    ((1135, 475), (1084, 890), (1800, 758)),    # D16 4115
    ((1104, 450), (1070, 884), (1800, 758)),    # D17 4120 (the master drawing's own frame)
]
OLD_SLEEVE = ("slv", "s_h", "l_cuff")


def _third_pass(D):
    return any(it[0] == "th_l" for it in D)


def _centre(D, name="arm"):
    for it in D:
        if it[0] == name:
            v = [[float(a) for a in t.rstrip("!").split(",")[:2]] for t in it[2].split()]
            return sum(p[0] for p in v) / len(v), sum(p[1] for p in v) / len(v)
    return 0.0, 0.0


def _twin(it, shift):
    """a near-zero-size copy of a typed item: scaled to 2 % about its own centre and moved with the hand."""
    toks = it[2].split()
    vals = [[float(a) for a in t.rstrip("!").split(",")] for t in toks]
    cx = sum(v[0] for v in vals) / len(vals)
    cy = sum(v[1] for v in vals) / len(vals)
    fade = len(it) > 3 and it[3].get("fade")
    k = 1.0 if fade else 0.02       # a "fade" item (a large tone plane) keeps its shape and fades instead
    out = []
    for v, t in zip(vals, toks):
        s = "%.2f,%.2f" % (cx + shift[0] + (v[0] - cx) * k, cy + shift[1] + (v[1] - cy) * k)
        if len(v) > 2:
            s += ",%.3f" % (v[2] * k)
        out.append(s + ("!" if t.endswith("!") else ""))
    if fade:
        return (it[0], it[1], " ".join(out), dict(it[3], a=0.0))
    return (it[0], it[1], " ".join(out)) + tuple(it[3:])


def _grow_twins(keys):
    """A drop, run or crease typed on one third-pass key only used to pop at the middle of the transition. Give
    the neighbour key a zero-size twin (placed where the hand body has moved to), so the item grows in or
    shrinks out over the two in-between frames. Twins are made from the typed items only, never from twins."""
    Ds = [list(k[2]) for k in keys]
    for i in range(len(keys) - 1):
        A, B = keys[i][2], keys[i + 1][2]
        if not (_third_pass(A) and _third_pass(B)):
            continue
        ca, cb = _centre(A), _centre(B)
        for src, j, shift in ((A, i + 1, (cb[0] - ca[0], cb[1] - ca[1])), (B, i, (ca[0] - cb[0], ca[1] - cb[1]))):
            have = set(it[0] for it in Ds[j])
            for n, it in enumerate(src):
                if it[1] == "base" or it[0] in have:
                    continue
                pos = len(Ds[j])
                for p in range(n - 1, -1, -1):          # keep the draw order: after its predecessor in src
                    q = [m for m, x in enumerate(Ds[j]) if x[0] == src[p][0]]
                    if q:
                        pos = q[0] + 1
                        break
                Ds[j].insert(pos, _twin(it, shift))
                have.add(it[0])
    return [(k[0], k[1], D) for k, D in zip(keys, Ds)]


KEYS = _grow_twins(KEYS)


_SHARE3 = ((0.0, 0.0), (1.0 / 3.0, 0.25), (2.0 / 3.0, 0.73), (1.0, 1.0))
_SHARE5 = ((0.0, 0.0), (0.2, 0.23), (0.4, 0.37), (0.6, 0.57), (0.8, 0.86), (1.0, 1.0))


def _share(t, span):
    tab = _SHARE5 if span == 5 else (_SHARE3 if span == 3 else None)
    if tab is None:
        return t
    for (x0, y0), (x1, y1) in zip(tab[:-1], tab[1:]):
        if t <= x1:
            return y0 + (y1 - y0) * (t - x0) / (x1 - x0)
    return 1.0


def drawing_at(f):
    """-> (drawing A, drawing B or None, t, index of A, index of B)."""
    for i, (a, b, D) in enumerate(KEYS):
        if f <= b:
            if f >= a or i == 0:
                return D, None, 0.0, i, i
            pa, pb, PD = KEYS[i - 1]
            t = _share((f - pb) / float(a - pb), a - pb)
            return PD, D, t, i - 1, i
    n = len(KEYS) - 1
    return KEYS[-1][2], None, 0.0, n, n


def draw(c, f, ctx):
    draw_sky(c, ctx)
    draw_rain(c, f)
    DA, DB, t, ia, ib = drawing_at(f)
    lm = lerp_lm(SLV_LM[ia], SLV_LM[ib], t)
    sleeve_back(c, lm)
    items = [it for it in blend_items(DA, DB, t) if not it[0].startswith(OLD_SLEEVE)]
    items, pal = _blend_opts(items, DA, DB, t)
    draw_items(c, items, pal)
    skin_veil(c, items)
    sleeve_front(c, lm, boil=ia + (1.0 if t >= 0.5 else 0.0))


PAL = dict(PAL0, f1body="#6f6870", f2body="#69626b", hang="#5b575d")

_KIND_COL = {"lit": "light", "mid": "mid", "shade": "shade", "dark": "dark", "nail": "nail", "hl": "hl", "ln": "ink"}


def _opts(D):
    return {it[0]: (it[3] if len(it) > 3 else {}) for it in D}


def _blend_opts(items, DA, DB, t):
    if DB is None or t <= 0.0 or t >= 1.0:
        return items, PAL
    oa_all, ob_all = _opts(DA), _opts(DB)
    pal = PAL
    out = []
    for (nm, k, v, op) in items:
        oa, ob = oa_all.get(nm), ob_all.get(nm)
        if oa is not None and ob is not None:
            if k == "base" and "body" in oa and "body" in ob:
                ra, rb = oa.get("rim", (0.0, 6.0)), ob.get("rim", (0.0, 6.0))
                op = dict(op, rim=(ra[0] + (rb[0] - ra[0]) * t, ra[1] + (rb[1] - ra[1]) * t))
                if oa["body"] != ob["body"]:
                    if pal is PAL:
                        pal = dict(PAL)
                    pal["_b_" + nm] = mix(PAL[oa["body"]], PAL[ob["body"]], t)
                    op["body"] = "_b_" + nm
            elif k != "base" and oa.get("c") != ob.get("c"):
                dflt = "#d8e2e4" if k == "drop" else PAL.get(_KIND_COL.get(k, k))
                ca, cb = oa.get("c", dflt), ob.get("c", dflt)
                if ca is not None and cb is not None:
                    op = dict(op, c=mix(ca, cb, t))
        out.append((nm, k, v, op))
    return out, pal

VEIL = lin((380, 0), (1350, 0), ["#34323a80", "#34323a4f", "#34323a29", "#34323a08"], [0.0, 0.27, 0.54, 1.0])
FRAME = rect(0, 0, 1920, 1080)


def skin_veil(c, items):
    skin = None
    for (nm, k, v, op) in items:
        if k == "base":
            p = _shape(v)
            skin = p if skin is None else union(skin, p)
    if skin is not None:
        with clip(c, skin):
            fill(c, FRAME, "#000", shader=VEIL)
