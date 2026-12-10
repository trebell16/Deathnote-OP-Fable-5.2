"""Shot 8, part: the two fans of golden planks (rays) that burst out from behind Ryuk, and the dark thorny vines that hang over the upper fan. How a fan is built * its outline with the ragged plank ends is typed (the long single planks that stand free are separate shapes); * boards = strips between neighbouring streamlines, each with its own tone on top of the fan's colour field; mottled patches, dark grain strokes, pale lights and splits at the ends are ribbons along the same flow."""
import math

from dn import *
import numpy as np
import skia

from .s08_adam_base import *

F4 = 454
PLANK_INK = "#4a3632"

# ----------------------------------------------------------------------------- upper fan (frame 454)
UF = P("880,-60! 878,30 850,48 820,62 790,72 760,84 720,94 680,98 640,104 600,108 560,110 520,112 492,114! 490,124! "
       "475,128 470,136! 500,140 520,143! 380,148! 378,152! 520,150 560,152! 562,158! 600,160 640,160 700,165 760,168 "
       "780,170! 786,176! 840,180 900,186 940,190! 950,198! 900,204 860,208 820,212! 818,216! 800,222 792,228! "
       "795,236! 810,240 800,246! 770,250 762,254! 750,246 700,255 640,262 600,270 540,282 480,290 430,296 385,300! "
       "383,306! 395,310 440,307 500,302 560,297 640,290 690,286! 700,290 712,300 700,306! 720,304 745,300! 742,310! "
       "690,322 665,332 652,345! 650,356! 662,358 690,345 712,340! 716,352! 700,362 692,372! 720,372 742,372! "
       "748,382 782,388 834,388! 838,406! 823,407! 828,412! 860,400 893,388 934,379 953,388! 960,394 1000,392 1050,396! 1040,402 967,421 930,432 901,439! 893,428! 849,454 797,469 738,487 682,502 648,530! 636,547! 642,552! 682,536 745,517 797,502 834,495! 838,503! 800,516 775,528! 782,536! 827,521 867,506 900,494 930,480 960,468 979,454! 1004,456! 1024,470 1050,466! 1058,478 1085,482 1110,494 1160,500 1250,495 1350,480 1450,470! 1700,470! "
       "1700,-60!", F4)
UF_EDGE = "878,30 850,48 820,62 790,72 760,84 720,94 680,98 640,104 600,108 560,110 520,112 492,114! 490,124! " \
          "475,128 470,136! 500,140 520,143! 380,148! 378,152! 520,150 560,152! 562,158! 600,160 640,160 700,165 760,168 " \
          "780,170! 786,176! 840,180 900,186 940,190! 950,198! 900,204 860,208 820,212! 818,216! 800,222 792,228! " \
          "795,236! 810,240 800,246! 770,250 762,254! 750,246 700,255 640,262 600,270 540,282 480,290 430,296 385,300! " \
          "383,306! 395,310 440,307 500,302 560,297 640,290 690,286! 700,290 712,300 700,306! 720,304 745,300! 742,310! " \
          "690,322 665,332 652,345! 650,356! 662,358 690,345 712,340! 716,352! 700,362 692,372! 720,372 742,372! " \
          "748,382 782,388 834,388! 838,406! 823,407! 828,412! 860,400 893,388 934,379 953,388! 960,394 1000,392 1050,396! 1040,402 967,421 930,432 901,439! 893,428! 849,454 797,469 738,487 682,502 648,530! 636,547! 642,552! 682,536 745,517 797,502 834,495! 838,503! 800,516 775,528! 782,536! 827,521 867,506 900,494 930,480 960,468 979,454! 1004,456! 1024,470 1050,466! 1058,478 1085,482 1110,494"
