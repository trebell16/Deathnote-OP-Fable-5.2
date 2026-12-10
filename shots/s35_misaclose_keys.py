"""Pose A of the face is typed in the screen coordinates of frame 3812 (drawing 2), pose A of the hair in those of frame 3825 (drawing 4, registered with key4), pose B in those of frame 3880 (drawing 14); both strings of a shape have the same number of points so that they can be in-betweened. A hair shape without a typed B is carried to pose B by HAIR_LM: landmark between them written here (thin-plate spline). See s35_misaclose.py for the notes."""
import math

from dn import *
import numpy as np

OFF4 = np.array([-244.5, -7.5])
OFF14 = np.array([-329.0, -167.0])

HAIR_LM = [
    # upper left: three drops, lock L1 (top, drop, tip), lock L2 (highlight, both tips)
    (652, 167, 660, 27), (678, 206, 670, 66), (632, 247, 620, 109),
    (765, 140, 780, 0), (855, 398, 810, 210), (870, 434, 836, 252), (845, 439, 816, 242),
    (852, 150, 832, 75), (923, 352, 854, 216), (952, 333, 880, 210),
    # forehead and crown: lock tips from left to right, hair tie
    (934, 72, 895, 10), (1170, 347, 1120, 165), (1201, 398, 1140, 200), (1257, 348, 1177, 213),
    (1300, 257, 1209, 113), (1345, 397, 1269, 389), (1400, 417, 1304, 421), (1445, 280, 1362, 126),
    (1470, 48, 1428, 28),
    # fringe spikes over the eyes (the dim locks inside them follow)
    (885, 578, 780, 307), (907, 563, 804, 350), (960, 553, 857, 372), (978, 512, 905, 345), (1099, 503, 1010, 330),
    (1147, 512, 1090, 340), (1165, 573, 1100, 405),
    # right of the face: spikes over cheek and neck, two blade tips
    (1212, 598, 1116, 563), (1265, 838, 1179, 702), (1360, 918, 1258, 869), (1438, 870, 1364, 836),
    (1266, 680, 1200, 640), (1284, 599, 1216, 560),
    # twin tail: contour, strand tip, blades, wet streaks, drops, lower edge
    (1731, -5, 1685, 0), (1799, 312, 1735, 316), (1797, 480, 1729, 480), (1763, 871, 1710, 858),
    (1713, 1095, 1699, 1095), (1500, 400, 1467, 332), (1535, 897, 1460, 863), (1611, 150, 1605, 187),
    (1633, 200, 1636, 260), (1586, 183, 1542, 183), (1484, 342, 1414, 338), (1470, 559, 1380, 510),
    (1625, 1095, 1621, 1095), (1540, 905, 1482, 924),
    # left contour, outer strands, the big lock by the cheek, drops, hair tips at the lower left
    (690, 0, 605, 0), (580, 240, 562, 150), (596, 400, 552, 230), (541, 350, 515, 350), (615, 950, 522, 813),
    (612, 913, 527, 745), (637, 490, 590, 350), (698, 561, 648, 470), (714, 1042, 660, 1050), (654, 642, 585, 623),
    (706, 756, 634, 743), (717, 800, 642, 782), (789, 1042, 746, 1006), (812, 1066, 769, 1077), (850, 1100, 801, 1050),
    (912, 1020, 838, 1003), (947, 1090, 878, 1080), (654, 1100, 600, 1090),
]


def _tps_u(r2):
    return np.where(r2 > 1e-9, r2 * np.log(np.maximum(r2, 1e-9)), 0.0)


def _tps_fit(src, dst, lam):
    n = len(src)
    d2 = ((src[:, None, :] - src[None, :, :]) ** 2).sum(-1)
    K = _tps_u(d2) + lam * np.eye(n)
    Pm = np.concatenate([np.ones((n, 1)), src], 1)
    A = np.zeros((n + 3, n + 3))
    A[:n, :n] = K
    A[:n, n:] = Pm
    A[n:, :n] = Pm.T
    b = np.zeros((n + 3, 2))
    b[:n] = dst
    return np.linalg.solve(A, b)


_LM = np.array(HAIR_LM, float)
_SRC, _DST = _LM[:, :2], _LM[:, 2:]
_W = _tps_fit(_SRC, _DST, lam=3.0e4)


def tps(src, dst, lam):
    """Smooth map R2 -> R2 through landmark pairs (thin-plate spline with smoothing lam); returns a function."""
    src = np.asarray(src, float)
    W = _tps_fit(src, np.asarray(dst, float), lam)

    def f(Q):
        Q = np.asarray(Q, float)
        d2 = ((Q[:, None, :] - src[None, :, :]) ** 2).sum(-1)
        return _tps_u(d2) @ W[:-3] + np.concatenate([np.ones((len(Q), 1)), Q], 1) @ W[-3:]
    return f


def warp_ab(Q):
    """Hair points in frame-3825 coordinates -> where that hair sits in pose B (frame 3880)."""
    Q = np.asarray(Q, float)
    d2 = ((Q[:, None, :] - _SRC[None, :, :]) ** 2).sum(-1)
    return _tps_u(d2) @ _W[:-3] + np.concatenate([np.ones((len(Q), 1)), Q], 1) @ _W[-3:]


