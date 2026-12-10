"""Shot 12: the plate (sky, far city, towers, roofs, ledge), constructed in the screen coordinates of frame 1600. quads (2D projective pin to four corners) filled by the mark procedures of s12_overlook_bg.py with the floor / draw_bg(c) paints the whole static picture back to front; it is cached by s12_overlook.py."""
import math

from dn import *
import skia

from .s12_overlook_bg import (Face, bands, ticks, vbars, hbars, blot, strip, P, draw_mid_fragments, draw_lower_wall,
                              draw_ledge, patches)
from .s12_overlook_far import draw_sky, draw_far_city, draw_valley, draw_right_ground, draw_horizon_haze, draw_valley_smoke

__all__ = ["draw_bg"]

WHITE = "#fcf8ee"


def glints(pts_, seed, wedge=0.5):
    r = rng_for("s12glint", seed)
    p = skia.Path()
    for (x, y, s) in pts_:
        if r.random() < wedge:
            p.moveTo(x - s, y - s * 0.7)
            p.lineTo(x + s, y - s * (0.5 + 0.5 * r.random()))
            p.lineTo(x + s * (r.random() - 0.5), y + s)
            p.close()
        else:
            blot(p, x, y, 2.4 * s, 1.5 * s, r, n=5, rough=0.4, rot=10)
    return p


# ---------------------------------------------------------------------------------------- back towers
def draw_back_towers(c):
    # BT0: hazy olive strip x 497..545
    fill(c, P("497,177 545,176 545,412 497,412"), shader=lin((0, 176), (0, 412), ["#a39b7c", "#958e6e", "#857a54"]), blur=1.5)
    # BT1: lit face x 545..663 with two columns of 19 olive slats (the right column has a gap near the top)
    fill(c, P("545,180 663,180 663,402 545,402"), shader=lin((0, 180), (0, 402), ["#e4dcca", "#d4cab2", "#bcb090"]))
    A = Face((553, 210), (600, 210), (600, 402), (553, 402))
    B = Face((611, 206), (651, 206), (651, 398), (611, 398))
    fill(c, bands(A, 19, 81, th=0.62, run=(0.8, 1.0), gap=0.0, dens=0.96, rag=0.3), "#847c5a", a=0.9, blur=0.6)
    fill(c, bands(B, 19, 82, th=0.62, run=(0.7, 1.0), gap=0.0, dens=lambda u, v: 0.15 if 0.1 < v < 0.22 else 0.96, rag=0.3),
         "#847c5a", a=0.9, blur=0.6)
    # the pale strip and the brown lower block between BT1 and BT2
    fill(c, P("663,160 697,160 697,257 663,257"), "#e2dac6")
    fill(c, P("659,257 697,257 697,404 659,404"), shader=lin((0, 257), (0, 404), ["#8c7040", "#7a5c30"]))
    # BT2: olive at the top, orange-brown below; its right strip is lit with slats (pale high, dark low)
    fill(c, P("697,159 767,160 767,404 697,404"), shader=lin((0, 160), (0, 404), ["#7a6c40", "#806a3c", "#7f6229", "#745624"],
                                                              [0, 0.25, 0.6, 1]))
    C = Face((734, 228), (765, 228), (765, 398), (734, 398))
    fill(c, bands(C, 17, 83, v1=0.56, th=0.55, run=(0.8, 1.0), gap=0.0, dens=0.9, rag=0.35), "#e6dcc6", a=0.85, blur=0.5)
    fill(c, bands(C, 17, 84, v0=0.56, th=0.55, run=(0.8, 1.0), gap=0.0, dens=0.9, rag=0.35), "#4e3a1c", a=0.8, blur=0.5)
    fill(c, bands(Face((700, 232), (733, 232), (733, 402), (700, 402)), 15, 85, th=0.4, run=(0.5, 1.0), dens=0.7), "#5a4320", a=0.55, blur=0.7)
    # BT3: thin lit tower with four white vertical stripes
    fill(c, P("767,188 812,190 812,424 767,424"), shader=lin((0, 188), (0, 424), ["#c8b48a", "#a88c54", "#917c58"]))
    D = Face((767, 195), (812, 195), (812, 422), (767, 422))
    fill(c, ticks(D, 26, 4, 86, p=0.55, w=(0.4, 0.8), h=(0.3, 0.6)), "#5a4a2c", a=0.6, blur=0.5)
    for (x, w) in ((770, 4.5), (784, 5), (799, 5), (809, 4)):
        fill(c, P("%.1f,192 %.1f,192 %.1f,422 %.1f,422" % (x - w / 2, x + w / 2, x + w / 2, x - w / 2)), "#f4efe0", a=0.9, blur=0.5)
    # the low pale roof in front of them, the dark gap under it, pale lower roofs down to the front block
    fill(c, P("545,402 640,404 640,440 545,434"), "#cfc4a8")
    fill(c, bands(Face((549, 409), (640, 411), (640, 436), (549, 432)), 3, 87, th=0.4, run=(0.2, 0.5), dens=0.7), "#6a5c3c", a=0.7, blur=0.6)
    fill(c, P("651,398 700,402 780,420 790,432 651,412"), "#e3dfd2")
    fill(c, P("640,412 790,432 800,462 640,452"), "#68522f", a=0.85)
    fill(c, bands(Face((650, 418), (790, 436), (796, 458), (650, 448)), 3, 88, th=0.45, run=(0.1, 0.3), dens=0.6), "#3e2e16", a=0.7, blur=0.6)