UF6 = "505,578 560,560 620,542 700,516 780,492 860,468 920,452! 1010,452! 930,464 860,481 780,505 700,529 620,555 560,573 503,589!"
UF = union(UF, P(UF6, F4))
FLOW_UF = Flow(["503,584 620,548 780,500 920,462",
                "380,150 520,146 700,142 900,134 1100,126 1300,116 1500,104", "500,128 700,118 900,106 1100,92 1300,76 1500,58",
                "790,230 900,220 1050,206 1200,192 1340,176 1500,156",
                "385,304 520,292 640,278 760,262 900,244 1050,224 1200,204 1340,184 1500,160",
                "655,350 760,330 900,306 1050,284 1200,262 1340,240 1500,214", "700,366 800,348 950,324 1100,300 1250,276 1400,250",
                "760,402 860,382 1000,354 1150,324 1300,292 1500,246",
                "645,526 760,490 900,450 1000,424 1100,398 1200,372 1300,344 1500,284",
                "800,500 900,470 1000,442 1100,414 1200,386 1300,356 1400,326", "1010,450 1100,426 1200,398 1300,368 1400,336",
                "1100,480 1200,456 1300,430 1400,402 1500,372"])

LF_CLIP = P("760,560! 1040,560! 1062,556 1101,548 1150,540 1300,528 1500,528! 1700,528! 1700,1130! 760,1130!", F4)
LF_CROSS = (990, 560, 1560, 1130)
LF_BACK = [(0.0, 30), (0.06, 45), (0.1, 60), (0.2, 70), (0.3, 95), (0.36, 150), (0.42, 230), (0.5, 300), (0.56, 340),
           (0.62, 380), (0.7, 420), (1.0, 440)]
LF_LONG = [(0.085, 205), (0.21, 178), (0.27, 195), (0.42, 300), (0.49, 330), (0.33, 110), (0.455, 170), (0.36, 120),
           (0.53, 240), (0.6, 300), (0.39, 330), (0.445, 400), (0.515, 420), (0.56, 470), (0.63, 500), (0.47, 210),
           (0.15, 120), (0.24, 100), (0.585, 150), (0.66, 170), (0.74, 210), (0.5, 180)]
# plank D: the long golden plank that lies across the others down to the lower left
LF_D = ("828,1040 850,1024 880,1004 910,982 940,960 970,937 1000,914 1030,892 1060,868 1090,845 1120,820 1150,795 1180,770 "
        "1210,745! 1228,762! 1196,790 1166,814 1136,838 1106,861 1076,884 1046,906 1016,928 986,950 956,972 926,993 897,1013 "
        "868,1032 843,1049!")
FLOW_LF = Flow(["866,718 940,676 1025,632 1100,594", "950,754 1030,712 1106,662 1190,612", "986,824 1050,778 1116,736 1200,680",
                "1065,945 1125,880 1190,800 1250,720 1310,650", "1114,1024 1170,945 1235,850 1300,750 1360,670",
                "1150,1100 1200,1020 1260,930 1330,830 1400,740 1470,660",
                "1250,1110 1310,1000 1370,900 1440,790 1500,690", "1400,1110 1450,1000 1500,900 1560,780 1620,680",
                "1100,690 1180,642 1260,596 1340,550", "1150,760 1240,700 1330,640 1420,590 1520,540",
                "1550,1110 1590,1000 1640,880 1700,760"])


# ----------------------------------------------------------------------------- generator
def boards(c, region, flow, cross, seed, spacing, back, fwd, field, gx, tones, step=9.0, fpos=None):
    """Boards = strips between streamlines seeded every `spacing` px along the line `cross` (frame-454 points).
    Colour: the fan's field (colours at equal steps along art x from gx[0] to gx[1]) pulled towards one of `tones`.
    Returns the streamlines (art coordinates) for the board-edge lines."""
    rg = rng_for("s08boards", seed)
    (x0, y0), (x1, y1) = A(cross[0], cross[1], F4), A(cross[2], cross[3], F4)
    n = math.hypot(x1 - x0, y1 - y0)
    ts, t = [], 0.0
    while t < n:
        ts.append(t / n)
        t += rg.uniform(*spacing)
    ts = np.array(ts)
    lines_ = flow.lines(x0 + (x1 - x0) * ts, y0 + (y1 - y0) * ts, int(back / step), int(fwd / step), step)
    with clip(c, region):
        for i in range(len(lines_) - 1):
            tone_, amt = tones[rg.randint(len(tones))], rg.uniform(0.1, 0.55)
            lum = rg.uniform(0.9, 1.07)
            cols = []
            for fc in field:
                m = mix(fc, tone_, amt)
                cols.append(tuple(min(255.0, v * lum) for v in m[:3]))
            strip = np.concatenate([lines_[i], lines_[i + 1][::-1]])
            c.drawPath(poly(strip), paint(shader=lin((gx[0], 0), (gx[1], 0), cols, fpos)))
    return lines_


