"""design of s09_rooftop_zoom_bust9.py, so he stays one person through the hand-over), OPEN EYES that look at the camera on 509, a thin-lined shirt with hard-edged shade shapes. Switched in by ONE line at the end of shots/s09_rooftop_light.py: _draw_light_fig8 = draw_light_fig; from .s09_rooftop_light_fig9 import draw_light_fig See NOTES below."""
import math

from dn import *
import numpy as np
import skia

__all__ = ["draw_light_fig"]


def draw_light_fig(c, t):
    return _draw9(c, t)


from . import s09_rooftop_light as L          # noqa: E402

K, S = L.K, L.S

# =====================================================================================
# HAIR: dome + twelve locks per key (screen pixels of each drawing).  (tone: R lit red, B brown, D dark)
# =====================================================================================
_TONE = {"h0": "B", "h1": "D", "h2": "B", "h3": "D", "h4": "B", "h5": "D", "h6": "B", "h7": "R", "h8": "R", "h9": "R",
         "h10": "R", "h11": "D"}
_ORDER = ("h0", "h1", "h2", "h9", "h10", "h11", "h3", "h4", "h8", "h7", "h5", "h6")      # back to front
_HAIR = {
    509: {"h_cap": "310,196 290,140 300,85 330,40 380,5 450,-20 515,5 548,70 566,140 566,165 500,152 400,172",
          "h0": "400,20,8 335,45,28 298,60,13 273,70,0", "h1": "400,40,8 330,75,30 285,90,13 254,98,0",
          "h2": "380,60,8 320,110,34 295,150,16 280,172,0", "h3": "380,60,10 322,140,44 318,225,30 334,278,0",
          "h4": "390,70,10 340,160,40 346,250,22 373,304,0", "h5": "410,30,8 372,105,46 356,160,32 352,204,0",
          "h6": "450,15,8 440,105,52 430,165,32 426,206,0", "h7": "480,25,8 470,110,46 462,152,30 456,182,0",
          "h8": "505,35,8 498,115,42 490,156,26 484,188,0", "h9": "520,45,8 548,115,36 562,170,22 565,204,0",
          "h10": "520,60,8 552,145,36 552,215,22 534,262,0", "h11": "510,65,8 536,150,30 524,225,16 497,268,0"},
    514: {"h_cap": "350,150 345,95 360,45 400,10 450,-15 510,-5 545,40 565,80 560,112 520,100 470,92 400,106",
          "h0": "440,20,6 385,30,16 350,32,8 323,34,0", "h1": "440,35,6 380,55,18 350,64,9 330,70,0",
          "h2": "430,50,6 375,95,20 355,130,10 345,152,0", "h3": "430,50,8 368,110,28 362,160,20 383,184,0",
          "h4": "436,56,8 384,120,24 386,170,14 401,200,0", "h5": "450,25,6 420,80,36 415,115,20 419,136,0",
          "h6": "470,15,6 462,70,40 458,98,22 458,116,0", "h7": "490,20,6 484,75,38 478,102,20 476,120,0",
          "h8": "510,25,6 506,80,36 500,108,18 498,125,0", "h9": "520,30,6 552,62,22 572,80,10 583,89,0",
          "h10": "525,45,6 556,100,24 574,135,12 585,155,0", "h11": "520,50,6 540,110,20 536,160,10 530,182,0"},
    519: {"h_cap": "402,90 398,50 410,22 440,5 480,0 515,12 535,45 541,80 520,74 490,68 460,68 430,76",
          "h0": "450,12,3 425,15,8 410,17,4 400,18,0", "h1": "450,20,3 420,30,9 405,38,4 398,44,0",
          "h2": "445,28,3 415,55,10 404,72,5 400,84,0", "h3": "445,30,4 412,62,14 406,84,8 408,98,0",
          "h4": "448,32,4 420,70,12 416,100,7 420,118,0", "h5": "456,16,3 440,55,18 436,78,10 438,92,0",
          "h6": "470,10,3 462,50,20 456,74,11 455,88,0", "h7": "484,12,3 478,52,19 472,78,10 470,94,0",
          "h8": "498,15,3 492,55,18 484,76,9 482,88,0", "h9": "510,20,3 528,50,11 540,74,5 541,88,0",
          "h10": "512,28,3 534,70,12 546,100,6 551,122,0", "h11": "508,30,3 520,70,10 524,92,5 526,106,0"},
    524: {"h_cap": "468,74 466,50 478,28 505,12 542,8 566,20 578,50 584,80 566,72 540,66 510,68 485,72",
          "h0": "520,14,2 492,22,6 476,34,3 468,44,0", "h1": "520,18,2 490,32,6 474,46,3 466,56,0",
          "h2": "518,22,2 488,46,7 472,62,3 466,74,0", "h3": "518,24,3 484,54,9 476,76,5 480,90,0",
          "h4": "520,26,3 492,58,8 490,80,4 494,94,0", "h5": "526,16,2 510,48,13 504,70,7 505,84,0",
          "h6": "536,12,2 528,46,14 522,66,7 520,78,0", "h7": "546,12,2 542,46,14 538,68,7 536,80,0",
          "h8": "556,14,2 554,48,13 550,68,6 548,80,0", "h9": "562,18,2 574,42,8 582,64,4 584,80,0",
          "h10": "562,22,2 578,56,8 586,82,4 590,102,0", "h11": "560,24,2 568,56,7 572,76,3 572,91,0"},
    529: {"h_cap": "545,72 543,55 552,38 572,27 593,24 612,30 622,48 624,70 610,66 592,62 572,64 556,68",
          "h0": "580,28,1.5 562,34,5 552,42,2.5 546,50,0", "h1": "580,32,1.5 560,42,5 550,52,2.5 544,60,0",
          "h2": "578,34,1.5 558,50,5 548,62,2.5 544,72,0", "h3": "578,36,2 554,56,7 548,76,4 550,90,0",
          "h4": "580,38,2 560,60,6 556,82,3 560,103,0", "h5": "584,30,1.5 572,52,10 568,68,5 568,80,0",
          "h6": "590,28,1.5 584,50,10 580,66,5 580,78,0", "h7": "598,28,1.5 596,50,10 592,66,5 592,78,0",
          "h8": "604,30,1.5 604,52,9 602,66,4.5 602,76,0", "h9": "608,32,1.5 618,46,6 623,60,3 624,72,0",
          "h10": "608,36,1.5 620,56,6 624,76,3 625,94,0", "h11": "606,38,1.5 612,58,5 614,72,2.5 614,84,0"},
}
for _f, _tab in _HAIR.items():
    for _n, _s in _tab.items():
        K("h9_" + _n, _f, _s)