T1L = Face((812, 230), (1000, 251), (1004, 1080), (810, 959))
T1R = Face((1000, 251), (1166, 236), (1152, 1006), (1004, 1080))
T1_ROOF = P("812,230 850,218 905,208 960,199 1010,202 1080,214 1166,236 1000,251")
V0 = 0.0756
T1_GLINTS = [(826, 309, 4), (868, 312, 5), (884, 317, 5), (922, 326, 7), (941, 329, 6), (957, 332, 5), (981, 338, 6),
             (848, 352, 4), (862, 355, 4), (873, 358, 4), (885, 362, 5), (917, 366, 5), (932, 368, 5), (947, 372, 4),
             (962, 375, 4), (975, 380, 4), (935, 398, 3), (965, 408, 3), (978, 412, 3), (850, 422, 5), (866, 426, 5),
             (878, 430, 6), (927, 441, 6), (940, 443, 4), (982, 487, 4), (930, 517, 5), (960, 575, 3), (915, 515, 3),
             (868, 470, 3), (840, 455, 3)]


def draw_main_tower(c):
    r = rng_for("s12t1")
    fill(c, T1L.path(), shader=lin((0, 230), (0, 1080), ["#73643e", "#695a42", "#6a5c44", "#33281a", "#2a210f"],
                                   [0, 0.2, 0.7, 0.75, 1]))
    with clip(c, T1L.path()):
        fill(c, P("905,300 1004,300 1004,660 905,640"), "#a99779", a=0.34, blur=14)
        fill(c, T1L.path(v0=0.0, v1=V0), "#584a36")
        fill(c, vbars(T1L, 17, 91, w=0.42, v0=0.01, v1=V0 - 0.004, jit=0.25, vjit=0.25), "#d8ccb2", a=0.85, blur=0.5)
        # the glass is not a tidy grid: floor lines come and go, and the face breaks into duller and paler quarters
        pl = patches(93, fu=1.3, fv=2.4, sharp=2.6)
        fill(c, hbars(T1L, 36, 92, th=0.16, v0=V0, v1=0.72, skip=0.22, rag=0.4), "#3e3222", a=0.42, blur=0.7)
        fill(c, bands(T1L, 36, 93, v0=V0, v1=0.72, th=0.62, run=(0.08, 0.34), gap=0.04, dens=lambda u, v: 0.75 * pl(u, v) ** 1.5, rag=0.5,
                      sj=0.4, step=9), "#463a26", a=0.6, blur=0.9)
        fill(c, bands(T1L, 36, 932, v0=V0, v1=0.72, th=0.7, run=(0.1, 0.4), gap=0.06, dens=lambda u, v: 0.55 * (1 - pl(u, v)) ** 1.5,
                      rag=0.5, sj=0.4, step=9), "#8b7f60", a=0.42, blur=1.3)
        fill(c, bands(T1L, 36, 931, v0=V0, v1=0.72, th=0.2, run=(0.05, 0.25), gap=0.1, dens=lambda u, v: (0.06 + 0.2 * u) * (1.3 - pl(u, v))),
             "#b8aa8c", a=0.36, blur=0.8)
        fill(c, ticks(T1L, 36, 17, 94, p=lambda u, v: (0.02 + 0.16 * u) * (1.2 - pl(u, v)) if v < 0.72 else 0.03, v0=V0, kind="mix",
                      w=(0.4, 0.9), h=(0.25, 0.45), jit=0.4), "#dccfb4", a=0.66, blur=0.5)
        # pale smears along three floors, the vertical reflections of the front block's piers, slanted reflections
        for spec, a_ in (("925,470 985,483 985,490 925,477", 0.6), ("922,550 990,567 990,574 922,557", 0.4),
                         ("838,346 890,358 890,364 838,352", 0.45), ("842,418 884,428 884,434 842,424", 0.45),
                         ("924,562 992,580 992,585 924,567", 0.3)):
            fill(c, P(spec), "#e2d6bc", a=a_, blur=1.0)
        for k, x in enumerate((912, 922, 931, 940, 950, 958, 966, 975, 984, 992)):
            stroke(c, line(x, 440 + 37 * (k % 3), x + 1, 650 - 23 * (k % 2)), "#d8ccb0", 1.8 + 0.5 * (k % 2), a=0.34, blur=0.7)
        for y in range(690, 900, 22):
            stroke(c, line(900, y + 27, 1000, y), "#b8aa8e", 3.0, a=0.2, blur=1.4)
        for k in range(16):
            x = 842 + 156 * r.random()
            y0 = 470 + 190 * r.random()
            stroke(c, line(x, y0, x + 2 * r.random(), y0 + 90 + 200 * r.random()), "#cfc3a6", 1.6 + 2.6 * r.random(), a=0.2 + 0.16 * r.random(),
                   blur=1.2)
        fill(c, glints([(x, y, s_ * 1.45) for (x, y, s_) in T1_GLINTS], 1), WHITE, a=0.95, blur=0.4)
        col_ = [(903 + (k % 2) * 9, 646 + k * 20.5, 4.5 + (k % 2) * 1.5) for k in range(10)]
        col_ += [(981 + (k % 3), 632 + k * 20.5, 4) for k in range(10)]
        col_ += [(900 + 100 * r.random(), 600 + 320 * r.random(), 2 + 2 * r.random()) for k in range(26)]
        fill(c, glints(col_, 2, wedge=0.35), WHITE, a=0.9, blur=0.4)
        stroke(c, line(897, 243, 897, 512), "#cabfa6", 2.5, a=0.7, blur=0.6)
        # low down: a lower roof / the street between the towers
        fill(c, P("895,947 958,960 999,1002 999,1042 946,1076 895,1012"), shader=lin((0, 947), (0, 1076), ["#a08468", "#7a5c46"]), blur=1.5)
        fill(c, P("925,930 950,934 950,950 925,946"), "#6a563e", a=0.8, blur=1.0)
    fill(c, T1R.path(), shader=lin((0, 236), (0, 1040), ["#eae0d2", "#dccfba", "#b1a076", "#9d9076", "#64553f"], [0, 0.07, 0.1, 0.36, 1]))
    with clip(c, T1R.path()):
        dv = (1.0 - V0) / 36
        fill(c, vbars(T1R, 14, 95, w=0.12, v0=0.0, v1=V0), "#8a745a", a=0.36, blur=0.6)
        fill(c, vbars(T1R, 28, 951, w=0.3, v0=0.004, v1=V0 * 0.9, jit=0.5, vjit=0.3, skip=0.3), "#faf6ec", a=0.6, blur=0.7)
        # window light: rows broken into runs; whole quarters of the face blaze white while others stay dull (seeded
        # patch map), thinning out down the face
        pm = patches(98, fu=1.2, fv=2.6, sharp=2.4, bias=0.25)
        fall = lambda v: 1.0 if v < 0.3 else (0.9 if v < 0.45 else (0.75 if v < 0.7 else 0.55))
        lit = lambda u, v: pm(u, v) * fall(v) * (1.0 if u > 0.1 else 0.6)
        fill(c, bands(T1R, 36, 98, v0=V0 - 0.18 * dv, v1=1.0 - 0.18 * dv, th=0.5, run=(0.07, 0.3), gap=0.012,
                      dens=lambda u, v: 0.5 + 0.4 * lit(u, v), rag=0.3, step=7), "#dccfa8", a=0.75, blur=0.5)
        fill(c, bands(T1R, 36, 981, v0=V0 - 0.14 * dv, v1=1.0 - 0.14 * dv, th=0.56, run=(0.07, 0.42), gap=0.01,
                      dens=lambda u, v: lit(u, v) ** 1.4, rag=0.4, sj=0.25, step=7), WHITE, a=0.97, blur=0.5)
        fill(c, ticks(T1R, 36, 14, 982, p=lambda u, v: 0.22 * lit(u, v), v0=V0, w=(0.5, 0.9), h=(0.5, 0.9), kind="tri", jit=0.3),
             WHITE, a=0.95, blur=0.4)
        fill(c, hbars(T1R, 36, 96, th=0.2, v0=V0, v1=1.0, at=0.62, rag=0.35, skip=0.06), "#4a3e28", a=0.55, blur=0.6)
        fill(c, vbars(T1R, 14, 97, w=0.13, v0=V0, jit=0.12, vjit=0.02), "#5a4c30", a=0.5, blur=0.6)
        fill(c, P("1118,330 1166,326 1166,450 1120,438"), "#b9b060", a=0.3, blur=12)
        for spec in ("1040,316 1160,306 1160,317 1040,327", "1092,384 1140,379 1142,397 1095,402", "1098,418 1150,412 1152,435 1100,440",
                     "1136,458 1143,466 1158,450 1160,455 1143,472 1133,462", "1012,340 1030,338 1030,356 1012,358"):
            fill(c, P(spec), WHITE, a=0.9, blur=0.8)
        fill(c, P("1000,540 1166,500 1166,640 1000,640"), "#4a3c2a", a=0.15, blur=20)
    stroke(c, line(1000, 251, 1003, 622), "#f6f0e0", 3.0, a=0.85, blur=0.6)
    stroke(c, line(1166, 236, 1160, 560), "#7a6a50", 2.0, a=0.6, blur=0.6)
    # ---- roof: pale and broken, dark scribbles, white front edges
    fill(c, T1_ROOF, shader=lin((812, 0), (1166, 0), ["#bfb49c", "#dcd2bc", "#d2c7b0"]))
    with clip(c, T1_ROOF):
        sc = skia.Path()
        for k in range(34):
            blot(sc, 820 + 340 * r.random(), 204 + 40 * r.random(), 8 + 26 * r.random(), 3 + 5 * r.random(), r, n=6, rot=-8 + 16 * r.random())
        fill(c, sc, "#8a8062", a=0.5, blur=0.9)
        sc = skia.Path()
        for k in range(26):
            blot(sc, 880 + 280 * r.random(), 204 + 36 * r.random(), 10 + 26 * r.random(), 4 + 6 * r.random(), r, n=6)
        fill(c, sc, "#f4eee0", a=0.75, blur=0.8)
        fill(c, P("820,224 900,214 904,228 824,236"), "#8f866c", a=0.6, blur=2)
    sc = skia.Path()
    for k in range(22):
        blot(sc, 830 + 320 * r.random(), 200 + 16 * r.random(), 12 + 22 * r.random(), 5 + 7 * r.random(), r, n=6)
    fill(c, sc, "#efe8d8", a=0.8, blur=0.8)
    stroke(c, P("812,230 905,240 1000,251 1166,236"), "#f6f1e2", 3.2, a=0.92, blur=0.6)
    sc = skia.Path()
    for k in range(16):
        blot(sc, 840 + 300 * r.random(), 204 + 30 * r.random(), 5 + 9 * r.random(), 3 + 4 * r.random(), r, n=5)
    fill(c, sc, "#6a6248", a=0.6, blur=0.6)