def board_lines(c, region, lines_, seed, w=(0.8, 2.2), a=(0.4, 0.9), ink=PLANK_INK):
    """Dark lines between the boards: each streamline is inked in a few pieces of different weight."""
    rg = rng_for("s08blines", seed)
    with clip(c, region):
        for ln_ in lines_:
            k = len(ln_)
            i = 0
            while i < k - 4:
                j = min(k, i + rg.randint(8, 40))
                if rg.rand() < 0.82:
                    seg = ln_[i:j]
                    p = skia.Path()
                    ribbon(p, seg, wprofile(seg, rg.uniform(*w), rg.uniform(0.2, 0.9), rg.uniform(0.2, 0.9), rg.uniform(0.2, 0.8)))
                    c.drawPath(p, paint(ink, rg.uniform(*a), None, None, 0.3))
                i = j + rg.randint(0, 4)


def edge_seeds(spec, n, seed, inset=3.0):
    """n seeded points along a typed edge (frame-454 point string), for splits that start at the plank ends."""
    xy, _ = spline_xy(K(spec, F4), step=2.0)
    rg = rng_for("s08edge", seed)
    i = rg.randint(0, len(xy), n)
    return xy[i, 0] + inset, xy[i, 1]


# ----------------------------------------------------------------------------- upper fan
GHOST = P("596,412! 640,396 700,372 800,350 900,330 1000,330 1060,360! 1050,410 960,440 860,462 760,486 680,505! 668,492! "
          "640,500! 646,470! 612,474! 620,440! 590,444!", F4)


def ghost_planks(c):
    fill(c, GHOST, shader=lin(A(600, 450, F4), A(1050, 370, F4), ["#e8e0e2", "#e2d4d0", "#dcc6b8"]), a=0.6, blur=0.8)
    tongues(c, GHOST, FLOW_UF, 60, "gh1", ["#8a7a80", "#9a8a8c", "#7a6a70"], length=(60, 260), width=(0.7, 1.6),
            edge_w=(0, 0), a=(0.2, 0.45), blur=0.3, w0=0.1, w1=0.1, wob=0.0, clip_to=GHOST)
    tongues(c, GHOST, FLOW_UF, 26, "gh2", ["#cdb8b0", "#f0e8ea", "#d8c0b0"], length=(60, 200), width=(4, 10),
            edge_w=(0, 0), a=(0.25, 0.5), blur=1.2, w0=0.7, w1=0.7, wob=0.0, clip_to=GHOST)
    ln(c, K("596,412! 640,396 700,372 800,350 900,330", F4), 1.3, "#6a5a60", a=0.7)
    ln(c, K("680,505! 668,492! 640,500! 646,470! 612,474! 620,440! 590,444! 596,412!", F4), 1.2, "#6a5a60", a=0.75)
    ln(c, K("680,505 760,486 860,462 960,440 1050,410", F4), 1.3, "#6a5a60", a=0.6)


