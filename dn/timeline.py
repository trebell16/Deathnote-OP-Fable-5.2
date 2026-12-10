"""The cut list: which shot module draws which frame ranges (60 fps, frames 0..4808).

SHOTS: (module name in shots/, first frame, last frame + 1). Ranges never overlap unless a
DISSOLVE names the overlap: (first frame, last frame + 1, from shot, to shot). Inside a dissolve
both shots are drawn for the same frame and cross-faded; a shot must therefore be able to draw
every frame of its range including the dissolve part.
"""
NFRAMES = 4809
FPS = 60

SHOTS = [
    # name, start, end (exclusive)
    ("s01_eye", 0, 114), ("s02_glass", 114, 127), ("s03_redeye", 127, 142), ("s04_reach", 142, 167),
    ("s05_ryuk", 167, 232), ("s06_look", 232, 255), ("s07_wings", 255, 327), ("s08_adam", 327, 455),
    ("s09_rooftop", 455, 698), ("s10_roses", 698, 768), ("s11_title", 768, 1546),
    ("s12_overlook", 1546, 1716), ("s13_apple", 1680, 1962), ("s14_crows", 1941, 2076),
    ("s15_misa", 2076, 2116), ("s16_misaeye", 2116, 2152), ("s17_city", 2152, 2397),
    ("s19_ryukapple", 2397, 2462), ("s20_taskforce", 2462, 2607), ("s21_watari", 2607, 2710),
    ("s22_armchair", 2710, 2842), ("s23_shinigami", 2842, 2957), ("s24_eyes", 2957, 2985),
    ("s25_pen", 2985, 3017), ("s26_handwall", 3017, 3037), ("s27_handfence", 3037, 3057),
    ("s28_checker", 3057, 3090), ("s29_shatter", 3090, 3154), ("s30_ryukflight", 3154, 3270),
    ("s31_evil", 3270, 3328), ("s32_legs", 3328, 3385), ("s33_corridor", 3385, 3692),
    ("s34_misastreet", 3692, 3798), ("s35_misaclose", 3798, 3893), ("s36_railing", 3893, 4031),
    ("s37_hand", 4031, 4121), ("s38_bowed", 4121, 4241), ("s39_god", 4241, 4576), ("s40_desk", 4576, 4809),
]

DISSOLVES = [
    # f0, f1 (exclusive), from, to
    (1680, 1716, "s12_overlook", "s13_apple"),
    (1941, 1962, "s13_apple", "s14_crows"),
    # s29 -> s30 dissolve
    (3149, 3155, "s29_shatter", "s30_ryukflight"),
]


# Non-linear dissolve weights (incoming shot share per frame; unlisted dissolves are linear).
DISSOLVE_W = {
    (1941, 1962): {1941: 0.008, 1942: 0.014, 1943: 0.063, 1944: 0.127, 1945: 0.162, 1946: 0.245, 1947: 0.294,
                   1948: 0.349, 1949: 0.401, 1950: 0.424, 1951: 0.476, 1952: 0.512, 1953: 0.547, 1954: 0.613,
                   1955: 0.624, 1956: 0.653, 1957: 0.663, 1958: 0.766, 1959: 0.871, 1960: 0.900, 1961: 0.961},
    # s29 -> s30 dissolve weights
    (3149, 3155): {3149: 0.15, 3150: 0.25, 3151: 0.35, 3152: 0.42, 3153: 0.75, 3154: 0.95},
}


def active(F):
    """Shots to draw at frame F: [(name, weight)], weights sum to 1."""
    for f0, f1, a, b in DISSOLVES:
        if f0 <= F < f1:
            tab = DISSOLVE_W.get((f0, f1))
            t = tab[F] if tab is not None and F in tab else (F - f0 + 1) / float(f1 - f0 + 1)
            return [(a, 1.0 - t), (b, t)]
    for name, s, e in SHOTS:
        if s <= F < e:
            return [(name, 1.0)]
    return []


def shot_range(name):
    for n, s, e in SHOTS:
        if n == name:
            return s, e
    raise KeyError(name)
