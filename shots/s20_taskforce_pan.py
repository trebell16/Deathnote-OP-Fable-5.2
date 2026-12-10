"""Between those keys the steps"). (a position over time, like the camera keys themselves). tau(f) re-times a frame inside its 12-frame key interval moves and stand when it stands. Every head uses the same tau (they slide in proportion)."""
import math

F0, STEP = 2462, 12
PAN_TX = [
    262.0, 260.0, 258.2, 257.2, 251.3, 245.8, 243.2, 238.2, 235.1, 234.8, 234.1, 231.8,
    226.5, 223.9, 215.8, 207.1, 204.8, 201.4, 199.0, 198.8, 198.9, 197.2, 193.0, 191.2,
    186.9, 182.6, 178.2, 169.8, 165.8, 161.4, 156.5, 153.4, 148.2, 145.3, 139.8, 135.3,
    133.2, 129.1, 127.0, 127.0, 127.2, 124.3, 119.3, 116.7, 113.0, 111.2, 106.7, 99.9,
    96.7, 91.3, 88.7, 84.0, 79.0, 76.6, 70.8, 68.0, 63.0, 57.7, 55.3, 51.1,
    48.3, 43.3, 38.8, 35.7, 30.0, 26.8, 22.2, 17.4, 14.7, 10.7, 8.9, 4.1,
    0.0, -2.0, -6.2, -8.6, -12.8, -17.0, -18.7, -19.0, -19.5, -21.2, -24.8, -27.8,
    -32.5, -36.0, -44.0, -53.8, -59.4, -59.5, -59.4, -60.9, -64.6, -66.9, -71.3, -73.4,
    -79.2, -86.8, -90.8, -90.6, -90.5, -92.3, -96.4, -98.7, -103.3, -105.5, -112.9, -121.5,
    -126.6, -126.7, -126.8, -128.8, -133.7, -136.1, -145.4, -150.2, -157.0, -162.1, -164.0, -163.8,
    -163.8, -164.9, -167.8, -169.0, -176.5, -180.1, -186.3, -191.3, -193.5, -193.7, -194.2, -196.7,
    -202.2, -205.1, -214.4, -219.5, -226.5, -231.0, -233.7, -233.4, -233.5, -236.1, -241.4, -243.9,
    -243.9,
]


def _tx(f):
    u = min(max(float(f) - F0, 0.0), len(PAN_TX) - 1.0)
    i = min(int(math.floor(u)), len(PAN_TX) - 2)
    return PAN_TX[i] + (PAN_TX[i + 1] - PAN_TX[i]) * (u - i)


def tau(f):
    """the frame number to give the cameras at frame f"""
    if f <= F0 or f >= F0 + len(PAN_TX) - 1:
        return f
    k0 = F0 + STEP * int((f - F0) // STEP)
    k1 = min(k0 + STEP, F0 + len(PAN_TX) - 1)
    a, b = _tx(k0), _tx(k1)
    if abs(b - a) < 2.0:                 # hardly any pan in this interval: leave the time alone
        return f
    t = (_tx(f) - a) / (b - a)
    return k0 + (k1 - k0) * min(max(t, 0.0), 1.0)
