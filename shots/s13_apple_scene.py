"""Shot 13 background (phase 1): concrete buildings seen from below against a glaring sky. Every face is a 2D-perspective generated between them."""
from dn import *
import skia


def _ln(p0, p1):
    """straight line through two points -> function x -> y"""
    (x0, y0), (x1, y1) = p0, p1
    k = (y1 - y0) / float(x1 - x0)
    return lambda x: y0 + k * (x - x0)


def _quad(top, bot, x0, x1):
    """band between two lines (functions x -> y) from x0 to x1"""
    return path("%g,%g! %g,%g! %g,%g! %g,%g!" % (x0, top(x0), x1, top(x1), x1, bot(x1), x0, bot(x0)))


def _shift(f, d):
    return lambda x: f(x) + d


# ---------------------------------------------------------------------------------------- sky
def sky(c):
    c.drawPaint(paint("#fefaee"))
    # warm yellow-green glare between the centre block's shadow side and the tower
    c.drawPaint(paint(shader=rad((1660, 300), 420, ["#f8fcc8", "#fbfcd8aa", "#fefaee00"], [0, 0.5, 1])))
    c.drawPaint(paint(shader=rad((850, 240), 420, ["#fdfde0", "#fefaee00"])))


LB = path("-400,-400! 714,-400! 712,0 708,83 693,150 693,250 676,333 671,417 667,500 651,600 646,708 636,790! -400,800!")
LB_Z = _ln((420, 32), (540, 82))           # the dark line under the dark top storey
LB_M = _ln((340, 76), (660, 265))          # where the grey-olive strip under it ends and the pale band starts
LB_A0 = _ln((280, 211), (630, 395))        # brown band A
LB_A1 = _ln((280, 311), (640, 477))
LB_B0 = _ln((40, 398), (620, 627))         # dark olive band B
LB_B1 = _ln((40, 493), (620, 704))
LB_C0 = _ln((40, 619), (610, 788))         # the pink band ends on the deck's top edge
LB_PAL = dict(top="#7a6d65", strip="#847b63", pale="#a29e78", a="#80644d", beige="#a79a7b", b_rust="#69401e",
              b_olive="#5b5028", pink_l="#86704f", pink_r="#a28d6d")
_TOP = lambda x: -400.0
# vertical joints / stains on the light bands: (x, band top fn, band bottom fn, lean)
LB_JOINTS = [(478, LB_A1, LB_B0, -14), (88, LB_B1, LB_C0, -26), (300, LB_B1, LB_C0, -10)]