# ---------------------------------------------------------------------------------------- front block FB
# roof L (hidden behind Light's head) B R F; lit right face with floor lines rising to the right, left face in
# half shade with floor lines falling to the right; 47 floors of ~11 px
FB_ROOF = P("545,494 696,453 894,517 738,561")
FBR = Face((738, 561), (894, 517), (897, 1076), (745, 1140))        # runs on below the frame: 52 floors
FBL = Face((650, 528), (738, 561), (744, 1080), (655, 1013))


def draw_front_block(c):
    fill(c, FBL.path(), shader=lin((0, 530), (0, 1080), ["#a89c90", "#c6b8ad", "#bca898", "#8a7a6c", "#3a342e"], [0, 0.14, 0.5, 0.8, 1]))
    with clip(c, FBL.path()):
        pf = patches(103, fu=0.8, fv=3.0, sharp=2.4, bias=0.3)
        fill(c, bands(FBL, 47, 103, v0=0.17, th=0.5, run=(0.3, 0.9), gap=0.04,
                      dens=lambda u, v: (0.22 if v < 0.36 else 0.92) * (0.35 + 0.65 * pf(u, v)), rag=0.45, sj=0.3), "#55453a", a=0.8, blur=0.5)
        fill(c, bands(FBL, 47, 104, v0=0.17 + 0.5 * 0.83 / 47, v1=1.0 + 0.5 * 0.83 / 47, th=0.32, run=(0.2, 0.6), gap=0.1, dens=0.45, rag=0.3),
             "#f4ece4", a=0.7, blur=0.5)
        fill(c, vbars(FBL, 3, 105, w=0.06, v0=0.08), "#8a7a6c", a=0.5, blur=0.8)
        fill(c, P("650,975 740,1000 744,1080 650,1080"), "#262220", a=0.92, blur=5)
    fill(c, FBR.path(), shader=lin((0, 520), (0, 1080), ["#f3eae7", "#ecdfda", "#d8c7c0", "#c8b6a3", "#87756a"], [0, 0.12, 0.23, 0.5, 0.77]))
    with clip(c, FBR.path()):
        dn_ = lambda u, v: 0.0 if v < 0.06 else (0.2 if v < 0.16 else (0.55 if v < 0.24 else 0.92))
        pm = patches(101, fu=1.1, fv=3.2, sharp=2.6)
        fill(c, bands(FBR, 52, 101, th=0.58, run=(0.1, 0.5), gap=0.03, dens=lambda u, v: dn_(u, v) * (0.74 + 0.24 * pm(u, v)), rag=0.5,
                      sj=0.35, step=9), "#9a8674", a=0.85, blur=0.6)
        fill(c, bands(FBR, 52, 1011, th=0.5, run=(0.08, 0.36), gap=0.04, dens=lambda u, v: 0.95 * dn_(u, v) * pm(u, v) ** 1.6, rag=0.5,
                      sj=0.35, step=9), "#5e4c3e", a=0.9, blur=0.5)
        fill(c, bands(FBR, 52, 1012, v0=0.1, th=0.55, run=(0.05, 0.22), gap=0.08, dens=lambda u, v: 0.26 * (1 - pm(u, v)) ** 1.5, rag=0.5,
                      sj=0.6, step=9), "#fbf6f1", a=0.8, blur=0.7)
        # pale piers: the white corner strip, a thin one, a wide one, the far edge
        fill(c, FBR.path(u0=0.0, u1=0.1), "#fbf7f2", a=0.92)
        fill(c, FBR.path(u0=0.39, u1=0.43), "#f4ece4", a=0.45, blur=1)
        fill(c, FBR.path(u0=0.63, u1=0.77), "#f3eae2", a=0.5, blur=2)
        fill(c, FBR.path(u0=0.93, u1=1.0), "#f2eae2", a=0.4, blur=1)
        fill(c, FBR.path(u0=0.8, u1=0.9, v0=0.35), "#6a5a4c", a=0.3, blur=3)
        fill(c, bands(FBR, 30, 102, u0=0.0, u1=0.1, v0=0.36, th=0.14, run=(1.0, 1.0), gap=0.0, dens=0.6), "#4a3a30", a=0.85, blur=0.4)
        fill(c, ticks(FBR, 52, 9, 106, p=lambda u, v: 0.0 if v < 0.25 else 0.16, kind="mix", w=(0.4, 0.8), h=(0.3, 0.5)), "#fbf7f0", a=0.8, blur=0.5)
        # scallops down the far edge (the dark tower shows between them)
        sc = skia.Path()
        rr = rng_for("s12fbsc")
        for k in range(30):
            y = 600 + 16 * k
            blot(sc, 895.5, y, 7, 9, rr, n=5)
        fill(c, sc, "#5a4c3a", a=0.6, blur=0.6)
    # roof: pale grey-beige, greyer at the left, white front edges, a long white bar with a faint twin, dark dots
    fill(c, FB_ROOF, shader=lin((560, 480), (880, 540), ["#b8ab9c", "#c6b9aa", "#e2d8cc"]))
    with clip(c, FB_ROOF):
        fill(c, P("545,494 660,464 720,548 640,530"), "#a39788", a=0.3, blur=10)
        stroke(c, line(671, 500, 757, 532), "#f8f4ee", 3.6, a=0.95, blur=0.5)
        stroke(c, line(728, 478, 817, 513), "#ece4da", 2.6, a=0.7, blur=0.8)
        for (x, y) in ((730, 478), (732, 540), (678, 523), (804, 510)):
            fill(c, ellipse(x, y, 2.6, 2.2), "#5a4e44", a=0.8, blur=0.5)
    stroke(c, P("738,561 894,517"), "#f8f3ec", 3.0, a=0.92, blur=0.6)
    stroke(c, P("545,494 738,561"), "#efe8e0", 2.0, a=0.55, blur=0.6)
    stroke(c, P("545,494 696,453 894,517"), "#8a7c6c", 1.5, a=0.5, blur=0.5)


