"""460 (held 455..461 under the pull-back's camera, tweened to the narrow eye of 465 on 462..463) typed again, and L's whole reflection in its iris. Switched in by ONE line at the end of shots/s09_rooftop_zoom.py: _eye6 = _eye; from .s09_rooftop_zoom_eye9 import eye as _eye See NOTES below."""
import math

from dn import *
import numpy as np
import skia

__all__ = ["eye"]


def eye(c, t, P, side, refl=0.0):
    return _eye9(c, t, P, side, refl)


from . import s09_rooftop_zoom as Z          # noqa: E402


def _rekey(name, spec, frame=460.0):
    """Type the key `frame` of the zoom module's shape `name` again (same point count)."""
    old = [k for k in Z._SH[name] if k[0] == float(frame)]
    assert len(old) == 1, (name, frame)
    Z._SH[name] = [k for k in Z._SH[name] if k[0] != float(frame)]
    Z.K(name, frame, spec)
    new = [k for k in Z._SH[name] if k[0] == float(frame)][0]
    assert len(new[1]) == len(old[0][1]), (name, len(new[1]), len(old[0][1]))


# ---- KEY 460 of the eye (screen pixels of 460)
# the opening: left end, the upper edge left to right (5), the outer corner, the lower edge back (4)
_rekey("r_white", "742,535! 800,418 900,406 1000,402 1100,404 1200,428 1290,492! 1255,540 1170,612 1020,678 850,655")
# the lid band: left end, upper edge (5), outer end, lower edge back (5)
_rekey("r_lash", "740,416! 800,392 883,380 983,372 1083,376 1210,404 1310,482! 1240,452 1183,420 1100,404 983,402 850,412")
_rekey("r_iris", "983,530 1160,530")
_rekey("r_hi", "1107,450 1164,450")
_rekey("r_wl", "746,518! 790,522 822,560 826,612 800,618 760,580")
_rekey("r_wr", "1172,478! 1262,500 1250,545 1196,600 1120,650 1160,570")
_rekey("r_fold", "720,392,4 830,362,16 980,350,20 1120,356,16 1230,392,3")
_rekey("r_low", "765,600,2 880,668,4 1030,690,5 1190,622,4 1285,505,2")
_rekey("r_bag", "1000,716,1 1150,690,4 1250,630,5 1330,545,1")


# ---- KEY 455 of the eye (screen pixels of 455: a closer drawing of its own; the frame is soft with zoom blur).  The
# shapes tween 455 -> 460 over frames 455 .. 460.  Landmarks: opening 456,563 .. 1461,513, top 961,258, lowest point
# 1010,755; iris 978,513 radius 278; glint 1150,363 (94 x 61); L: blue light 928,391, chin 956,630, shoulders 783 ..
# 1239 (his picture is about 1.5 times the size it has on 460).
def _key455(name, spec):
    assert not [k for k in Z._SH[name] if k[0] == 455.0], name
    n = len(Z._SH[name][0][1])
    Z.K(name, 455, spec)
    assert len(Z._SH[name][0][1]) == n, name


_key455("r_white", "456,563! 572,402 739,302 961,258 1183,280 1350,369 1461,513! 1400,620 1250,715 1010,755 700,712")
_key455("r_lash", "450,560! 560,372 730,268 961,222 1190,246 1365,340 1480,515! 1350,372 1183,284 961,262 739,306 572,406")
_key455("r_iris", "978,513 1256,513")
_key455("r_hi", "1150,363 1244,363")
_key455("r_refl", "1000,515 1270,515")
_key455("r_wl", "500,548! 600,500 700,520 716,640 660,700 560,650")
_key455("r_wr", "1245,400! 1400,450 1425,560 1350,650 1230,715 1262,580")
_key455("r_fold", "470,470,6 620,300,24 880,205,30 1180,215,24 1420,330,5")
_key455("r_low", "480,600,3 700,725,6 1010,770,8 1280,720,6 1470,520,3")
_key455("r_bag", "1000,800,2 1250,770,6 1420,680,7 1530,560,2")

