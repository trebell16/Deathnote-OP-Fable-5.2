from dn import *
import skia

VP = (1060.0, -650.0)


def _u(x, y):
    return (x - VP[0]) / (y - VP[1])


def _x(u, y):
    return VP[0] + u * (y - VP[1])


U0 = -0.772          # left edge of the key block
PITCH = 0.0738       # one key unit
GAP = 0.27           # dark gap between two caps, in key units
# rows from the back to the front: (centre y, half height)
ROW_Y = [(216, 5.0), (241, 5.5), (263, 6.0), (284, 6.0), (304, 6.5), (324, 7.0)]
# key widths in units, left to right; a negative number is an empty gap
LAYOUT = [
    [-0.65, 0.85, -0.32, 0.85, 0.85, 0.85, 0.85, -0.66, 1, 1, 1, 1, -0.7, 1.03, 1.03, 1.03, 1.03],   # Esc, F1..F12
    [-0.12] + [1] * 15,                          # number row
    [1.5] + [1] * 12 + [1.2],                    # tab ... top of enter
    [1.85] + [1] * 12,                           # caps lock ...
    [2.45] + [1] * 10 + [1.45],                  # shift ... right shift
    [1.08] * 5 + [2.9] + [1] * 5,                # bottom row with the space bar
]
ROW_SCALE = [1.0, 0.995, 1.0, 1.012, 1.04, 1.0]
# number pad: four columns right of the frame bar, one row per keyboard row; 0 = no key, 2 = a double-width key
NUM_U0, NUM_PITCH, NUM_CAP = 0.354, 0.057, 0.040
NUMPAD = [[1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 0], [1, 1, 1, 0], [1, 1, 1, 0], [2, 0, 1, 0]]
# tall keys (a span in U, first row, last row): enter in the main block, "+" and enter in the pad's last column
TALL = [((U0 + 13.9 * PITCH, U0 + 14.7 * PITCH - GAP * PITCH), 2, 3),
        ((NUM_U0 + 3 * NUM_PITCH, NUM_U0 + 3 * NUM_PITCH + NUM_CAP), 2, 3),
        ((NUM_U0 + 3 * NUM_PITCH, NUM_U0 + 3 * NUM_PITCH + NUM_CAP), 4, 5)]
# arrow keys in their recess, in front of the right end of the main block
ARROW_U0, ARROW_Y, ARROW_HH = 0.1416, 353, 7.0


def _quad(ul, ur, yt, yb):
    return poly("%.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f" % (_x(ul, yt), yt, _x(ur, yt), yt, _x(ur, yb), yb, _x(ul, yb), yb))


def _key(ul, ur, yt, yb, cap_h):
    """(key path, lighter cap path on its upper part, x centre)"""
    ym = (yt + yb) / 2
    inset = 3.0 / (ym - VP[1])
    return (_quad(ul, ur, yt, yb), _quad(ul + inset, ur - inset, yt, yt + cap_h), (_x(ul, ym) + _x(ur, ym)) / 2)


KEYS = []
for (yc, hh), widths, sc in zip(ROW_Y, LAYOUT, ROW_SCALE):
    u = U0
    for wd in widths:
        if wd > 0:
            KEYS.append(_key(u, u + (wd - GAP) * PITCH * sc, yc - hh, yc + hh, hh * 0.85))
        u += abs(wd) * PITCH * sc
for (yc, hh), cols in zip(ROW_Y, NUMPAD):
    for i, n in enumerate(cols):
        if n:
            ul = NUM_U0 + i * NUM_PITCH
            KEYS.append(_key(ul, ul + NUM_CAP + (n - 1) * NUM_PITCH, yc - hh, yc + hh, hh * 0.85))
for (ul, ur), r0, r1 in TALL:
    KEYS.append(_key(ul, ur, ROW_Y[r0][0] - ROW_Y[r0][1], ROW_Y[r1][0] + ROW_Y[r1][1], 6.0))