def left_block(c):
    X0, X1 = -400, 760
    with clip(c, LB):
        # light concrete bands
        c.drawPaint(paint(LB_PAL["beige"]))
        fill(c, _quad(LB_M, LB_A0, X0, X1), LB_PAL["pale"])
        fill(c, _quad(LB_B1, LB_C0, X0, X1), shader=lin((450, 0), (560, 0), [LB_PAL["pink_l"], LB_PAL["pink_r"]]))
        # they brighten towards the right edge (sky side)
        c.drawPaint(paint(shader=lin((560, 0), (712, 0), ["#fff4d000", "#fff4d066"]), blend="screen"))
        # dark storeys
        fill(c, _quad(_TOP, LB_Z, X0, X1), LB_PAL["top"], blur=2.5)
        fill(c, _quad(LB_Z, LB_M, X0, X1), LB_PAL["strip"], blur=2.5)
        fill(c, _quad(LB_A0, LB_A1, X0, X1), LB_PAL["a"], blur=2.2)
        fill(c, _quad(LB_B0, LB_B1, X0, X1), shader=lin((150, 0), (450, 0), [LB_PAL["b_rust"], LB_PAL["b_olive"]]), blur=2.2)
        fill(c, _quad(_shift(LB_B0, 30), LB_B1, X0, X1), "#2c2610", a=0.34, blur=10)
        # under-edge shadow lines of the slabs and thin ledge lines in the light bands
        for f, col_, w_, a_ in ((LB_A1, "#5a4630", 6, 0.4), (LB_B1, "#3a2a14", 6, 0.5), (LB_Z, "#4c4038", 7, 0.35),
                                (_shift(LB_A1, 46), "#7a6a52", 2.6, 0.22), (_shift(LB_M, 52), "#7c7858", 4, 0.25),
                                (_shift(LB_A0, -6), "#c0b890", 4, 0.4), (_shift(LB_B0, -6), "#c4b494", 4, 0.4)):
            stroke(c, line(X0, f(X0), X1, f(X1)), col_, w_, a=a_, blur=2.4)
        for x, f0, f1, lean in LB_JOINTS:
            stroke(c, "%g,%g %g,%g %g,%g" % (x, f0(x) + 4, x + lean * 0.3, (f0(x) + f1(x + lean)) / 2, x + lean, f1(x + lean) - 3),
                   "#5e4c36", 2.2, a=0.32, blur=1.2)
        # weathering: dirty runs down the concrete (long vertical grain), big soft blotches, rust under the slabs
        tex_fill(c, _quad(LB_A1, LB_C0, X0, X1), noise(0.012, 0.003, 3, 7, gain=0.6), a=0.55, blend="soft")
        tex_fill(c, _quad(_TOP, LB_A1, X0, X1), noise(0.008, 0.004, 3, 3, gain=0.4), a=0.4, blend="soft")
        tex_fill(c, LB, noise(0.004, 0.004, 2, 21, gain=0.6), a=0.4, blend="soft")
        for x, f0, f1, w_, a_ in ((140, LB_B1, LB_C0, 26, 0.32), (360, LB_B1, LB_C0, 34, 0.26), (520, LB_B1, LB_C0, 22, 0.3),
                                  (60, LB_B1, LB_C0, 30, 0.25), (330, LB_A1, LB_B0, 30, 0.09), (540, LB_A1, LB_B0, 24, 0.08),
                                  (620, LB_B1, LB_C0, 16, 0.22)):
            stroke(c, line(x, f0(x), x - 6, f1(x - 6)), "#4a3420", w_, a=a_, cap="butt", blur=9)
        fill(c, ellipse(170, 615, 150, 45, 18), "#a05a28", a=0.2, blur=28)
        fill(c, ellipse(60, 430, 160, 50, 20), "#8a4a20", a=0.3, blur=26)
        fill(c, ellipse(20, 575, 90, 40, 20), "#74746e", a=0.55, blur=24)
        fill(c, ellipse(630, 735, 60, 50, 15), "#e0c8ac", a=0.55, blur=26)
        # the rounded top of the block turns away from the light at its right edge
        fill(c, ellipse(700, 40, 70, 170), "#3a322e", a=0.5, blur=30)


# ---------------------------------------------------------------------------------------- centre block
# front face: top edge straight up to the rounded corner; lit, washed out by the glare
CB_FACE = path("560,377! 684,330! 1361,73! 1380,67 1400,66 1420,69 1436,78 1445,90! 1436,300 1428,700 1420,1500! 560,1500!")
CB_SIDE = path("1445,90! 1470,108 1530,190 1600,290 1700,425 1760,510 1792,560! 1800,620 1822,800 1880,1500! "
               "1420,1500! 1428,700 1436,300!")
CB_STOREYS = [(_ln((680, 502), (1040, 393)), _ln((680, 556), (1040, 449))),      # A .. top of spandrel B
              (_ln((680, 627), (1040, 522)), _ln((680, 718), (1040, 632))),      # C .. top of beam D
              (_ln((680, 763), (1040, 684)), _ln((820, 825), (1040, 784)))]      # E .. top of beam F
# where each spandrel ends (the next soffit line); the last one is hidden behind the deck and the hand and only
# constructed: beam F drawn 86 px deep, a little deeper than the beams above it
CB_NEXT = [CB_STOREYS[1][0], CB_STOREYS[2][0], _shift(CB_STOREYS[2][1], 86)]
CB_POSTS = [(704, 866, 1036, 1201), (698, 857, 1030, 1196), (686, 845, 1028, 1190)]      # window posts per storey
CB_X0, CB_X1 = 560, 1460
SIDE_PAL = dict(brown="#442e1c", dark="#332f23", light_a="#604a37", light_b="#6c6253")