def upper_fan(c):
    W4 = dict(F=F4)
    ghost_planks(c)
    field = ["#d8cdd0", "#c9a47c", "#a87c6a", "#6e4640", "#34262a"]
    fpos = [0, 0.3, 0.52, 0.78, 1]
    gx = (380.0, 1500.0)
    tones = ["#e0cab0", "#d2b494", "#c8a078", "#b88c68", "#a87c60", "#986c56", "#e0ccc0", "#e4d2bc", "#b08874"]
    fill(c, UF, "#d0ac88", blur=0.6)
    lines_ = boards(c, UF, FLOW_UF, (1000, -60, 1000, 500), "uf", (6, 13), 660, 760, field, gx, tones, fpos=fpos)
    with clip(c, UF):
        # colour drift: grey-pink top group, dusty far-left ends, the golden heart, red-brown towards Ryuk
        wash(c, "470,100 620,96 800,60 900,30 960,190 780,172 600,162 480,150", "#c2a29c", a=0.5, blur=10, **W4)
        wash(c, "380,296 520,284 660,262 760,250 760,300 640,296 500,306 390,312", "#cdb6b0", a=0.45, blur=8, **W4)
        wash(c, "840,250 980,220 1120,230 1180,300 1120,400 980,430 860,400 800,320", "#d8a060", a=0.38, blur=40, **W4)
        wash(c, "640,500 760,460 900,420 1000,400 1010,450 900,480 780,510 660,535", "#d9b8a8", a=0.4, blur=10, **W4)
        wash(c, "1080,-60 1700,-60 1700,260 1500,230 1380,190 1260,150 1150,100", "#4a302e", a=0.85, blur=40, **W4)
        wash(c, "900,-60 1200,-60 1260,110 1160,150 1040,120 940,60", "#7c4a40", a=0.7, blur=35, **W4)
        wash(c, "880,60 1000,90 1100,160 1060,200 960,170 890,120", "#9a6a58", a=0.45, blur=25, **W4)
        wash(c, "1150,300 1300,260 1420,280 1440,470 1150,490", "#c89a8c", a=0.4, blur=35, **W4)
        wash(c, "1000,380 1120,340 1240,360 1260,440 1160,480 1040,470", "#e2cbbf", a=0.4, blur=35, **W4)
    # mottled patches along the boards, then the grain
    tongues(c, UF, FLOW_UF, 260, "ufm", tones + ["#9a6a5a", "#c9b0a8", "#b07a66", "#c88a80", "#d8a69a"], length=(40, 220), width=(5, 13),
            edge_w=(0, 0), a=(0.25, 0.6), blur=1.2, w0=0.7, w1=0.7, wob=0.0, clip_to=UF)
    board_lines(c, UF, lines_, "uf", w=(0.9, 2.2), a=(0.4, 0.85))
    tongues(c, UF, FLOW_UF, 380, "ufg", ["#5a4038", "#6e4c40", "#7c5848", "#4a3430"], length=(30, 260), width=(0.7, 2.0),
            edge_w=(0, 0), a=(0.2, 0.55), blur=0.3, w0=0.1, w1=0.1, wob=0.0, clip_to=UF)
    tongues(c, UF, FLOW_UF, 150, "ufl", ["#f2e0b8", "#eed4a0", "#f6e8cc"], length=(40, 200), width=(1.5, 4.5),
            edge_w=(0, 0), a=(0.12, 0.34), blur=0.9, w0=0.1, w1=0.1, wob=0.0, clip_to=UF)
    with clip(c, UF):
        # the plank ends are nearly paper white; the fan sinks into red-brown darkness towards Ryuk
        wash(c, "360,270 700,236 800,232 880,300 940,400 990,470 900,530 640,570 360,330", "#ece2e4", a=0.2, blur=38, **W4)
        wash(c, "600,330 760,300 860,330 900,420 880,500 760,530 640,560", "#ece2e4", a=0.12, blur=30, **W4)
        wash(c, "360,96 600,88 700,100 770,180 560,172 360,160", "#e6dadb", a=0.15, blur=22, **W4)
        board_lines(c, inter(UF, P("340,90 800,60 900,190 800,236 900,300 960,400 1010,470 900,540 620,580 340,340", F4)), lines_,
                    "ufpale", w=(0.8, 1.9), a=(0.3, 0.75), ink="#7a6a72")
        with layer(c, blend="mul"):
            c.drawPaint(paint("#ffffff"))
            wash(c, "1060,-60 1700,-60 1700,300 1520,270 1380,220 1260,170 1150,110", "#6a4640", a=0.9, blur=45, **W4)
            wash(c, "1250,-60 1700,-60 1700,220 1480,200 1360,140 1290,60", "#4a3038", a=0.85, blur=35, **W4)
            wash(c, "880,-60 1150,-60 1200,90 1120,150 1010,130 930,70", "#b88a78", a=0.7, blur=35, **W4)
            wash(c, "1200,250 1420,230 1500,330 1480,480 1250,490", "#c9a0a0", a=0.6, blur=40, **W4)
    # splits that open the plank ends, the inked outline of the ragged ends
    tongues(c, None, FLOW_UF, 0, "ufs", [PAPER, "#e6dde2", "#ece4ea"], length=(50, 240), width=(2.0, 7.0), edge="#6a5a60",
            edge_w=(0.6, 1.2), edge_a=(0.4, 0.8), a=(0.9, 1.0), back=(0.0, 0.02), w0=1.0, w1=0.0, peak=(0.02, 0.1),
            wob=0.0, seeds=edge_seeds(UF_EDGE, 48, "ufs"), clip_to=UF)
    for s_ in ("649,372! 700,362 745,350 800,338 856,322 900,312! 904,318! 860,331 800,349 760,363 743,373! 700,373",
               "786,178! 840,183 900,190 940,193! 948,200! 900,200 850,204 800,210!"):
        fill(c, P(s_, F4), PAPER, blur=0.6)
        stroke(c, P(s_, F4), "#6a5a60", 1.1, a=0.7, closed=True, blur=0.4)
    LV(c, " ".join(t + ",%.1f" % (0.8 + 0.9 * rnd("ufe", i)) if not t.endswith("!") else t[:-1] + ",%.1f!" % (0.8 + 0.9 * rnd("ufe", i))
                   for i, t in enumerate(UF_EDGE.split())), "#5e4e54", a=0.85, F=F4)
    for s_, w_ in (("520,150 600,152 700,158 780,166", 1.6), ("640,262 700,255 750,246 800,240", 1.6),
                   ("649,369 700,358 745,347 800,334 856,321", 1.6), ("745,380 782,387 834,388", 1.5),
                   ("860,400 893,388 934,379 953,388 1000,392", 1.5), ("642,552 682,536 745,517 797,502 834,495", 1.7),
                   ("782,536 827,521 867,506 900,494", 1.5), ("492,114 560,112 640,106 720,96 800,72", 1.3)):
        L(c, s_, w_, PLANK_INK, a=0.75, F=F4, w0=0.5, w1=0.2, peak=0.3)
    P6, C6, _ = K(UF6, F4)
    ln(c, (P6[:7], C6[:7], None), 1.5, "#6a5a5c", a=0.8, w0=0.6, w1=0.3)
    ln(c, (np.concatenate([P6[8:], P6[:1]]), np.concatenate([C6[8:], C6[:1]]), None), 1.7, "#5a4a4c", a=0.85, w0=0.3, w1=0.6)