# ---------------------------------------------------------------------------------------- right building RB
# a wide low building: thick white ledge with dark slots, railings of white posts round a dark olive deck (ribbed
# towards the front), a rounded plant room (crown) at the back, a bevelled front corner; lit left face with 20
# white mullions and dark window cells, right face in shade going black
RB_OUT = P("1003,622 1059,592 1109,565 1190,538 1325,499 1611,545 1600,588 1697,613 1484,767 1408,712")
RB_APRON = P("1431,650 1600,588 1697,613 1484,767 1408,712")
DECK = P("1102,574 1331,499 1600,566 1413,668")
RIBS = Face((1340, 640), (1486, 523), (1600, 562), (1418, 668))
RAIL_FL = Face((1102, 574), (1413, 668), (1416, 682), (1096, 587))
RAIL_FR = Face((1420, 650), (1590, 560), (1600, 578), (1430, 668))
RAIL_BL = Face((1102, 574), (1331, 499), (1337, 511), (1114, 585))
RBL = Face((1005, 650), (1406, 762), (1352, 1317), (1005, 1080))     # runs on below the frame: 27 floors
RB_BEVEL = P("1408,712 1484,767 1446,1080 1378,1080")
RB_RIGHT = P("1484,767 1697,613 1690,628 1660,702 1631,1080 1446,1080")
RBR = Face((1484, 767), (1697, 613), (1631, 1080), (1446, 1080))
CROWN_FACE = Face((1329, 437), (1600, 462), (1600, 545), (1329, 500))
CROWN = P("1321,502 1321,414 1330,404 1400,395 1493,397 1540,408 1575,430 1612,456 1611,546")