def _cb_glass(c, k, top, bot):
    """what shows in the glass of storey k (soft, low contrast)"""
    q = _quad(_shift(top, 5), bot, CB_X0, CB_X1)
    if k == 0:
        fill(c, q, shader=lin((700, 0), (1150, 0), ["#e1d0bf", "#efe2da", "#faf0ee", "#f3e9e4"], [0, 0.35, 0.6, 1]))
    elif k == 1:
        fill(c, q, shader=lin((700, 0), (1100, 0), ["#dccbb8", "#ddd0c6", "#e4d8d0", "#fcf5fa"], [0, 0.5, 0.7, 0.95]))
        with clip(c, q):
            fill(c, "700,650! 792,682! 790,690! 698,660!", "#f6ece4", a=0.9, blur=1.5)
            fill(c, "888,606! 972,633! 970,641! 886,614!", "#f8f0ea", a=0.9, blur=1.5)
            fill(c, "792,690! 900,655! 905,668! 800,702!", "#c6b6a0", a=0.6, blur=3)
            fill(c, "560,640 860,575 860,600 560,668", "#c9b9a2", a=0.55, blur=5)
            for i in range(5):
                y0 = 600 + i * 9
                stroke(c, line(1040, y0 - 0.25 * 0, 1190, y0 - 38), "#e9dcd8", 2, a=0.5, blur=1.2)
    else:
        fill(c, q, shader=lin((700, 0), (1100, 0), ["#b9a892", "#c3b3a0", "#eee2e0", "#f4eced"], [0, 0.38, 0.5, 1]))
        with clip(c, q):
            # blinds in the left bays: dark slats
            with clip(c, "560,700! 850,700! 850,1000! 560,1000!"):
                for i in range(1, 9):
                    f = _shift(top, 6 + i * 8.4)
                    stroke(c, line(CB_X0, f(CB_X0), 860, f(860)), "#8a7860", 2.6, a=0.75, blur=0.8)