# ----------------------------------------------------------------------------- lower fan
def ragged_boards(c, flow, cross, seed, spacing, back_keys, longs, fwd, field, gx, tones, clip_region, ink, step=9.0,
                  jit=60.0, ink_w=(0.6, 1.5), fpos=None):
    """Boards along streamlines seeded on `cross`; board i reaches back (to the lower left) for its own length and
    ends in a slanted cut.  Returns (union path of all boards, streamlines, start index of every board)."""
    rg = rng_for("s08ragged", seed)
    (x0, y0), (x1, y1) = A(cross[0], cross[1], F4), A(cross[2], cross[3], F4)
    n = math.hypot(x1 - x0, y1 - y0)
    ts, t = [], 0.0
    while t < n:
        ts.append(t / n)
        t += rg.uniform(*spacing)
    ts = np.array(ts)
    base = np.interp(ts, [k[0] for k in back_keys], [k[1] for k in back_keys])
    bk = base + rg.uniform(-1.0, 1.0, len(ts)) * np.minimum(jit, 0.45 * base)
    for tl, bl in longs:                                   # the long single planks (two boards wide)
        j_ = int(np.argmin(np.abs(ts - tl)))
        bk[j_] = bl
        if j_ + 1 < len(bk):
            bk[j_ + 1] = bl - rg.uniform(6, 26)
    nb = int((max(float(bk.max()), 1.0) + 2 * step) / step) + 1
    lines_ = flow.lines(x0 + (x1 - x0) * ts, y0 + (y1 - y0) * ts, nb, int(fwd / step), step)
    start = np.clip(nb - (bk / step).astype(int), 0, nb - 1)
    allp = skia.Path()
    edges = skia.Path()
    with clip(c, clip_region):
        for i in range(len(lines_) - 1):
            s0 = int(start[i])
            s1 = max(0, min(nb - 1, s0 + rg.randint(-1, 2)))             # slanted end
            a_, b_ = lines_[i][s0:], lines_[i + 1][s1:]
            tone_, amt = tones[rg.randint(len(tones))], rg.uniform(0.3, 0.8)
            lum = rg.uniform(0.88, 1.08)
            cols = []
            for fc in field:
                m = mix(fc, tone_, amt)
                cols.append(tuple(min(255.0, v * lum) for v in m[:3]))
            # the broken end: one or two splinter points between the two sides, pushed along the board
            ax_ = a_[0] - a_[min(2, len(a_) - 1)]
            ax_ = ax_ / (np.hypot(*ax_) + 1e-9)
            k_ = rg.randint(1, 3)
            notch = [b_[0] + (a_[0] - b_[0]) * ((j + 1.0) / (k_ + 1)) + ax_ * rg.uniform(-11, 9) for j in range(k_)]
            poly_ = poly(np.concatenate([a_, b_[::-1], np.array(notch)]))
            c.drawPath(poly_, paint(shader=lin((gx[0], 0), (gx[1], 0), cols, fpos)))
            allp.addPath(poly_)
            # ink: the two long sides and the broken end, as one stroke that swells and thins
            u = np.concatenate([b_[::-1], np.array(notch), a_])
            ribbon(edges, u, wprofile(u, rg.uniform(*ink_w), rg.uniform(0.3, 0.8), rg.uniform(0.3, 0.8), rg.uniform(0.35, 0.65)))
    return allp, edges, lines_


