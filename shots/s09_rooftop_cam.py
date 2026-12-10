"""On every key frame it is pinned in place by a 2D projective transform (a 3x3 matrix, the many-point version of pinning a flat pattern to four corners). The transform of a key is fitted here, at import, to landmark positions and long tower edges (two points anywhere on the edge). city_matrix(t)  ->  skia.Matrix for key time t (see pose_time in s09_rooftop.py) city_point(t, p) -> screen position of master point p"""
import math

import numpy as np
import skia
from scipy.optimize import least_squares

__all__ = ["MASTER", "VP", "PTS", "LINES", "OBS", "KEY_H", "city_h", "city_matrix", "city_point", "h_apply", "pin4"]

MASTER = 499
VP = (1960.0, 4850.0)        # where the tower verticals meet, master space (least squares over the long edges)

# ---------------------------------------------------------------------------------------------------
# Landmarks in master space (read on frame 499; entries marked * were first read on another key and
# carried into master space through that key's fitted transform, see `solve`)
# ---------------------------------------------------------------------------------------------------
PTS = {
    "T2a": (800, 46),      # tall narrow tower: top-left corner of its front face
    "T2b": (952, 38),      # its top-right corner
    "T2c": (767, 95),      # lower left corner of its top (chamfer)
    "T2cap": (917, 22),    # middle of the small cap on its roof
    "T4a": (1040, 387),    # low slab right of it: top-left of the small roof box
    "T4b": (1102, 385),    # top-right of the small roof box
    "T4c": (1126, 372),    # top-left of the long roof box
    "T4d": (1245, 350),    # top-right of the long roof box
    "T5a": (1229, 187),    # big complex on the right: top-left corner
    "T5b": (1358, 137),    # top of the edge between its faces A and B
    "T5box": (1444, 105),  # middle of the top of the small roof box on face B
    "T5n": (1500, 150),    # notch in the roof line (top of the edge between faces B and C)
    "T6a": (1637, 75),     # face C: top-left of the first big roof box
    "T6b": (1703, 57),     # its top-right
    "T6c": (1718, 45),     # top-left of the second big roof box
    "T6d": (1790, 25),     # its top-right
    "DKa": (1800, 275),    # dark box at the far right: bottom-left corner
}


def _toward_vp(p, d):
    """Point d pixels from p along the line from p to the vanishing point."""
    vx, vy = VP[0] - p[0], VP[1] - p[1]
    n = math.hypot(vx, vy)
    return (p[0] + vx / n * d, p[1] + vy / n * d)


# Long edges in master space: name -> (point on the edge, second point further down it)
LINES = {
    "T2L": (PTS["T2c"], (917, 692)),
    "T2R": (PTS["T2b"], (1025, 400)),
    "STL": ((983, 425), (1058, 833)),        # dark stripe (shaded side of the tall tower), left edge
    "STR": ((1033, 417), (1108, 833)),       # dark stripe, right edge
    "T5L": (PTS["T5a"], (1333, 833)),
    "T5AB": (PTS["T5b"], (1479, 1080)),      # edge between faces A and B
    "T5BC": (PTS["T5n"], (1533, 583)),       # edge between faces B and C
}

# ---------------------------------------------------------------------------------------------------
# Observations: key frame -> {"P": {landmark: (x, y)}, "L": {edge: ((x, y), (x, y))}}  (screen pixels)
# ---------------------------------------------------------------------------------------------------
OBS = {
    484: {"P": {"T2c": (1143, 143), "T2b": (1320, 122), "T2cap": (1278, 106), "T4a": (1366, 494), "T4b": (1438, 492),
                "T4c": (1472, 483), "T4d": (1620, 474), "T5a": (1618, 287)},
          "L": {"T2L": ((1143, 143), (1218, 870)), "T2R": ((1320, 122), (1344, 487)), "STL": ((1295, 522), (1344, 870)),
                "STR": ((1349, 513), (1388, 870)), "T5L": ((1618, 287), (1631, 487)), "T5AB": ((1797, 261), (1827, 870))}},
    489: {"P": {"T2c": (1049, 117), "T2b": (1184, 120), "T2cap": (1136, 100), "T4a": (1232, 472), "T4b": (1299, 470),
                "T4c": (1327, 461), "T4d": (1466, 448), "T5a": (1457, 270), "T5b": (1599, 232), "T5box": (1715, 200),
                "T5n": (1774, 250)},
          "L": {"T2L": ((1069, 522), (1099, 800)), "T2R": ((1184, 120), (1218, 489)), "STL": ((1169, 509), (1216, 944)),
                "STR": ((1218, 494), (1251, 978)), "T5L": ((1457, 270), (1516, 1000)), "T5AB": ((1599, 233), (1662, 1000)),
                "T5BC": ((1774, 250), (1827, 1000))}},
    494: {"P": {"T2c": (943, 83), "T2b": (1049, 91), "T2cap": (1009, 72), "T4a": (1113, 433), "T4b": (1182, 431),
                "T4c": (1207, 422), "T4d": (1340, 407), "T5a": (1321, 233), "T5b": (1460, 194), "T5box": (1552, 164),
                "T5n": (1604, 217), "T6a": (1760, 133)},
          "L": {"T2R": ((1049, 91), (1099, 456)), "STL": ((1054, 467), (1113, 889)), "STR": ((1102, 461), (1151, 889)),
                "T5L": ((1321, 233), (1340, 433)), "T5AB": ((1460, 194), (1527, 1000)), "T5BC": ((1604, 217), (1638, 778))}},
}