def to_b(Pa):
    """Pose-A points (frame 3812 coordinates) carried to pose B by the hair landmarks."""
    return warp_ab(np.asarray(Pa, float) + OFF4)


_K = {}
BAD = []          # shapes whose A and B point counts differ (the shot file's self-check prints them)


TM = 72.0 / 161.0          # the head's lift progress (shot file: _lift) on drawing 10
_KM = {}                   # name -> (Pm, Em)
_GRP = {}                  # name -> "face" | "hair"

FACE_LM_M = [
    (1061, 456, 1032, 375), (817, 543, 766, 460),            # iris centres, right and left eye
    (1010, 452, 980, 372), (1140, 452, 1104, 363),            # right eye: inner end of the lid, outer corner
    (766, 538, 729, 462), (854, 533, 817, 456),               # left eye: both ends of the lid
    (922, 584, 871, 499), (972, 641, 903, 558),               # nose highlight: apex, lower right corner
    (888, 652, 834, 558), (935, 692, 868, 618),               # nose contour: top, end
    (956, 745, 882, 677), (1050, 734, 980, 672),              # mouth corners
    (1056, 889, 996, 870), (966, 851, 916, 830),              # chin, left end of the jaw line
    (1288, 683, 1240, 682), (1150, 819, 1098, 785),           # right end of the jaw, tip of the lit cheek
    (1224, 413, 1146, 428), (1178, 526, 1130, 560),           # lit cheek: top, left edge
    (1022, 378, 985, 294), (780, 471, 735, 375),              # brows
    (741, 423, 702, 367), (1006, 323, 976, 245), (1226, 433, 1182, 350),      # forehead (under the fringe)
    (1246, 533, 1215, 480),                                   # temple under the hair
]
HAIR_LM_M = [
    # drops caught in the hair: three at the upper left, two over the left eye (the bright specks in the twin
    # tail were tried too and dropped: they do not ride with the hair and bent the tail's shapes)
    (643, 131, 642, 59), (668, 160, 659, 90), (621, 223, 613, 145), (856, 400, 821, 271), (845, 440, 818, 311),
    # fringe spikes over the face, left to right (the hair falls back faster than the face rises)
    (885, 578, 806, 404), (907, 563, 840, 450), (960, 553, 881, 470), (978, 512, 940, 420), (1099, 503, 1052, 390),
    # spikes right of the face, down to the collar
    (1147, 512, 1132, 440), (1165, 573, 1140, 505), (1212, 619, 1178, 580), (1223, 669, 1195, 605),
    (1265, 838, 1258, 750), (1318, 880, 1305, 812), (1360, 918, 1337, 862), (1384, 918, 1368, 896),
    (1438, 870, 1418, 848),
    # outer contour of the twin tail
    (1731, -5, 1700, -3), (1799, 312, 1775, 300), (1797, 480, 1772, 470), (1763, 871, 1730, 860),
    (1713, 1095, 1707, 1095), (1625, 1095, 1623, 1095),
]
# everywhere else the hair is taken to be half way: the 3825 -> 3880 landmarks at the head's progress TM
_NEAR = np.array(HAIR_LM_M, float)[:, :2]
for _a in HAIR_LM:
    if np.min(np.hypot(_NEAR[:, 0] - _a[0], _NEAR[:, 1] - _a[1])) > 60.0:
        HAIR_LM_M.append((_a[0], _a[1], _a[0] + (_a[2] - _a[0]) * TM, _a[1] + (_a[3] - _a[1]) * TM))

_MAPS = {}


def _carry_mid(grp, A, Pb):
    """Pose-A points (frame 3825 coordinates) -> the middle key, for a shape without a typed one."""
    if grp not in _MAPS:
        # "face" and "hair" ride on their landmarks; any other group ("free") is a plain in-between of A and B
        lm = np.array({"face": FACE_LM_M, "hair": HAIR_LM_M}.get(grp, []), float).reshape(-1, 4)
        _MAPS[grp] = tps(lm[:, :2], lm[:, 2:], lam=1.0e3 if grp == "face" else 1.0e4) if len(lm) >= 4 else None
    f = _MAPS[grp]
    return A + (Pb - A) * TM if f is None else f(A)


def mid(name, M):
    """Type the breakdown key of a registered shape (frame 3855 coordinates, same point count as A and B)."""
    Pm, Cm, Em = pts(M)
    Pa = _K[name][0]
    if len(Pm) != len(Pa):
        BAD.append((name + " (mid)", len(Pa), len(Pm)))
        return name
    _KM[name] = (Pm, _KM[name][1] if Em is None else Em)
    return name


def mid_blend(name, fx, fy=None):
    """Breakdown key as a plain in-between of A and B at the given fractions (parts that move evenly)."""
    Pa, Ca, Ea, Pb, Eb, w = _K[name]
    A = Pa + OFF4
    _KM[name] = (A + (Pb - A) * np.array([fx, fx if fy is None else fy]), _KM[name][1])
    return name