def draw_right_building(c):
    r = rng_for("s12rb")
    # ---- right face: sepia under the white edge, black low down; faint slats rising to the right
    fill(c, RB_RIGHT, shader=lin((0, 640), (0, 1000), ["#d8cabc", "#a8947e", "#5a4a3c", "#15130c", "#060504"], [0, 0.28, 0.5, 0.67, 1]))
    with clip(c, RB_RIGHT):
        fill(c, bands(RBR, 18, 131, v0=0.06, v1=0.5, th=0.55, run=(0.4, 1.0), gap=0.02, dens=0.92), "#3a2e24", a=0.72, blur=0.8)
        fill(c, P("1555,752 1627,702 1629,708 1557,760"), WHITE, a=0.85, blur=0.6)
        for (x, y) in ((1636, 698), (1655, 689)):
            fill(c, ellipse(x, y, 6, 3, rot=-30), WHITE, a=0.9, blur=0.5)
    # ---- bevel
    fill(c, RB_BEVEL, shader=lin((0, 712), (0, 1080), ["#dccfc0", "#b4a28e", "#887667", "#4a3c30", "#2a2018"], [0, 0.24, 0.51, 0.78, 1]))
    for spec in ("1426,806 1458,790 1459,796 1427,812", "1428,822 1460,806 1461,812 1429,828", "1430,838 1458,824 1459,830 1431,844"):
        fill(c, P(spec), WHITE, a=0.8, blur=0.6)
    # ---- lit left face
    fill(c, RBL.path(), shader=lin((0, 660), (0, 1080), ["#c6b4a0", "#b9a48c", "#bfa998", "#8a7a6a", "#6a5c50"], [0, 0.2, 0.33, 0.8, 1]))
    with clip(c, RBL.path()):
        up = lambda u, v: 0.0 if v < 0.055 else ((0.45 if u > 0.5 else 0.16) if v < 0.29 else 0.0)
        fill(c, bands(RBL, 27, 111, u0=0.28, th=0.62, run=(0.05, 0.2), gap=0.012, dens=up, rag=0.3), "#3e3226", a=0.86, blur=0.5)
        # the dark window field: not a tidy checker - the dark comes in ragged floor strips with seeded gaps, pale
        # wall shows through in patches (tones: #362c20 (1250,1000), #695544 (1200,950), #837265 (1300,880))
        pr = patches(115, fu=1.4, fv=2.2, sharp=2.4, bias=0.5)
        fill(c, RBL.path(u0=0.28, u1=1.0, v0=8 / 27.0, v1=1.0), "#695544", a=0.9, blur=1.0)
        fill(c, bands(RBL, 19, 1151, u0=0.28, v0=8 / 27.0, th=0.78, run=(0.06, 0.4), gap=0.012, dens=lambda u, v: 0.15 + 0.62 * pr(u, v),
                      rag=0.35, sj=0.2, step=11), "#3a2e22", a=0.88, blur=0.6)
        fill(c, ticks(RBL, 19, 20, 115, p=lambda u, v: 0.04 + 0.3 * (1 - pr(u, v)), u0=0.28, v0=8 / 27.0, w=(0.7, 1.0), h=(0.6, 0.9),
                      jit=0.3), "#a89684", a=0.7, blur=0.5)
        fill(c, P("1131,748 1215,786 1215,797 1131,760"), "#3e3226", a=0.85, blur=0.6)
        fill(c, hbars(RBL, 19, 113, th=0.14, u0=0.28, v0=8 / 27.0, v1=1.0, rag=0.4, skip=0.12), "#dcd0be", a=0.5, blur=0.6)
        fill(c, vbars(RBL, 20, 112, w=0.2, u0=0.28, v0=0.04, vjit=0.02), "#f6f0e4", a=0.9, blur=0.4)
        fill(c, ticks(RBL, 27, 20, 114, p=0.1, u0=0.28, v0=0.055, kind="mix", w=(0.4, 0.9), h=(0.25, 0.45)), WHITE, a=0.9, blur=0.4)
        # the left end: white edge, a recess (pale / dark panel with a column of glints / louvres), piers, a dark
        # slatted column with white blobs down its right side
        fill(c, P("1018,708 1060,720 1060,884 1018,874"), "#4a3c2e")
        fill(c, P("1014,890 1060,900 1060,1080 1014,1080"), "#c4bcb4")
        fill(c, P("1080,690 1110,698 1110,1080 1080,1080"), "#3e3226")
        g = skia.Path()
        for y in range(700, 1080, 9):
            g.addRect(skia.Rect.MakeXYWH(1081, y, 28, 3))
        fill(c, g, "#7a6a56", a=0.55, blur=0.5)
        g = skia.Path()
        for y in range(902, 1080, 15):
            g.addPath(P("1016,%d 1058,%d 1058,%d 1016,%d" % (y, y + 8, y + 13, y + 5)))
        fill(c, g, "#f2f0f4", a=0.85, blur=0.5)
        fill(c, P("1060,662 1078,667 1078,1080 1060,1080"), "#ddd1c3")
        fill(c, P("1110,672 1125,676 1125,1080 1110,1080"), "#e2d6c8")
        fill(c, P("1005,650 1013,652 1013,1080 1005,1080"), "#f4eee4")
        gl = [(1054, y, 3.5) for y in range(752, 876, 11)] + [(1105, y, 4.5) for y in range(792, 1005, 30)]
        fill(c, glints(gl, 3, wedge=0.3), WHITE, a=0.92, blur=0.4)
        fill(c, P("1005,960 1378,1010 1378,1080 1005,1080"), "#3a2e24", a=0.28, blur=24)
    stroke(c, P("1484,767 1446,1080"), "#fdf9f0", 3.6, a=0.92, blur=0.7)
    stroke(c, P("1408,712 1378,1080"), "#f4eee0", 2.2, a=0.6, blur=0.7)
    # ---- roof: white slab, fascia with the shadow line under it, tan apron at the right
    fill(c, P("1003,622 1408,712 1404,762 1046,655 1005,650"), "#bfb09c")
    with clip(c, P("1003,622 1408,712 1404,762 1046,655 1005,650")):
        sc = skia.Path()
        for k in range(40):
            x = 1010 + 396 * r.random()
            blot(sc, x, 640 + 0.26 * (x - 1010) + 30 * (r.random() - 0.3), 10 + 26 * r.random(), 4 + 7 * r.random(), r, n=6, rot=15)
        fill(c, sc, "#efe8dc", a=0.5, blur=1.0)
    stroke(c, P("1046,653 1200,699 1404,760"), "#6a5a48", 2.4, a=0.55, blur=0.7)
    fill(c, RB_OUT, "#dcd3c3")
    fill(c, RB_APRON, shader=lin((1430, 650), (1560, 760), ["#b4a48e", "#b9a891", "#c8baa4"]))
    with clip(c, RB_OUT):
        sc = skia.Path()
        for k in range(60):
            blot(sc, 1010 + 660 * r.random(), 560 + 200 * r.random(), 6 + 20 * r.random(), 3 + 6 * r.random(), r, n=6, rot=16)
        fill(c, sc, "#a89c84", a=0.4, blur=1.2)
    stroke(c, P("1408,712 1484,767 1697,613"), WHITE, 3.6, a=0.95, blur=0.6)
    stroke(c, P("1003,622 1408,712"), WHITE, 2.6, a=0.9, blur=0.6)
    # dark slots in the white ledge (two rows at the left end, then one)
    for spec in ("1114,601 1190,625 1190,633 1114,609", "1200,628 1262,647 1262,655 1200,636", "1272,650 1330,668 1330,677 1272,659",
                 "1340,671 1396,689 1396,698 1340,680", "1140,634 1188,649 1188,656 1140,641"):
        fill(c, path(spec.replace(" ", "! ") + "!"), "#5a4c38", a=0.9, blur=0.7)
    for (x, y) in ((1210, 672), (1220, 676), (1232, 679), (1243, 682), (1262, 694), (1272, 698)):
        fill(c, ellipse(x, y, 1.6, 3.4), "#6a5a48", a=0.7, blur=0.4)
    # deck: olive, darker to the right, pale patch under the crown, dark blotches, ribs towards the front corner
    fill(c, DECK, shader=lin((1110, 580), (1590, 570), ["#aaa184", "#958c70", "#746d52"]))
    with clip(c, DECK):
        fill(c, P("1290,520 1420,524 1420,556 1280,548"), "#aca486", a=0.75, blur=3)
        sc = skia.Path()
        for (x, y) in ((1386, 532), (1369, 546), (1345, 558), (1386, 570), (1360, 597), (1284, 585), (1300, 548), (1240, 566), (1200, 584),
                       (1176, 572), (1260, 610), (1320, 620)):
            blot(sc, x, y, 16 + 10 * r.random(), 9 + 5 * r.random(), r, n=6)
        fill(c, sc, "#5e583e", a=0.7, blur=1.2)
        tex_fill(c, DECK, noise(0.03, 0.08, 3, 21), a=0.6, blend="soft")
        fill(c, RIBS.path(), "#6e6850", a=0.8, blur=2)
        fill(c, vbars(RIBS, 9, 132, w=0.5, edge=False), "#4a4430", a=0.85, blur=0.8)
        fill(c, vbars(RIBS, 9, 133, w=0.12, u0=0.055, u1=1.055, edge=False), "#b0a888", a=0.55, blur=0.6)
    for F, n in ((RAIL_BL, 26), (RAIL_FL, 34), (RAIL_FR, 17)):
        fill(c, F.path(), "#4e4834")
        fill(c, vbars(F, n, 134 + n, w=0.24, jit=0.35, vjit=0.2), "#ddd5c2", a=0.8, blur=0.4)
        a_, b_ = F.pt(0, 1), F.pt(1, 1)
        stroke(c, line(a_[0], a_[1], b_[0], b_[1]), WHITE, 2.0, a=0.8, blur=0.4)
    # ---- crown (plant room): white end walls and panels, dark top, louvred face with rows of white dots
    fill(c, CROWN, "#6e6a4c")
    with clip(c, CROWN):
        fill(c, P("1403,401 1497,399 1538,411 1538,452 1403,432"), "#625e44")
        fill(c, P("1333,410 1400,398 1403,432 1333,437"), "#f2eeea")
        fill(c, P("1538,428 1562,430 1608,455 1600,461 1538,452"), "#f0ece8")
        fill(c, CROWN_FACE.path(), shader=lin((1330, 0), (1600, 0), ["#6e6a50", "#5e5a40", "#504c36"]))
        fill(c, hbars(CROWN_FACE, 5, 141, th=0.12, v0=0.0, v1=1.0, at=0.0), "#cfc7a8", a=0.6, blur=0.5)
        fill(c, bands(CROWN_FACE, 5, 142, th=0.56, run=(0.3, 0.8), gap=0.03, dens=0.88), "#45412c", a=0.78, blur=0.7)
        dots = skia.Path()
        for y0 in (463, 490, 509, 528):
            for k in range(7):
                x = 1486 + 13 * k
                dots.addOval(skia.Rect.MakeXYWH(x - 3, y0 + 0.17 * (x - 1483) - 2.2, 6.5, 4.4))
        fill(c, dots, WHITE, a=0.92, blur=0.4)
        fill(c, rect(1410, 482, 59, 14, 4), "#f2eeea", a=0.95, blur=0.5)
        fill(c, ellipse(1509, 473, 12, 5), "#f2eeea", a=0.9, blur=0.5)
        fill(c, P("1378,437 1390,438 1390,458 1379,457"), "#f2eeea", a=0.9)
        stroke(c, line(1362, 483, 1403, 490), "#dcd4bc", 2.4, a=0.8, blur=0.5)
        fill(c, P("1599,456 1612,458 1611,546 1598,543"), "#ecebf2")
        stroke(c, line(1580, 463, 1586, 532), "#f0ece4", 4, a=0.9, blur=0.5)
        fill(c, ellipse(1586, 536, 7, 7), "#4a4630", a=0.9, blur=0.8)
        fill(c, P("1321,411 1330,407 1330,502 1321,502"), "#f4f0ea")
    stroke(c, path("1321,414 1330,404 1400,395 1493,397 1540,408 1575,430 1612,456", closed=False), WHITE, 2.2, a=0.75, blur=0.5)
    stroke(c, path("1403,432 1470,442 1538,452 1600,461", closed=False), "#efe9dc", 2.4, a=0.85, blur=0.5)