_o529 = [k for k in L._SH["hair"] if k[0] == 529.0][0][1]
for _f in (534.0, 539.0):
    _M = L._fit(_o529, [k for k in L._SH["hair"] if k[0] == _f][0][1])
    for _n in _HAIR[529]:
        L.K_sim("h9_" + _n, 529, _f, _M)

K("e9_lw", 509, "352,210! 360,205 371,203 382,204 391,208! 382,212 370,213 360,212")
K("e9_rw", 509, "428,208! 440,202 456,199 472,200 488,203! 476,208 458,210 440,210")
K("e9_li", 509, "372,206 377.5,206")              # the lids cut the top of each iris (a glare, not a stare)
K("e9_ri", 509, "459,203 465,203")
for _k in L._SH["eye_l"]:
    if _k[0] > 509.0:
        for _n, _src, _cnt in (("e9_lw", "eye_l", 8), ("e9_li", "eye_l", 2), ("e9_rw", "eye_r", 8), ("e9_ri", "eye_r", 2)):
            _mid = [k for k in L._SH[_src] if k[0] == _k[0]][0][1][1]
            L._SH[_n].append((_k[0], np.repeat(_mid[None, :], _cnt, axis=0) + (np.arange(_cnt)[:, None] * 0.01), np.zeros(_cnt, bool), None))
            L._SH[_n].sort(key=lambda q: q[0])


def _rekey509(name, spec):
    old = [k for k in L._SH[name] if k[0] == 509.0][0]
    L._SH[name] = [k for k in L._SH[name] if k[0] != 509.0]
    K(name, 509, spec)
    assert len([k for k in L._SH[name] if k[0] == 509.0][0][1]) == len(old[1]), name