ARROWS = [_key(ARROW_U0 + i * NUM_PITCH, ARROW_U0 + i * NUM_PITCH + NUM_CAP, ARROW_Y - ARROW_HH, ARROW_Y + ARROW_HH,
               ARROW_HH * 0.85) for i in range(3)]

# keyboard plate (top surface) and front face
PLATE = path("398,191! 1540,191! 1560,215 1578,255 1596,295 1614,330 1642,352! 270,352! 296,310 330,262 366,220")
FRONT = path("270,350! 1648,350! 1655,360 1658,385 1652,402! 1640,404! 290,404! 270,402 264,385 264,362")
# arrow-key cluster sits a little lower on the plate
ARROW_PLATE = poly("1186,336 1376,336 1378,374 1185,374")


def keyboard(c):
    fill(c, PLATE, shader=lin((300, 0), (1640, 0), ["#141e1c", "#1e2926", "#2c3833", "#38443d", "#36423a"], [0, 0.25, 0.5, 0.8, 1]))
    # lit rim along the back and the left bevel
    taper(c, "400,193 900,192 1550,193", 3.5, "#56625a", a=0.8, w0=0.6, w1=0.9)
    taper(c, "396,194 366,222 330,264 298,308 272,350", 4.5, "#4c5a55", a=0.9, w0=0.6, w1=1.0)
    taper(c, "1542,194 1562,218 1580,258 1598,298 1616,332 1644,352", 6, "#7d8a7f", a=0.85, w0=0.6, w1=1.0)
    # pale frame bar between the main block and the number pad
    fill(c, poly("1312,196 1348,196 1396,350 1356,350"), "#6f7c71", a=0.9)
    for kp, cap, xc in KEYS:
        t = clamp((xc - 300) / 1300.0, 0, 1)
        base = mix("#34423d", "#56625a", t ** 0.8)
        fill(c, kp, base)
        fill(c, cap, mix("#42504a", "#6c786e", t ** 0.8), a=0.6)
    # front face, lit from the right
    fill(c, FRONT, shader=lin((270, 0), (1650, 0), ["#3a4846", "#42524e", "#425250", "#3c4a44", "#36443e"], [0, 0.2, 0.55, 0.8, 1]))
    fill(c, FRONT, shader=lin((0, 350), (0, 404), ["#ffffff20", "#ffffff00", "#00000030"]))
    taper(c, "272,351 900,350 1648,351", 2.5, "#7e9188", a=0.6)
    # arrow keys sit in a recess cut into the front
    fill(c, ARROW_PLATE, "#2c3732")
    for kp, cap, xc in ARROWS:
        fill(c, kp, "#5a675d")
        fill(c, cap, "#6e7b70", a=0.6)


DESK_STOPS = (["#253438", "#2b3f44", "#2a4244", "#46654f", "#3c5741"], [0.03, 0.22, 0.36, 0.73, 0.97])
DARK_OBJ = path("1692,0! 1892,0! 1892,200 1890,262 1878,280 1860,286 1730,284 1708,272 1694,240 1692,180")
DARK_BASE = path("1570,280! 1884,276! 1884,440! 1672,442! 1640,412 1620,370 1600,320")
MOUSE = path("1756,294 1798,286 1838,298 1862,328 1860,360 1838,368 1806,352 1772,322")