# ---------------------------------------------------------------------------------------- left building LB
LB_ROOF = P("62,520 162,499 257,558 150,566")
LBR = Face((150, 566), (257, 558), (290, 760), (190, 800))
LBL = Face((62, 520), (150, 566), (190, 800), (70, 700))


def draw_left_building(c):
    """the grey-pink tower whose top shows above the ledge: 16 floors of pale bars with dark dots"""
    fill(c, LBL.path(), shader=lin((0, 520), (0, 760), ["#d2c8c0", "#b8aca2"]))
    fill(c, bands(LBL, 16, 123, th=0.5, run=(0.2, 0.6), gap=0.05, dens=0.8), "#e8e0d8", a=0.8, blur=0.6)
    fill(c, LBR.path(), shader=lin((0, 560), (0, 780), ["#dcd2ca", "#c4b8ae", "#a89c92"]))
    fill(c, bands(LBR, 16, 121, th=0.55, run=(0.3, 0.8), gap=0.03, dens=0.9), "#eee6de", a=0.85, blur=0.6)
    fill(c, ticks(LBR, 16, 6, 122, p=0.2, w=(0.3, 0.5), h=(0.4, 0.7), kind="quad"), "#6e645c", a=0.55, blur=0.8)
    fill(c, vbars(LBR, 4, 124, w=0.08), "#a69a90", a=0.5, blur=0.8)
    stroke(c, P("257,558 290,760"), "#efe8e0", 2.4, a=0.8, blur=0.6)
    stroke(c, P("150,566 190,800"), "#f6f0ea", 1.6, a=0.5, blur=0.6)
    fill(c, LB_ROOF, shader=lin((62, 0), (257, 0), ["#bfb5ad", "#c8beb6", "#c2b6ae"]))
    with clip(c, LB_ROOF):
        fill(c, P("70,522 150,508 180,540 110,552"), "#b0a8a0", a=0.6, blur=3)
        for spec in ("162,512 190,520 188,528 160,520", "172,536 218,546 216,554 170,544"):
            fill(c, P(spec), "#e8e0da", a=0.85, blur=0.8)
        for (x, y) in ((134, 514), (147, 516)):
            fill(c, ellipse(x, y, 3, 4), "#6a625c", a=0.7, blur=0.6)
    stroke(c, P("62,520 162,499 257,558"), "#e8e0d8", 1.8, a=0.7, blur=0.5)
    stroke(c, P("62,520 150,566 257,558"), "#f4eee8", 1.8, a=0.6, blur=0.5)