_rekey509("eye_l", "351,210,1.5 371,201,7.5 392,208,1.5")          # the upper lash lines
_rekey509("eye_r", "426,209,1.5 456,196,8.5 490,203,1.5")
_rekey509("brow_l", "349,188,1.5 368,186,4.5 390,193,1.5")
_rekey509("brow_r", "424,190,1.0 452,181,4.0 487,185,1.0")
# the face of 509 reaches under the right lock (jaw 534,261, cheek 552,226): face, lit plane, fringe shadow, jaw line
_rekey509("face", "351,176 351,215 358,248 371,283 397,303 425,318 454,326! 480,312 510,292 535,262 550,226 548,180 440,160")
_rekey509("lit", "409,206! 440,217 480,214 548,214! 550,232 532,264 500,298 454,326! 441,300 424,294 413,283 416,268 409,258! 407,235")
_rekey509("band", "352,196 380,150 548,150 552,216 500,216 440,220 400,214 372,216 353,214")
_rekey509("jaw", "371,283,1 397,303,2.5 425,318,3 454,326,3 482,311,2.5 512,290,1")


# =====================================================================================
# DRAWING
# =====================================================================================
def _hard(name, t):
    """A shade shape with every point a corner (hard cel edges)."""
    P = S(name, t)[0]
    return path((P, np.ones(len(P), bool), None), True)


def _upper9(c, t, z, tp=None):
    """Hands, neck, shirt and head (the parts under the screen-space fall-off)."""
    P = L.fpal(t if tp is None else tp)
    ink = P["line"]
    _p = L._p
    for n in ("hand_l", "hand"):
        hp = _p(n, t)
        fill(c, hp, P["hand"])
        if n == "hand":
            Hd = S("hand", t)[0]
            sh = np.array([Hd[0], 0.5 * (Hd[0] + Hd[1]), 0.5 * (Hd[11] + Hd[4]), Hd[8], Hd[9], Hd[10], Hd[11]])
            with clip(c, hp):
                fill(c, path((sh, np.ones(len(sh), bool), None)), mix(P["hand"], ink, 0.16))
        stroke(c, hp, ink, 1.4 * z, closed=True, a=0.9)
    for n in ("fg0", "fg1", "fg2", "fl0", "fl1"):
        taper(c, S(n, t), color=ink, a=0.8)
    # neck and chest
    neck = _p("neck", t)
    fill(c, neck, P["neck"])
    with clip(c, neck):
        fill(c, _hard("neck_d", t), P["neckd"])
    # shirt: flat light tone, hard-edged shade shapes in two tones, thin outline
    tor, slv = _p("torso", t), _p("sleeve", t)
    fill(c, tor, P["shirt"])
    with clip(c, tor):
        for i in (0, 1, 2, 5, 6, 7, 8):
            fill(c, _hard("s%d" % i, t), P["shade"] if i in (0, 6, 7, 8) else mix(P["shade"], P["shaded"], 0.6))
    stroke(c, tor, ink, 1.7 * z, closed=True, a=0.9)
    fill(c, slv, P["shirt"])
    with clip(c, slv):
        for i in (3, 4, 9):
            fill(c, _hard("s%d" % i, t), P["shade"] if i == 9 else mix(P["shade"], P["shaded"], 0.6))
    stroke(c, slv, ink, 1.7 * z, closed=True, a=0.9)
    for i in range(L.NF):
        taper(c, S("f%d" % i, t), color=ink, a=0.9)
    for n in ("bt0", "bt1"):
        B = S(n, t)[0]
        r = float(np.hypot(*(B[1] - B[0])))
        fill(c, ellipse(float(B[0, 0]), float(B[0, 1]), r * 0.75, r, 20), mix(P["shade"], ink, 0.3))
        stroke(c, ellipse(float(B[0, 0]), float(B[0, 1]), r * 0.75, r, 20), ink, 1.0 * z, closed=True)
    for n, k in (("wing_l", 1.0), ("wing_r", 0.7)):
        fill(c, _p(n, t), mix(P["shirt"], mix(P["shade"], P["shaded"], 0.5 if n == "wing_l" else 0.0), k))
        stroke(c, _p(n, t), ink, 1.6 * z, closed=True, a=0.9)
    # head
    face = _p("face", t)
    fill(c, face, P["skin"])
    with clip(c, face):
        fill(c, _p("lit", t), P["lit"], blur=0.6 * z)
        fill(c, _p("tri", t), P["lit"], blur=0.5 * z)
        fill(c, _p("band", t), P["band"], blur=2.2 * z, a=0.95)
        if t < 514.0:
            # the open eyes of 509: the opening in shade, a dark iris in its middle (he looks at the camera)
            for w, ir in (("e9_lw", "e9_li"), ("e9_rw", "e9_ri")):
                wh = _p(w, t)
                I = S(ir, t)[0]
                r = float(np.hypot(*(I[1] - I[0])))
                fill(c, wh, mix(P["skin"], P["lit"], 0.15))
                with clip(c, wh):
                    fill(c, circle(float(I[0, 0]), float(I[0, 1]), r), P["feat"])
        for n, a in (("eye_l", 1.0), ("eye_r", 1.0), ("brow_l", 0.9), ("brow_r", 0.85), ("fold_l", 0.6), ("nose", 0.75),
                     ("mouth", 0.9), ("lip", 0.4)):
            taper(c, S(n, t), color=P["feat"], a=a)
    taper(c, S("jaw", t), color=ink, a=0.85)
    _hair9(c, t, z, P)