def centre_block(c):
    with clip(c, CB_FACE):
        c.drawPaint(paint(shader=lin((700, 400), (1400, 120), ["#eee5d9", "#ebe5db", "#e4dfda", "#dbd4ce", "#c1b8b2"],
                                     [0, 0.25, 0.55, 0.85, 1])))
        fill(c, ellipse(1080, 440, 300, 90, -16), "#f3eae2", a=0.7, blur=40)
        # a few stains and a panel seam on the bare wall above the windows
        fill(c, ellipse(1033, 318, 9, 3, -20), "#b4a898", a=0.7, blur=1.5)
        fill(c, ellipse(716, 430, 12, 3, -18), "#c2b6a4", a=0.7, blur=1.5)
        # panel seams of the bare wall: two rows of big panels under the parapet
        stroke(c, line(684, 368, 1440, 181), "#b9b0a6", 3.2, a=0.75, blur=1.2)
        stroke(c, line(900, 256, 1440, 112), "#bdb4aa", 2.6, a=0.6, blur=1.2)
        for x in (1041, 1206, 1322):
            stroke(c, line(x, 281 - 0.247 * (x - 1041) + 2, x, 407 - 0.314 * (x - 1000) - 3), "#c8beb2", 2.2, a=0.6, blur=1)
        # the wall is greyer and darker towards the rounded corner (x 1390: #b0a59f at y 130, #c2beb5 at 256)
        fill(c, "1250,60 1460,40 1460,330 1330,300 1270,200", "#a79d96", a=0.5, blur=38)
        tex_fill(c, CB_FACE, noise(0.012, 0.03, 3, 11, gain=0.3), a=0.35, blend="soft")
        for k, (top, bot) in enumerate(CB_STOREYS):
            nxt = CB_NEXT[k]
            _cb_glass(c, k, top, bot)
            # shadow of the beam above on the glass
            fill(c, _quad(top, _shift(top, 9), CB_X0, CB_X1), shader=None, color="#b8a892", a=0.5, blur=2.5)
            # window posts: pale uprights with a darker edge
            for x in CB_POSTS[k]:
                y0, y1 = top(x) + 3, bot(x) + 1
                dark = k > 0 and x < 900
                stroke(c, line(x, y0, x - 1, y1), "#b3a085" if dark else "#efe6dc", 9, cap="butt", blur=0.8)
                stroke(c, line(x + 5, y0, x + 4, y1), "#a8987f", 1.8, a=0.7, blur=0.6)
            # spandrel / beam under the glass: bright top edge, shaded face, dark soffit line of the next storey
            sp = _quad(bot, nxt, CB_X0, CB_X1)
            fill(c, sp, shader=lin((700, 0), (1150, 0), ["#e4d6c9", "#e7dbce", "#ece3da"]))
            fill(c, _quad(bot, _shift(bot, 7), CB_X0, CB_X1), "#fbf6ee", a=0.9, blur=1.2)
            fill(c, _quad(_shift(nxt, -22), nxt, CB_X0, CB_X1), "#cdbfae", a=0.45, blur=6)
            stroke(c, line(CB_X0, bot(CB_X0), CB_X1, bot(CB_X1)), "#c9bba8", 1.6, a=0.7, blur=0.7)
        for k, (top, bot) in enumerate(CB_STOREYS):
            stroke(c, line(CB_X0, top(CB_X0), CB_X1, top(CB_X1)), "#b3a188", 6.5, a=0.95, blur=1.3)
            stroke(c, line(CB_X0, top(CB_X0) + 1, CB_X1, top(CB_X1) + 1), "#8c7d68", 2.4, a=0.8, blur=0.8)
            # bottom rail of the glass
            stroke(c, line(CB_X0, bot(CB_X0) - 4, CB_X1, bot(CB_X1) - 4), "#c4b6a8", 2.4, a=0.8, blur=0.8)
        # the lit face turns into shade towards the rounded corner
        c.drawPaint(paint(shader=lin((1340, 0), (1445, 0), ["#8a826600", "#8a826655", "#817f65cc"], [0, 0.55, 1])))
    with clip(c, CB_SIDE):
        c.drawPaint(paint(shader=lin((1450, 100), (1650, 580), ["#7a7860", "#5c5b39", "#474724"])))
        fill(c, ellipse(1650, 470, 110, 150, -35), "#6a6c44", a=0.8, blur=45)

        def edge(y1600, y1700):
            return _ln((1600, y1600), (1700, y1700))

        low = lambda x: 1400.0
        fill(c, _quad(edge(605, 660), low, 1380, 1920), SIDE_PAL["brown"], blur=3.5)      # the brown starts here
        fill(c, _quad(edge(857, 892), low, 1380, 1920), SIDE_PAL["dark"], blur=3.5)       # darker further down
        for top, bot, tone in ((edge(651, 708), edge(676, 735), "light_a"), (edge(794, 849), edge(857, 892), "light_b"),
                               (edge(948, 978), edge(985, 1005), "light_b")):
            fill(c, _quad(top, bot, 1380, 1920), SIDE_PAL[tone], blur=3.5)
        fill(c, "1420,560 1560,640 1700,700 1700,740 1560,700 1420,640", "#5b4835", a=0.6, blur=22)
        tex_fill(c, CB_SIDE, noise(0.006, 0.03, 3, 5, gain=0.4), a=0.4, blend="soft")
        c.drawPaint(paint(shader=lin((0, 980), (0, 1080), ["#00000000", "#000000aa"])))
    # glare along the silhouette of the shadow side
    with glow_layer(c, 30, 0.9):
        stroke(c, "1440,80 1470,108 1600,290 1700,425 1790,555", "#fbfcc8", 40)


# ---------------------------------------------------------------------------------------- tower
TOWER = path("1600,-90 1633,0 1669,136 1696,255 1730,400 1765,520 1792,560! 1800,620 1822,800 1880,1500! 2300,1500! 2300,-400! 1560,-400!")
# pale concrete corner strip left of the glazing
TOWER_EDGE = path("1600,-90 1633,0 1669,136 1696,255 1730,400 1765,520 1792,560! 1801,636! 1778,509 1755,382 1723.6,227 "
                  "1696,91 1664.5,0 1640,-90!")