# ---------------------------------------------------------------------------------------- the whole plate
FRAME = rect(0, 0, 1920, 1080)


def draw_bg(c):
    with layer(c, blur=1.1):
        draw_sky(c)
        draw_far_city(c)
        draw_horizon_haze(c)                               # the gold band, bleeding down over the far city
        fill(c, ellipse(1180, 175, 330, 60), "#e2cf58", a=0.1, blur=45)       # ... most of all right of centre
        fill(c, P("1500,190 1920,200 1920,340 1500,330"), "#e6e2dc", a=0.35, blur=45)     # the right stays grey-white
        draw_valley(c)
        draw_valley_smoke(c)
        draw_right_ground(c)
        draw_back_towers(c)
        draw_horizon_haze(c, k=0.3, bleed=0.6)             # and a breath of it over the back towers' tops
        draw_main_tower(c)
        draw_right_building(c)
        draw_mid_fragments(c)
        draw_front_block(c)
        draw_left_building(c)
        draw_lower_wall(c)
        draw_ledge(c)
    # warm haze round the back towers; paper: a slow mottle and a fine tooth
    c.drawPaint(paint(shader=rad((660, 250), 360, ["#ffe6a038", "#ffe6a012", "#ffe6a000"], [0, 0.5, 1]), blend="screen"))
    tex_fill(c, FRAME, noise(0.012, 0.012, 4, 5), a=0.12, blend="soft")
    tex_fill(c, FRAME, noise(0.3, 0.3, 2, 9), a=0.08, blend="soft")