# ---- the deep shade on the eyeball's upper left, beside the iris under the lid (460: 780,470 #2b151a): a shape of this
# module (keys 455 and 460; it fades out towards the narrow eye)
Z.K("e9_shl", 460, "744,430 790,420 850,416 838,470 800,520 760,500")
Z.K("e9_shl", 455, "470,540 540,400 680,330 720,400 690,470 600,520")

# ---- L IN THE IRIS (pixels of 460; the anchor r_refl is 985,530 with radius 180)
# his hair: the lower edge runs along the shoulders' tops and hangs over the face as a ragged fringe (tips 904,551 /
# 920,559 / 939,542 / 973,556); the rest of the mop is lost in the dark iris
_L_HAIR = path("824,584 847,573 884,555 899,548! 904,552! 909,541! 914,548! 920,560! 926,545! 933,540! 939,543! 946,534! "
               "954,541! 962,538! 973,557! 979,543! 986,552! 990,546! 1007,562 1036,561 1064,571 1099,602! 1085,540 "
               "1050,478 1000,440 950,426 900,432 860,462 836,512")
_L_SHIRT = path("824,582 847,572 884,554 901,549! 905,568 916,594 950,616! 967,611 984,591 990,566! 1007,562 1036,561 "
                "1064,571 1099,602 1135,640! 1110,700 1040,716 960,720 880,714 815,690! 798,640 806,605")
_L_FACE = path("901,549! 904,574 916,594 933,608 950,615 967,611 984,591 990,568 988,548! 960,540 930,540")
_L_NECK = path("916,596! 933,609 950,616 967,611 984,592! 978,625 962,645 950,640 938,628")
_L_BLUE = path("967,574 1000,570 1030,590 1034,625 1028,645! 990,650! 975,620 968,596")
_L_FRINGE = ["912,528,1 908,544,5 904,560,0.5", "926,530,1 923,550,5 920,568,0.5", "944,522,1 941,538,4.5 939,552,0.5",
             "962,530,1 968,548,5 973,564,0.5", "980,535,1 985,549,4.5 988,562,0.5",
             "903,548,1 906,570,3.5 914,590,3 924,606,0.5"]                    # the long strand down his cheek
_L_FOLDS = [("844,579,1 853,594,5 863,609,4 871,621,1", "#2a2632", 1.0),       # the dark slash on his right shoulder
            ("876,560,1 884,582,3 893,605,1", "#c8c3ce", 0.9),                # folds of the shirt: 860,640
            ("827,590,1 831,608,3 836,625,1", "#c8c3ce", 0.9),
            ("910,612,1 924,628,3 939,642,1", "#a0a3bd", 0.9),
            ("1026,650,1 1031,656,3 1029,664,1", "#6974a0", 0.9)]


def _reflection(c):
    """L as he is mirrored in the iris.  Call inside a clip to the iris."""
    fill(c, _L_SHIRT, shader=lin((820, 600), (1140, 690), ["#e7e3eb", "#efe9f6"]), blur=1.6)     # 870,600 / 1060,620
    fill(c, _L_BLUE, "#6974a0", a=0.6, blur=7.0)                               # 1000,610
    fill(c, _L_NECK, "#a0a3bd", blur=1.5)                                      # 950,628
    fill(c, _L_FACE, "#eceaf7", blur=1.0)                                      # 945,595
    taper(c, "939,564,1 949,563,3 959,564,1", color="#a0a3bd", a=0.8, blur=1.2)                  # nose
    taper(c, "930,579,1 945,578,2.2 958,578,2.2 964,580,1", color="#57536a", blur=0.6)           # mouth
    taper(c, "941,634,1 951,642,2.5 961,645,2.5 973,634,1", color="#efe9f6", blur=0.8)           # collar's edge
    for spec, colr, a in _L_FOLDS:
        taper(c, spec, color=colr, a=a, blur=1.0)
    fill(c, "902,549 930,543 960,543 989,549 988,564 960,559 930,559 904,564", "#a0a3bd", a=0.7, blur=2.0)   # shade under the fringe
    fill(c, _L_HAIR, "#0c1019", blur=1.0)                                      # his hair, nearly lost in the iris (960,500 #111420)
    fill(c, ellipse(917, 442, 58, 40), shader=rad((917, 442), 60, ["#13245c", "#102454", "#0f1f4800"], [0, 0.45, 1.0]),
         blur=4.0)                                                             # the blue light on it: 925,450 / 910,440
    for st in _L_FRINGE:
        taper(c, st, color="#111420", blur=0.6)