TOWER_GRID_L = "1640,-90 1664.5,0 1696,91 1723.6,227 1755,382 1778,509 1801,636 1823.6,773 1842,909 1855,1080"
# storeys, all y at x = 1850: (top of spandrel, top of glass, dark sill line), spandrel colour, glass colour,
# light transoms inside the glass. The period shrinks downwards (208, 180, 168, 164 px).
TOWER_BANDS = [(-140, -45, 152, "#e6dedb", "#b9b1ac", (24, 92)),
               (158, 270, 360, "#f0e8ea", "#dbd0cc", ()),
               (366, 454, 540, "#f0e6e2", "#d5c9b5", ()),
               (546, 618, 708, "#ece0d4", "#e2d3c7", ()),
               (714, 780, 870, "#b89c8a", "#bda497", ()),
               (876, 956, 1040, "#5c4c42", "#93837b", ()),
               (1046, 1100, 1210, "#3a3028", "#3a3028", ())]
TOWER_COLS = [1692, 1783, 1874, 1965]   # mullions at y = 50; they lean with the tower's edge


def _trow(y0):
    k = -0.21 - 0.00025 * y0
    return lambda x: y0 + k * (x - 1850)


def _tcol(x0, y):
    return x0 + 0.177 * (y - 50)


def tower(c):
    XA, XB = 1600, 2000
    with clip(c, TOWER):
        c.drawPaint(paint("#e2d8d0"))
        for i, (ys, yg, yl_, csp, cgl, trans) in enumerate(TOWER_BANDS):
            fs, fg, fl = _trow(ys), _trow(yg), _trow(yl_)
            fill(c, _quad(fs, fg, XA, XB), shader=lin((0, ys), (0, yg), [mix(csp, "#ffffff", 0.0), csp, mix(csp, cgl, 0.35)], [0, 0.6, 1]))
            q = _quad(fg, fl, XA, XB)
            fill(c, q, cgl)
            with clip(c, q):
                tex_fill(c, q, noise(0.02, 0.035, 2, 20 + i, gain=0.8), a=0.55, blend="soft")
                fill(c, _quad(fg, _shift(fg, 14), XA, XB), "#6a5e54", a=0.22, blur=5)
                for t in trans:
                    ft = _trow(t)
                    stroke(c, line(XA, ft(XA), XB, ft(XB)), "#ddd5d0", 11, blur=0.8)
                    stroke(c, line(XA, ft(XA) + 6, XB, ft(XB) + 6), "#6a5e54", 2.0, a=0.6, blur=0.8)
                for x0 in TOWER_COLS:
                    xa, xb = _tcol(x0, fg(x0)), _tcol(x0, fl(x0))
                    stroke(c, line(xa, fg(xa) - 4, xb, fl(xb) + 4), mix(csp, "#b8aea4", 0.5), 9, a=0.95, blur=0.7)
                    stroke(c, line(xa - 5, fg(xa) - 4, xb - 5, fl(xb) + 4), "#5a4e46", 2.2, a=0.75, blur=0.7)
                    stroke(c, line(xa + 5, fg(xa) - 4, xb + 5, fl(xb) + 4), "#5a4e46", 2.0, a=0.6, blur=0.7)
            # sill line under the glass (the strongest line of each storey), soft line at the top of the glass
            stroke(c, line(XA, fl(XA) + 2, XB, fl(XB) + 2), "#5e5046", 5.5, a=0.85, blur=1.1)
            stroke(c, line(XA, fg(XA), XB, fg(XB)), "#8a7c70", 2.6, a=0.6, blur=1.0)
        tex_fill(c, TOWER, noise(0.015, 0.015, 3, 9, gain=0.45), a=0.35, blend="soft")
        # stains running down from the sills
        for x, y, h in ((1760, 200, 60), (1820, 380, 50), (1900, 170, 70), (1840, 560, 40), (1890, 400, 40)):
            fill(c, ellipse(x, y + h / 2, 5, h / 2, -10), "#8a7c70", a=0.3, blur=4)
        fill(c, TOWER_EDGE, shader=lin((0, 0), (0, 640), ["#c9c3be", "#d8d0c6", "#e6dccc", "#d9ccb8"]), blur=1.0)
        stroke(c, TOWER_GRID_L, "#5a524a", 2.4, a=0.75, blur=0.7)
        c.drawPaint(paint(shader=lin((0, 820), (0, 1080), ["#00000000", "#00000060"])))