def background(c):
    c.drawPaint(paint("#1b1e1b"))
    # desk: teal at the left, green at the right, darker towards the bottom
    fill(c, rect(0, 150, 1920, 930), shader=lin((0, 0), (1920, 0), *DESK_STOPS))
    c.drawRect(skia.Rect.MakeLTRB(0, 150, 1920, 1080),
               paint(shader=lin((0, 150), (0, 1080), ["#00000040", "#00000000", "#00000000", "#0000001c"], [0, 0.35, 0.7, 1])))
    # far wall at the left: dark, with dim vertical uprights
    fill(c, rect(0, 0, 400, 200), "#121310")
    for x0, w, colr in [(36, 18, "#1e221c"), (148, 14, "#1b1e19"), (240, 22, "#20251f")]:
        fill(c, rect(x0, 0, w, 185), colr, blur=4)
    fill(c, rect(0, 175, 400, 40), shader=lin((0, 175), (0, 215), ["#181a1700", "#1d211f"]))
    # the area left of the keyboard sinks into shadow
    fill(c, poly("0,190 400,190 300,330 255,420 0,470"), "#1b2321", a=0.75, blur=30)
    # monitor: body, bezel, dark screen
    fill(c, rect(380, 0, 1140, 195), "#151714")
    fill(c, rect(380, 120, 1140, 75), shader=lin((380, 0), (1520, 0), ["#0f110d", "#171915", "#1c201c"], [0, 0.4, 1]))
    fill(c, path("425,0! 1506,0! 1506,104! 1494,118 1480,121! 448,121! 432,116 425,104!"), "#252925")
    fill(c, path("440,0! 1494,0! 1494,100! 1484,111 1472,113! 458,113! 446,109 440,100!"), shader=lin((440, 0), (1494, 0), ["#030503", "#101210", "#141613", "#1b1d19"], [0, 0.25, 0.6, 1]))
    taper(c, "431,0! 431,102! 440,116 458,121! 1480,121! 1500,116 1505,102! 1505,0!", 5, "#565c53", a=0.9, blur=1.5)
    # pale upright left of the keyboard
    fill(c, rect(300, 0, 72, 196), shader=lin((300, 0), (372, 0), ["#2a3a37", "#24312f", "#1f2a29"]), blur=2)
    taper(c, "312,0 312,195", 5, "#334542", a=0.8, blur=2)
    # right side: dark corner (CRT / box), pale strip, green strip, dark base, mouse
    fill(c, rect(1506, 0, 414, 300), "#24271f")
    fill(c, path("1640,0! 1692,0! 1692,108 1684,118! 1648,118! 1640,108"), "#3f443a", blur=2)
    fill(c, DARK_OBJ, shader=lin((0, 0), (0, 286), ["#2a2f29", "#1a1f1b", "#141916"]), blur=4)
    taper(c, "1886,0 1888,150 1886,262", 3, "#3a423a", a=0.8, blur=2)
    fill(c, rect(1885, 0, 35, 460), shader=lin((0, 0), (0, 460), ["#5a7052", "#40603c", "#3c5a40"]), blur=4)
    fill(c, DARK_BASE, shader=lin((0, 296), (0, 445), ["#1b2324", "#121a1d", "#131a1d"]), blur=5)
    fill(c, MOUSE, "#0a1113", blur=3)
    taper(c, "1764,294 1800,288 1836,298 1852,312", 6, "#4c5754", a=0.8, blur=3)
    # keyboard (out of focus) with its contact shadow
    fill(c, rect(250, 398, 1420, 22), "#0c1210", a=0.65, blur=6)
    with layer(c, blur=2.8):
        keyboard(c)
    # haze: a broad soft shaft of light coming down from the upper right towards the pool (lower left)
    with layer(c, a=1.0, blur=45, blend='screen'):
        fill(c, poly("1360,-40 1960,-40 1960,20 1880,90 1800,150 1720,190 1640,222 1560,245 1450,262 1300,290 1100,420 520,330 900,165"),
             shader=lin((1750, 0), (950, 430), ["#5c6456", "#363e34", "#262c24", "#1a1e1a00"], [0, 0.35, 0.7, 1]))
    with layer(c, a=1.0, blur=70, blend='screen'):
        fill(c, ellipse(930, 240, 260, 110), "#2c302a")
        fill(c, ellipse(1630, 230, 80, 70), "#3a4038")
        fill(c, ellipse(1330, 470, 230, 60), "#1a2a1e")
    # brighter core of the shaft, crossing the lower right of the monitor
    with layer(c, a=1.0, blur=28, blend='screen'):
        fill(c, poly("1500,-30 1680,-30 1400,190 1120,400 820,380 1180,180"),
             shader=lin((1600, 0), (1050, 380), ["#2c3028", "#2a2e26", "#10120f00"], [0, 0.55, 1]))