def _hair9(c, t, z, P):
    """The hair: dome and twelve tapered locks (the bust's design), a thin dark contour on each, thin lights."""
    cap = _p9("h_cap", t)
    G = S("h9_h_cap", t)[0]
    x0, x1 = float(G[:, 0].min()), float(G[:, 0].max())
    fill(c, cap, shader=lin((x0, 0.0), (x1, 0.0), [P["hairb"], mix(P["hairb"], P["hair"], 0.35), mix(P["hair"], P["pink"], 0.18),
                                                   mix(P["hair"], P["hairb"], 0.3)], [0.0, 0.33, 0.71, 1.0]))
    stroke(c, cap, P["hairk"], 1.2 * z, closed=True, a=0.5)
    tones = {"R": mix(P["hair"], P["red"], 0.25), "B": P["hairb"], "D": mix(P["hairb"], P["hairk"], 0.3)}
    for n in _ORDER:
        Q, Cq, Eq = S("h9_" + n, t)
        pth = taper_path((Q, Cq, Eq), step=1.5)
        p0, p1 = (float(Q[0, 0]), float(Q[0, 1])), (float(Q[-1, 0]), float(Q[-1, 1]))
        tn = tones[_TONE[n]]
        tip = mix(tn, P["hairk"], 0.55)                  # the locks sink into a dull dark brown at their tips
        c.drawPath(pth, paint(shader=lin(p0, p1, [col(tn, 0.0), col(tn), col(tip)], [0.0, 0.3, 1.0])))
        kr, kg, kb = P["hairk"][:3]
        c.drawPath(pth, paint(shader=lin(p0, p1, [(kr, kg, kb, 0), (kr, kg, kb, 170)], [0.25, 1.0]), style="stroke",
                              w=1.3 * z))
        # a thin streak along every lock (pink on the lit ones, dark on the others): strands, not ribbons
        d = np.gradient(Q, axis=0)
        nrm = np.stack([-d[:, 1], d[:, 0]], 1) / (np.hypot(d[:, 0], d[:, 1])[:, None] + 1e-9)
        W = np.maximum(Eq * 0.1, 0.7 * z)
        W[0] = W[-1] = 0.2 * z
        lit_ = _TONE[n] == "R"
        c.drawPath(taper_path((Q + nrm * (Eq * (0.18 if lit_ else -0.2))[:, None], Cq, W), step=1.5),
                   paint(P["pink"] if lit_ else P["hairk"], 0.8 if lit_ else 0.45))


def _p9(name, t):
    return path(S("h9_" + name, t), True)


def _draw9(c, t):
    t = float(t)
    if t > L.SECOND_VIEW:
        return L._draw_light_fig8(c, t)
    z = float(L._SIZE(max(t, 509.0)))
    bb = L._bbox(L._BB_AB, max(t, 509.0), 20.0 + 40.0 * z, L.head_h(t) @ L._H509I if t < 509.0 else None)
    if t < 509.0:
        M = L._mat(L.head_h(t) @ L._H509I)
        with xf(c, m=M):
            L._lower(c, 509.0, z, tp=t)
    else:
        L._lower(c, t, z)
    with layer(c, bounds=bb):
        if t < 509.0:
            with xf(c, m=M):
                _upper9(c, 509.0, z, tp=t)
        else:
            _upper9(c, t, z)
        c.drawPaint(paint(shader=lin((0, 470), (0, 1080), ["#00000000", "#000000a8"]), blend="srcatop"))