def key(name, A, B=None, lag=0.0, grp="face"):
    """Register a shape. lag: 0 = moves with the head, 1 = the lowest points follow with the full hair delay."""
    Pa, Ca, Ea = pts(A)
    if B is not None:
        Pb, Cb, Eb = pts(B)
        if len(Pb) != len(Pa):
            BAD.append((name, len(Pa), len(Pb)))
            B = None
    if B is None:
        Pb, Eb = to_b(Pa), Ea
    else:
        if Ea is not None and Eb is None:
            Eb = Ea
    # per-point lag weight: 0 at the top of the shape, `lag` at its lowest point (hair hangs down)
    y = Pa[:, 1]
    span = max(float(y.max() - y.min()), 1e-6)
    w = lag * ((y - y.min()) / span) ** 1.5
    _K[name] = (Pa, Ca, Ea, Pb, Eb, w)
    _GRP[name] = grp
    _KM[name] = (_carry_mid(grp, Pa + OFF4, Pb), None if Ea is None else Ea + (Eb - Ea) * TM)
    return name


def set_b(name, B):
    Pb, Cb, Eb = pts(B)
    Pa, Ca, Ea, _, Eb0, w = _K[name]
    if len(Pb) != len(Pa):
        BAD.append((name + " (B)", len(Pa), len(Pb)))
        return name
    _K[name] = (Pa, Ca, Ea, Pb, Eb0 if Eb is None else Eb, w)
    return name


def key4(name, A, B=None, lag=0.0, grp="face"):
    """Register a shape whose pose A was typed on frame 3825 (drawing 4, where the whole head and the twin tail are
    on screen); it is stored in frame-3812 coordinates like every other key."""
    Pa, Ca, Ea = pts(A)
    return key(name, (Pa - OFF4, Ca, Ea), B, lag, grp)


class Pose:
    """off: slide offset of pose A (drawings 0..4); t: 0 = pose A (at drawing 4's place) .. 1 = pose B;
    tl: the same progress a little earlier in time (what lagging hair tips use); parts may use their own t."""

    def __init__(self, off=(0.0, 0.0), t=0.0, tl=None, eye=None, mouth=None):
        self.off = np.asarray(off, float)
        self.t = float(t)
        self.tl = self.t if tl is None else float(tl)
        self.eye = self.t if eye is None else float(eye)
        self.mouth = self.t if mouth is None else float(mouth)
        self.warp = None          # optional function (n, 2) -> (n, 2) applied to every shape (the slide drawings)
        self.tmL = self.tmR = TM  # value of each eye's own progress on the breakdown drawing


def _seg(ti, tm):
    """Progress 0..1 -> its share of the two halves A -> M and M -> B."""
    ti = np.asarray(ti, float)
    return np.clip(ti / tm, 0.0, 1.0), np.clip((ti - tm) / (1.0 - tm), 0.0, 1.0)


def P(name, pose, t=None, tm=None):
    """Point spec (P, corners, widths) of a shape in the given pose. t: the progress this shape follows (default
    the head's); tm: the value of that progress on the breakdown drawing (default TM)."""
    Pa, Ca, Ea, Pb, Eb, w = _K[name]
    tt = pose.t if t is None else t
    if tt <= 0.0 and pose.tl <= 0.0:
        Q = Pa + pose.off
        return (pose.warp(Q) if pose.warp is not None else Q), Ca, Ea
    A = Pa + OFF4
    if np.any(w > 0) and pose.tl != tt:
        ti = (tt + (pose.tl - tt) * w)[:, None]
    else:
        ti = tt
    Pm, Em = _KM[name]
    tmv = TM if tm is None else tm
    s1, s2 = _seg(ti, tmv)
    Q = A + (Pm - A) * s1 + (Pb - Pm) * s2
    E = Ea
    if Ea is not None and Eb is not None:
        e1, e2 = _seg(tt, tmv)
        E = Ea + (Em - Ea) * e1 + (Eb - Em) * e2
    return Q, Ca, E


def PT(a, b, pose, t=None, m=None, tm=None):
    """A single point (x, y) keyed in both poses (m: its place on the breakdown drawing, frame 3855)."""
    tt = pose.t if t is None else t
    a = np.asarray(a, float)
    if tt <= 0.0:
        q = a + pose.off
        return pose.warp(q[None, :])[0] if pose.warp is not None else q
    a4, b = a + OFF4, np.asarray(b, float)
    if m is None:
        return a4 + (b - a4) * tt
    s1, s2 = _seg(tt, TM if tm is None else tm)
    m = np.asarray(m, float)
    return a4 + (m - a4) * s1 + (b - m) * s2


def V(a, b, pose, t=None, m=None, tm=None):
    """A number keyed in both poses (m: its value on the breakdown drawing)."""
    tt = pose.t if t is None else t
    if m is None:
        return a + (b - a) * tt
    s1, s2 = _seg(tt, TM if tm is None else tm)
    return float(a + (m - a) * s1 + (b - m) * s2)