def lower_fan(c):
    W4 = dict(F=F4)
    field = ["#e6d2c0", "#b88e6c", "#8a5e50", "#74483c", "#3a2c2c"]
    fpos = [0, 0.2, 0.36, 0.62, 1]
    gx = (830.0, 1620.0)
    tones = ["#e2b874", "#d8a85c", "#c8965a", "#b07c50", "#5a3028", "#6a3a2e", "#4a2a24", "#d4b4a0", "#8a4a3c"]
    ink = "#3a2824"
    allp, edges, lines_ = ragged_boards(c, FLOW_LF, LF_CROSS, "lf", (6, 13), LF_BACK, LF_LONG, 560, field, gx, tones,
                                        LF_CLIP, ink, fpos=fpos)
    region = inter(allp, LF_CLIP) if False else allp
    c.save()
    c.clipPath(LF_CLIP, skia.ClipOp.kIntersect, True)
    with clip(c, region):
        wash(c, "1040,660 1110,620 1200,600 1260,640 1180,700 1100,730 1050,720", "#a48a98", a=0.45, blur=14, **W4)
        wash(c, "1230,600 1330,570 1440,620 1420,780 1300,820 1230,740", "#a04a44", a=0.45, blur=30, **W4)
        wash(c, "1200,560 1500,540 1500,760 1340,800 1240,720", "#b0625a", a=0.42, blur=36, **W4)
        wash(c, "1060,800 1150,760 1230,790 1200,880 1110,900", "#e6b060", a=0.3, blur=24, **W4)
        wash(c, "1300,540 1700,540 1700,1130 1500,1130 1440,900 1380,700", "#3e302c", a=0.5, blur=50, **W4)
    tongues(c, region, FLOW_LF, 280, "lfm", tones + ["#8a4a3c", "#c9a090", "#a85a44", "#b8706a", "#d09a8e"], length=(40, 220), width=(5, 13),
            edge_w=(0, 0), a=(0.25, 0.6), blur=1.2, w0=0.7, w1=0.7, wob=0.0, clip_to=region)
    tongues(c, region, FLOW_LF, 380, "lfg", ["#4a3028", "#5e3c30", "#3a2622", "#70483a"], length=(30, 260), width=(0.7, 2.4),
            edge_w=(0, 0), a=(0.25, 0.7), blur=0.3, w0=0.1, w1=0.1, wob=0.0, clip_to=region)
    tongues(c, region, FLOW_LF, 200, "lfl", ["#f0d8b0", "#e8c08a", "#e0b078"], length=(40, 220), width=(1.5, 5.0),
            edge_w=(0, 0), a=(0.12, 0.36), blur=0.9, w0=0.1, w1=0.1, wob=0.0, clip_to=region)
    with clip(c, region):
        # the free ends are pale, like the ends of the upper fan
        wash(c, "760,600 1040,600 1110,690 1130,800 1090,900 1000,1000 800,1130 760,1130", "#efe4e2", a=0.22, blur=45, **W4)
        wash(c, "1010,590 1100,560 1200,572 1250,640 1190,730 1100,770 1040,750 1010,680", "#dcc6c8", a=0.32, blur=35, **W4)
        wash(c, "1190,600 1260,585 1340,570 1360,650 1300,700 1220,710 1176,670", "#5e3e39", a=0.42, blur=28, **W4)
        wash(c, "1120,720 1200,710 1270,740 1310,810 1250,860 1170,850 1110,790", "#996d60", a=0.25, blur=30, **W4)
    left_ = inter(region, P("760,560 1260,560 1260,760 1150,900 1000,1010 800,1130 760,1130", F4))
    tongues(c, left_, FLOW_LF, 130, "lfg2", ["#6e4c40", "#84604e", "#5a3c34", "#a0705a"], length=(24, 150), width=(0.6, 1.8),
            edge_w=(0, 0), a=(0.25, 0.6), blur=0.3, w0=0.1, w1=0.1, wob=0.0, clip_to=left_)
    tongues(c, left_, FLOW_LF, 70, "lfm2", ["#e2b888", "#d8a070", "#e8c8a8", "#c88a6a"], length=(30, 130), width=(4, 10),
            edge_w=(0, 0), a=(0.2, 0.45), blur=1.2, w0=0.7, w1=0.7, wob=0.0, clip_to=left_)
    ink_path(c, edges, "#46302a", 0.9)
    # a few detached chips on the paper
    for sp in ("1014,1046! 1030,1030 1050,1012 1068,998! 1074,1006! 1056,1022 1038,1040 1022,1052!",):
        fill(c, P(sp, F4), "#d2b08a", blur=0.5)
        stroke(c, P(sp, F4), ink, 1.2, a=0.8, closed=True, blur=0.3)
    c.restore()
    # plank D on top: golden, its own straight grain, heavy outline
    pd = P(LF_D, F4)
    fill(c, pd, shader=lin(A(830, 1045, F4), A(1220, 760, F4), ["#ead8c4", "#e2c9a0", "#d8b480", "#c89e68", "#b08458"]), blur=0.4)
    flow_d = Flow(["836,1046 960,967 1090,857 1220,752"])
    tongues(c, pd, flow_d, 60, "lfd", ["#6a4430", "#8a5a3a", "#fbe6b0", "#b87840"], length=(40, 200), width=(0.8, 2.6),
            edge_w=(0, 0), a=(0.3, 0.75), blur=0.3, w0=0.1, w1=0.1, wob=0.0, clip_to=pd)
    P_, C, _ = K(LF_D, F4)
    ln(c, (P_[:14], C[:14], None), 2.0, ink, a=0.9, w0=0.7, w1=0.3, peak=0.3)
    ln(c, (np.concatenate([P_[15:], P_[:1]]), np.concatenate([C[15:], C[:1]]), None), 2.3, ink, a=0.92, w0=0.3, w1=0.7, peak=0.7)