# ---------------------------------------------------------------------------------------------------
# Fitting
# ---------------------------------------------------------------------------------------------------
def h_apply(H, P):
    """Apply a 3x3 projective transform to (n, 2) points."""
    P = np.asarray(P, float).reshape(-1, 2)
    q = P @ H[:2, :2].T + H[:2, 2]
    w = P @ H[2, :2] + H[2, 2]
    return q / w[:, None]


def _sim_h(s, rot, tx, ty):
    r = math.radians(rot)
    cs, sn = math.cos(r) * s, math.sin(r) * s
    return np.array([[cs, -sn, tx], [sn, cs, ty], [0, 0, 1.0]])


_GRID = np.array([(x, y) for x in (300.0, 960.0, 1620.0) for y in (100.0, 540.0, 980.0)])


def _residuals(H, obs, pts, lines):
    """Pixel residuals of one key: landmark points, and edge points against the observed edge lines."""
    r = []
    for name, xy in obs.get("P", {}).items():
        if name in pts:
            r.extend(h_apply(H, [pts[name]])[0] - np.asarray(xy, float))
    for name, (p1, p2) in obs.get("L", {}).items():
        if name in lines:
            p1, p2 = np.asarray(p1, float), np.asarray(p2, float)
            d = p2 - p1
            nrm = np.array([-d[1], d[0]]) / (math.hypot(*d) + 1e-9)
            q = h_apply(H, lines[name])
            r.extend(((q - p1) @ nrm) * 0.8)
    return np.array(r, float)


def fit_key(obs, H0, pts=PTS, lines=LINES, prior=0.03):
    """Projective transform master -> key: least squares on the observations, starting from H0.

    First the best similarity on top of H0 (robust with few landmarks), then all eight numbers, with a weak
    pull towards that first answer so that directions the landmarks say nothing about stay sensible."""
    def sim_res(p):
        return _residuals(_sim_h(math.exp(p[0]), p[1], p[2], p[3]) @ H0, obs, pts, lines)

    s = least_squares(sim_res, np.zeros(4), x_scale=[0.05, 1.0, 20.0, 20.0]).x
    H1 = _sim_h(math.exp(s[0]), s[1], s[2], s[3]) @ H0
    H1 = H1 / H1[2, 2]
    g1 = h_apply(H1, _GRID)

    def full_res(h):
        H = np.append(h, 1.0).reshape(3, 3)
        return np.concatenate([_residuals(H, obs, pts, lines), (h_apply(H, _GRID) - g1).ravel() * prior])

    n_eq = 2 * len(obs.get("P", {})) + 2 * len(obs.get("L", {}))
    if n_eq < 10:
        return H1
    h = least_squares(full_res, H1.ravel()[:8], x_scale=np.abs(H1.ravel()[:8]) * 0.05 + np.array([1e-2, 1e-2, 5, 1e-2, 1e-2, 5, 1e-6, 1e-6])).x
    return np.append(h, 1.0).reshape(3, 3)


def solve(report=False):
    """Fit every key, walking outwards from the master key so that each fit starts from its neighbour's."""
    Hs = {MASTER: np.eye(3)}
    keys = sorted(OBS)
    order = [k for k in keys if k > MASTER] + [k for k in reversed(keys) if k < MASTER]
    for k in order:
        prev = min(Hs, key=lambda q: abs(q - k))
        Hs[k] = fit_key(OBS[k], Hs[prev])
        if report:
            r = _residuals(Hs[k], OBS[k], PTS, LINES)
            names = [n for n in OBS[k].get("P", {}) if n in PTS]
            print("key %d  rms %.1f px  max %.1f" % (k, math.sqrt((r ** 2).mean()), np.abs(r).max()))
            for i, n in enumerate(names):
                print("     %-6s %6.1f %6.1f" % (n, r[2 * i], r[2 * i + 1]))
            print("     lines", np.round(r[2 * len(names):], 1))
    return Hs


KEY_H = solve()
_KEYS = sorted(KEY_H)


def city_h(t):
    """3x3 transform master -> screen at key time t (entries blended between the neighbouring keys; the
    keys are only five frames apart and the blend is only seen on the two in-between frames)."""
    if t <= _KEYS[0]:
        return KEY_H[_KEYS[0]]
    if t >= _KEYS[-1]:
        return KEY_H[_KEYS[-1]]
    i = int(np.searchsorted(_KEYS, t, side="right") - 1)
    a, b = _KEYS[i], _KEYS[i + 1]
    u = (t - a) / float(b - a)
    Ha, Hb = KEY_H[a], KEY_H[b]
    # blend where the transforms send a fixed set of screen-wide points, then refit: stays a proper pin
    g = h_apply(Ha, _GRID4) * (1 - u) + h_apply(Hb, _GRID4) * u
    return pin4(_GRID4, g)


_GRID4 = np.array([(200.0, 100.0), (1720.0, 100.0), (1720.0, 980.0), (200.0, 980.0)])


def pin4(src, dst):
    """The projective transform carrying four points onto four points."""
    A, b = [], []
    for (x, y), (u, v) in zip(src, dst):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y])
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y])
        b.extend([u, v])
    h = np.linalg.solve(np.array(A, float), np.array(b, float))
    return np.append(h, 1.0).reshape(3, 3)


def city_matrix(t):
    H = city_h(t)
    return skia.Matrix.MakeAll(*[float(v) for v in H.ravel()])


def city_point(t, p):
    return tuple(h_apply(city_h(t), [p])[0])


if __name__ == "__main__":
    solve(report=True)