def _eye9(c, t, P, side, refl=0.0):
    st = Z._st(t)
    if side != "r" or st >= 465.0:
        return Z._eye6(c, t, P, side, refl)
    u = max(0.0, (st - 460.0) / 5.0)                 # 0: the wide eye of 460 .. 1: the narrow eye of 465
    S, _p, _circ = Z.S, Z._p, Z._circ
    wh = _p("r_white", t)
    fill(c, wh, P["wsh"])
    cx, cy, r = _circ("r_iris", t)
    with clip(c, wh):
        iris = circle(cx, cy, r)
        fill(c, iris, mix("#070e17", mix(P["iris"], "#000000", 0.15), u))                 # 1000,470
        if u < 1.0:                                  # the iris' dull maroon rim (812,500 #1a0e0e; 1140,560 #453d42)
            fill(c, iris, a=1.0 - u, shader=rad((cx, cy), r, ["#1a0e0e00", "#1a0e0e00", "#1a0e0e", "#453d42"],
                                                [0.0, 0.72, 0.9, 1.0]))
        fill(c, circle(cx, cy, r * 0.42), mix(P["iris"], "#000000", 0.4), a=u, blur=r * 0.08)
        rf = min(1.0, refl * 1.6)
        if rf > 0.0:
            ax, ay, ar = _circ("r_refl", t)
            with clip(c, iris):
                with xf(c, ax - 985.0 * ar / 180.0, ay - 530.0 * ar / 180.0, s=ar / 180.0):
                    if u < 1.0:
                        with layer(c, a=rf * (1.0 - u)):
                            _reflection(c)
                    if u > 0.0:
                        with layer(c, a=rf * u):
                            Z.draw_reflection(c)
        Pw, Cw, _ = S("r_white", t)
        stroke(c, path((Pw[:7], Cw[:7], None), closed=False), mix(P["ink"], "#000000", 0.3),
               r * (0.40 + (float(Z._LIDSH(t)) - 0.40) * u), a=0.7 + 0.1 * u, blur=r * 0.10)
        if u < 1.0:
            fill(c, _p("e9_shl", t), "#2b151a", a=0.7 * (1.0 - u), blur=r * 0.05)
        with clip(c, iris, diff_=True):
            fill(c, _p("r_wl", t), mix(mix(P["white"], P["wsh"], 0.45), P["white"], u), blur=r * 0.008)   # 785,570
            fill(c, _p("r_wr", t), P["white"], blur=r * 0.008)
        hx, hy, hr = _circ("r_hi", t)
        fill(c, ellipse(hx, hy, hr, hr * (0.66 + 0.08 * u)), P["hi"], blur=hr * 0.16)
    lk = mix(P["ink"], "#000000", 0.35 + 0.1 * u)                              # the lid band: 983,388 (#2e2427)
    fill(c, _p("r_lash", t), lk, blur=(1.0 - u) * r * 0.008)
    if u > 0.0 and "r_tail" in Z._SH:
        taper(c, S("r_tail", t), color=lk, a=u)
    fk = ramp(t, 460.0, 465.0, 0.0, 1.0)
    taper(c, S("r_fold", t), color=mix(mix(P["skin"], P["ink"], 0.6), P["ink"], fk), a=0.5 + 0.3 * fk,
          blur=(1.0 - fk) * r * 0.02)
    # the lower lid: a softer, greyer line on the wide eye (1030,692 #5b5963)
    taper(c, S("r_low", t), color=mix(mix(P["ink"], P["skin"], 0.45), P["ink"], u), a=0.85, blur=(1.0 - u) * r * 0.006)
    taper(c, S("r_bag", t), color=P["ink"], a=0.3)
    taper(c, S("r_brow", t), color=mix(P["ink"], "#000000", 0.45))
    for i in range(len(Z._LASHES)):
        taper(c, S("ll%d" % i, t), color=P["ink"], a=0.8)