_DK = [(40, 619), (320, 700), (610, 788), (760, 830), (900, 870)]
DECK_TOP = ([(-400, 619 - 440 * (700 - 619) / 280.0)] + _DK + [(1000, 870 + 100 * (870 - 830) / 140.0),
            (1150, 932), (1500, 1030), (1700, 1090), (2300, 1270)])
DECK = path(" ".join("%g,%g!" % p for p in DECK_TOP) + " 2300,1500! -400,1500!")
DECK_C_BOT = [(x, y + 100 + 0.02 * max(0, x)) for x, y in DECK_TOP]
DECK_C = path(" ".join("%g,%g!" % p for p in DECK_TOP) + " " + " ".join("%g,%g!" % p for p in reversed(DECK_C_BOT)))
DECK_LOW = path("-400,820! 2300,1555! 2300,1640! -400,900!")      # lower dark-grey level (x=150: 920..990)
FIXTURES = ["58,821 112,808", "258,880 346,863", "479,916 533,905", "575,968 610,962", "650,960 725,951",
            "792,996 850,988", "17,1032 108,1013", "267,1062 333,1054", "940,1040 990,1034"]


def deck(c):
    fill(c, DECK, shader=lin((0, 0), (300, 0), (850, 0), ["#0d0c09", "#1f1b14", "#1a1611"]) if False else
         lin((0, 0), (850, 0), ["#0d0c09", "#0e0d0a", "#1f1b14", "#1a1611"], [0, 0.2, 0.4, 1]))
    fill(c, DECK_C, shader=lin((0, 0), (500, 0), (900, 0), ["#2f2c25", "#5a4838", "#3a3029"]) if False else
         lin((0, 0), (900, 0), ["#33302a", "#3a2c21", "#6a5642", "#4a3e34", "#3a3028"], [0, 0.33, 0.55, 0.78, 1]), blur=1.5)
    fill(c, DECK_C, shader=lin((0, 600), (0, 900), ["#00000000", "#00000050"]))
    fill(c, DECK_LOW, "#2a2620", blur=3)
    # edge of the slab catches a little light
    stroke(c, " ".join("%g,%g" % p for p in DECK_TOP[1:7]), "#6a5a48", 3, a=0.5, blur=1.5)      # x 40 .. 1000
    tex_fill(c, DECK_C, noise(0.02, 0.004, 3, 31, gain=0.6), a=0.4, blend="soft")
    for s_ in FIXTURES:
        stroke(c, s_, "#77756f", 15, a=0.28, cap="butt", blur=3)
        stroke(c, s_, "#8a8880", 8, a=0.5, cap="butt", blur=1.8)
    for x in (604, 783):
        stroke(c, line(x, 900, x + 2, 1085), "#050403", 12, a=0.3, blur=4)


SKY_GAP = path("712,-10! 708,83 693,150 693,250 676,333! 684,330! 1361,73! 1380,67 1400,66 1420,69 1436,78 1445,90! "
               "1470,108 1530,190 1600,290 1700,425 1760,510 1792,560! 1765,520 1730,400 1696,255 1669,136 1633,0 1600,-90!")


def draw_bg(c):
    with layer(c, blur=1.3):
        sky(c)
        tower(c)
        centre_block(c)
        left_block(c)
        deck(c)
    with glow_layer(c, 26, 0.42):
        fill(c, SKY_GAP, "#fff8d8")


def glare(c):
    """yellow haze over the top left of the frame (drawn over everything, figure included)"""
    c.drawPaint(paint(shader=rad((-40, 120), 620, ["#fff0b8f0", "#fbe6a2c8", "#f2d68e78", "#ecd08a24", "#ecd08a00"],
                                 [0, 0.25, 0.5, 0.75, 1]), blend="screen"))