# ----------------------------------------------------------------------------- thorny vines over the upper fan
VINES = (("1343,108 1285,125 1227,133 1160,125 1110,125 1052,100 1010,88 952,104 910,117", 9.0),
         ("1102,133 1052,183 1002,225 968,250 972,279", 6.0), ("1160,150 1127,192 1093,233 1068,283 1052,333 1043,408", 6.0),
         ("1227,150 1193,208 1160,267 1118,325 1093,358", 5.5), ("1293,150 1268,217 1252,275 1260,325", 5.0),
         ("927,133 910,183 905,235", 4.0), ("1093,233 1035,250 1002,275", 3.5), ("1052,183 1020,190 990,180", 3.0),
         ("1127,192 1150,220 1160,250", 3.0), ("1068,283 1090,310 1100,340", 3.0), ("1193,208 1220,240 1230,280", 3.0),
         ("1010,88 1000,60 1010,30", 4.0), ("1160,125 1170,90 1190,60", 4.0), ("1268,217 1300,250 1310,290", 3.0),
         ("1343,108 1400,96 1450,100", 8.0), ("1300,120 1320,170 1340,220 1350,270", 4.5), ("1118,325 1140,350 1146,380", 2.6),
         ("1052,333 1024,350 1010,372", 2.6), ("968,250 940,262 926,284", 2.6))


def _twig(c, rg, x, y, ang, ll, w, depth, col="#44363a"):
    """A crooked tapering twig from (x, y) (art coordinates) that may fork into smaller ones."""
    n = 5
    pts_ = [(x, y)]
    a = ang
    for _ in range(n):
        a += rg.uniform(-30, 30)
        x += math.cos(math.radians(a)) * ll / n
        y += math.sin(math.radians(a)) * ll / n
        pts_.append((x, y))
    ln(c, np.array(pts_), w, col, a=0.85, w0=1.0, w1=0.0, peak=0.05)
    if depth > 0:
        for _ in range(rg.randint(1, 3)):
            bx, by = pts_[rg.randint(1, n)]
            sg = 1.0 if rg.rand() < 0.5 else -1.0
            _twig(c, rg, bx, by, a + sg * rg.uniform(25, 65), ll * rg.uniform(0.4, 0.7), max(0.8, w * 0.6), depth - 1, col)


def vines(c):
    """Dead-wood tangle over the upper fan: typed branches (olive-brown with a dark edge), seeded crooked twigs."""
    rg = rng_for("s08vines")
    for s_, w_ in VINES:
        tip = 0.3 if w_ >= 8.0 else 0.05
        L(c, s_, w_ * 1.7 + 3.0, "#2e2428", a=0.3, F=F4, w0=0.9, w1=tip, peak=0.15, blur=2.2)
        L(c, s_, w_ * 1.7, "#30262a", a=0.92, F=F4, w0=1.0, w1=tip, peak=0.15)
        L(c, s_, w_ * 0.9, "#6a5a50", a=0.7, F=F4, w0=1.0, w1=tip, peak=0.15, blur=0.9)
    for s_, w_ in VINES[:14]:
        xy, _ = spline_xy(K(s_, F4), step=6.0)
        j = rg.randint(3, 7)
        while j < len(xy) - 2:
            d = xy[j + 1] - xy[j - 1]
            base = math.degrees(math.atan2(d[1], d[0]))
            sg = 1.0 if rg.rand() < 0.5 else -1.0
            _twig(c, rg, xy[j, 0], xy[j, 1], base + sg * rg.uniform(30, 75), rg.uniform(30, 86), max(1.5, w_ * 0.55),
                  2 if w_ >= 5.0 else 1, "#3a2e30")
            j += rg.randint(3, 8)
