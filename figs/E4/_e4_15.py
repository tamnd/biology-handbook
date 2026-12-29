"""Shared helpers for the figures of E4, Chapter 15, The world after. The drawings are our own and simplified.

One unit of a drawing is one inch on the page. An animal looks to the right, and `s` is its height or its length. The accent
marks the one thing to follow: a hind leg, a pulley, a middle toe. HAIR is the coat of the mammoth, BONE is bone, and GHOST is the
pale outline of a restored body."""

import csv
from pathlib import Path

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

LINE = 0.165                    # the distance of two lines of one label
HAIR = tint("membrane", 0.48)
FAR = tint("membrane", 0.30)
STRAND = "membrane"
GRASS = tint("wall", 0.60)
SEA = tint("water", 0.72)
BONE = tint("muted", 0.84)
GHOST = tint("water", 0.88)
IVORY = tint("membrane", 0.90)
LATE = tint("rna", 0.55)
CLIMATE = Path(__file__).resolve().parents[2] / "data" / "E4" / "deep-sea-thermometer" / "extract"


def w(frac):
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    """A label; a list of words gives lines under each other, the first at the height y."""
    for k, one in enumerate([words] if isinstance(words, str) else words):
        c.text((x, y - LINE * k), "\\strut " + one, pos=pos, color=color, **kw)


def line(c, *pts, color="ink", width=1.0, dash="solid", **kw):
    c.path(list(pts), color=color, width=width, dash=dash, **kw)


def box(c, x0, y0, x1, y1, fill, color="ink", width=0.7, **kw):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width, **kw)


def lead(c, *pts, width=0.6):
    c.path(list(pts), color="ink", width=width)


def oval(x, y, a, b=0.0, n=40, turn=0.0):
    return sh.place(sh.blob(a, b or a, rough=0, n=n), (x, y), turn, 1.0, False)


def curve(pts, n=12, closed=False):
    return sh.spline(np.array(pts, float), n=n, closed=closed)


def put(pts, x, y, s=1.0, turn=0.0, flip=False):
    return sh.place(np.asarray(pts, float), (x, y), turn, s, flip)


def rod(pts, wide, n=8):
    """The outline of a limb along a smooth line; `wide` holds its widths, spread evenly from the first point to the last."""
    p = curve(pts, n=n)
    return sh.tube(p, np.interp(np.linspace(0, 1, len(p)), np.linspace(0, 1, len(wide)), wide))


def bone(c, p, q, wide, color, width=0.6, end=1.35):
    """A bone from p to q that is a little thicker at both ends."""
    p, q = np.array(p, float), np.array(q, float)
    k = np.linspace(0, 1, 13)
    c.polygon(sh.tube(p + (q - p) * k[:, None], wide * (1 + (end - 1) * np.abs(2 * k - 1) ** 3)), fill=color, color="ink", width=width)


def bar(c, x, y, long, words, under=True):
    """A scale bar with its words."""
    line(c, (x, y), (x + long, y), width=1.6)
    for u in (x, x + long):
        line(c, (u, y - 0.035), (u, y + 0.035), width=0.8)
    say(c, x + long / 2, y - 0.13 if under else y + 0.13, words)


def climate(name):
    """The rows of one extract of the deep-sea curve, as numbers."""
    with (CLIMATE / f"{name}.csv").open() as h:
        return [{k: float(v) for k, v in r.items() if v} for r in csv.DictReader(h)]


# ------------------------------------------------------------------------------------------------ the mammoth
BACK = [(0.0, 0.56), (0.03, 0.70), (0.10, 0.78), (0.22, 0.83), (0.36, 0.89), (0.50, 0.97), (0.61, 1.005), (0.71, 0.985), (0.79, 0.955), (0.85, 0.98), (0.91, 1.05), (0.985, 1.095),
        (1.06, 1.075), (1.115, 0.99), (1.14, 0.88), (1.165, 0.76)]
FRONT = [(1.165, 0.76), (1.13, 0.66), (1.05, 0.595), (0.985, 0.55), (0.95, 0.47), (0.925, 0.36)]
TRUNK = [(1.08, 0.80), (1.145, 0.62), (1.16, 0.46), (1.145, 0.31), (1.15, 0.19), (1.205, 0.125), (1.255, 0.145)]
TUSK = [(1.10, 0.655), (1.17, 0.50), (1.30, 0.385), (1.455, 0.40), (1.545, 0.53), (1.53, 0.67), (1.455, 0.745)]


def mammoth(c, x, y, s, fine=True, width=0.9, dash="solid", fill=HAIR, far=FAR, flip=False):
    """A woolly mammoth from the side; (x, y) is the ground under its tail, s its height at the shoulder."""
    q = lambda pts: put(pts, x, y, s, 0, flip)  # noqa: E731
    rs = np.random.RandomState(15)
    # the far legs and the far tusk
    for pts, wide in (([(0.30, 0.5), (0.31, 0.25), (0.30, 0.0)], [0.2, 0.14, 0.135]), ([(0.69, 0.5), (0.70, 0.25), (0.70, 0.0)], [0.2, 0.14, 0.135])):
        c.polygon(q(cut(rod(pts, wide))), fill=far, color="ink", width=width * 0.8, dash=dash)
    c.polygon(q(rod([(u + 0.075, v + 0.055) for u, v in TUSK], [0.055, 0.052, 0.046, 0.034, 0.012])), fill=IVORY, color="ink", width=width * 0.8, dash=dash)
    c.polygon(q(rod([(0.03, 0.70), (-0.02, 0.6), (-0.025, 0.47)], [0.05, 0.035, 0.045])), fill=fill, color="ink", width=width * 0.8, dash=dash)
    for pts, wide in (([(0.13, 0.55), (0.12, 0.3), (0.13, 0.12), (0.135, 0.0)], [0.26, 0.17, 0.14, 0.15]), ([(0.84, 0.5), (0.845, 0.25), (0.85, 0.0)], [0.22, 0.15, 0.15])):
        c.polygon(q(cut(rod(pts, wide))), fill=fill, color="ink", width=width, dash=dash)
        for d in (-0.045, 0.0, 0.045):
            if fine:
                for v in (0.10, 0.17, 0.24):
                    c.spline(q([(pts[-1][0] + d + 0.01, v + 0.03), (pts[-1][0] + d, v), (pts[-1][0] + d - 0.012, v - 0.025)]), color=STRAND, width=0.4)
                c.spline(q([(pts[-1][0] + d - 0.018, 0.0), (pts[-1][0] + d, 0.026), (pts[-1][0] + d + 0.018, 0.0)]), color="ink", width=width * 0.5)
    # the body with the skirt of long hair
    n = 26 if fine else 11
    hem = []
    u = np.linspace(0.925, 0.0, n + 1)
    low = np.interp(u, [0.0, 0.12, 0.4, 0.75, 0.925], [0.44, 0.33, 0.255, 0.24, 0.31])
    for k in range(n):
        m = (u[k] + u[k + 1]) / 2
        hem += [(u[k] - 0.004, low[k] + 0.03), (m + 0.006, low[k] - 0.005), (m - 0.012, low[k] - 0.03 - 0.03 * rs.rand()), (u[k + 1] + 0.004, low[k] - 0.002)]
    body = np.vstack([curve(BACK, 8), curve(FRONT, 6)[1:-1], hem, [(0.0, 0.5)]])
    trunk = rod(TRUNK, [0.17, 0.14, 0.11, 0.09, 0.075, 0.06, 0.04])
    c.polygon(q(sh.union([body, trunk], grain=0.006 if fine else 0.012)), fill=fill, color="ink", width=width, dash=dash)
    if fine:
        # strands of the coat: longer below, following the slope of the body
        for _ in range(190):
            a = rs.uniform(0.04, 0.95)
            top = np.interp(a, [p[0] for p in BACK], [p[1] for p in BACK]) - 0.06
            b = rs.uniform(0.37, top)
            long = 0.05 + 0.13 * (top - b)
            lean = -0.02 - 0.03 * rs.rand()
            c.spline(q([(a, b), (a + 0.4 * lean, b - 0.5 * long), (a + lean, b - long)]), color=STRAND, width=0.4)
        for a in np.linspace(0.05, 0.91, 60):
            b = np.interp(a, u[::-1], low[::-1]) + 0.05 * rs.rand()
            c.spline(q([(a, b + 0.05), (a - 0.012, b), (a - 0.03, b - 0.07 - 0.03 * rs.rand())]), color=STRAND, width=0.5)
        for _ in range(14):
            a, b = rs.uniform(0.92, 1.05), rs.uniform(1.0, 1.06)
            c.spline(q([(a, b), (a + 0.01, b - 0.04), (a + 0.012, b - 0.07)]), color=STRAND, width=0.4)
        for v in np.linspace(0.58, 0.2, 9):
            i = np.interp(v, [0.19, 0.31, 0.46, 0.62], [1.15, 1.145, 1.16, 1.145])
            c.spline(q([(i - 0.035, v), (i, v - 0.012), (i + 0.035, v)]), color=STRAND, width=0.4)
    c.polygon(q(curve([(0.905, 0.86), (0.935, 0.88), (0.965, 0.84), (0.955, 0.76), (0.925, 0.72), (0.9, 0.78)], closed=True)), fill=far, color="ink", width=width * 0.7, dash=dash)
    c.circle(q([(1.062, 0.80)])[0], 0.013 * s, fill="ink", color=None, n=20)
    c.polygon(q(rod(TUSK, [0.062, 0.058, 0.05, 0.036, 0.012])), fill=IVORY, color="ink", width=width, dash=dash)


def cut(pts):
    """A foot stands flat: no point below the ground."""
    pts = np.array(pts)
    pts[:, 1] = np.maximum(pts[:, 1], 0.0)
    return pts


# ------------------------------------------------------------------------------------------------ the early whales
# Each skeleton has the length 1, from the tip of the tail at x = 0 to the tip of the snout at x = 1. `spine` runs from the skull
# to the tail; `n` is the number of vertebrae that we draw, `high` their height, `up` the height of the spines on them, each
# spread evenly along the spine. `ribs` gives the first and the last share of the spine with ribs, and their length. A limb is a
# list of joints; `toes` are the tips of its digits.
WHALES = {
    "Pakicetus": dict(
        spine=[(0.795, 0.290), (0.74, 0.268), (0.66, 0.280), (0.55, 0.288), (0.45, 0.280), (0.385, 0.262), (0.30, 0.222), (0.20, 0.165), (0.10, 0.110), (0.0, 0.070)],
        n=52, high=[0.017, 0.020, 0.021, 0.022, 0.018, 0.013, 0.009, 0.005], up=[0.012, 0.030, 0.026, 0.022, 0.012, 0.004, 0.0, 0.0], ribs=(0.10, 0.34, 0.105),
        skull=[(0.782, 0.300), (0.790, 0.322), (0.815, 0.334), (0.850, 0.330), (0.885, 0.316), (0.94, 0.306), (0.985, 0.302), (1.0, 0.292), (0.992, 0.283), (0.93, 0.281), (0.86, 0.280), (0.81, 0.276)],
        jaw=[(0.806, 0.284), (0.80, 0.262), (0.83, 0.256), (0.90, 0.264), (0.985, 0.272), (0.99, 0.278), (0.91, 0.277), (0.84, 0.274)], eye=(0.862, 0.316),
        fore=[(0.725, 0.262), (0.755, 0.195), (0.715, 0.130), (0.735, 0.055), (0.745, 0.020)], blade=(0.715, 0.285), hand=[(0.772, 0.002), (0.782, 0.006), (0.762, 0.0)],
        hip=[(0.415, 0.268), (0.385, 0.248), (0.352, 0.222)], hind=[(0.385, 0.246), (0.428, 0.160), (0.368, 0.090), (0.378, 0.028)], foot=[(0.408, 0.0), (0.420, 0.004), (0.396, 0.0)],
        limb=0.017, far=(-0.055, 0.045),
        body=[(1.012, 0.294), (0.975, 0.262), (0.88, 0.246), (0.80, 0.232), (0.765, 0.180), (0.66, 0.152), (0.55, 0.158), (0.45, 0.185), (0.395, 0.180), (0.345, 0.205), (0.26, 0.180), (0.12, 0.098), (-0.012, 0.058), (0.0, 0.082),
              (0.13, 0.140), (0.28, 0.236), (0.38, 0.300), (0.52, 0.325), (0.66, 0.325), (0.74, 0.312), (0.785, 0.336), (0.83, 0.352), (0.89, 0.332), (0.98, 0.316)]),
    "Ambulocetus": dict(
        spine=[(0.765, 0.140), (0.71, 0.135), (0.62, 0.155), (0.52, 0.160), (0.43, 0.147), (0.36, 0.125), (0.26, 0.092), (0.13, 0.055), (0.0, 0.030)],
        n=50, high=[0.017, 0.020, 0.022, 0.022, 0.019, 0.015, 0.010, 0.005], up=[0.010, 0.026, 0.024, 0.020, 0.012, 0.005, 0.0, 0.0], ribs=(0.09, 0.40, 0.092),
        skull=[(0.752, 0.150), (0.762, 0.172), (0.790, 0.182), (0.822, 0.188), (0.850, 0.176), (0.90, 0.158), (0.96, 0.152), (0.995, 0.146), (1.0, 0.136), (0.985, 0.131), (0.90, 0.130), (0.82, 0.130), (0.775, 0.126)],
        jaw=[(0.775, 0.132), (0.768, 0.108), (0.80, 0.102), (0.88, 0.108), (0.975, 0.117), (0.99, 0.125), (0.90, 0.126), (0.82, 0.123)], eye=(0.826, 0.172),
        fore=[(0.700, 0.120), (0.722, 0.078), (0.676, 0.055), (0.700, 0.022)], blade=(0.70, 0.150), hand=[(0.742, 0.000), (0.752, 0.006), (0.730, 0.0), (0.756, 0.014)],
        hip=[(0.445, 0.142), (0.415, 0.122), (0.372, 0.108)], hind=[(0.415, 0.120), (0.462, 0.078), (0.392, 0.042), (0.420, 0.018)], foot=[(0.516, 0.000), (0.530, 0.006), (0.500, 0.0), (0.538, 0.014)],
        limb=0.018, far=(-0.07, 0.030),
        body=[(1.012, 0.140), (0.98, 0.108), (0.88, 0.094), (0.79, 0.084), (0.74, 0.060), (0.64, 0.042), (0.54, 0.044), (0.45, 0.062), (0.36, 0.080), (0.24, 0.058), (0.12, 0.032), (-0.012, 0.020), (0.0, 0.042),
              (0.13, 0.076), (0.26, 0.116), (0.37, 0.160), (0.50, 0.196), (0.63, 0.196), (0.72, 0.176), (0.77, 0.188), (0.822, 0.202), (0.87, 0.186), (0.95, 0.166)]),
    "Maiacetus": dict(
        spine=[(0.755, 0.145), (0.71, 0.140), (0.62, 0.156), (0.52, 0.160), (0.42, 0.150), (0.30, 0.134), (0.15, 0.116), (0.0, 0.105)],
        n=52, high=[0.017, 0.020, 0.022, 0.024, 0.021, 0.016, 0.011, 0.006], up=[0.010, 0.030, 0.028, 0.022, 0.014, 0.006, 0.0, 0.0], ribs=(0.08, 0.38, 0.100),
        skull=[(0.742, 0.155), (0.755, 0.180), (0.785, 0.187), (0.820, 0.182), (0.860, 0.166), (0.92, 0.158), (0.98, 0.152), (1.0, 0.144), (0.99, 0.136), (0.90, 0.134), (0.82, 0.133), (0.765, 0.130)],
        jaw=[(0.768, 0.136), (0.760, 0.112), (0.80, 0.106), (0.88, 0.113), (0.975, 0.123), (0.99, 0.130), (0.90, 0.130), (0.82, 0.127)], eye=(0.830, 0.168),
        fore=[(0.700, 0.122), (0.716, 0.082), (0.668, 0.060), (0.650, 0.046)], blade=(0.70, 0.152), hand=[(0.594, 0.022), (0.590, 0.032), (0.602, 0.012), (0.612, 0.006)],
        hip=[(0.440, 0.144), (0.410, 0.122), (0.368, 0.110)], hind=[(0.410, 0.121), (0.448, 0.082), (0.384, 0.062), (0.364, 0.050)], foot=[(0.272, 0.022), (0.268, 0.034), (0.282, 0.010), (0.294, 0.002)],
        limb=0.016, far=(-0.045, 0.012),
        body=[(1.012, 0.146), (0.98, 0.116), (0.88, 0.100), (0.79, 0.086), (0.73, 0.060), (0.62, 0.040), (0.52, 0.050), (0.42, 0.080), (0.30, 0.096), (0.15, 0.092), (-0.012, 0.096), (-0.012, 0.114), (0.15, 0.138),
              (0.30, 0.164), (0.42, 0.188), (0.52, 0.200), (0.63, 0.200), (0.71, 0.186), (0.765, 0.200), (0.81, 0.200), (0.87, 0.180), (0.95, 0.166)]),
    "Dorudon": dict(
        spine=[(0.800, 0.112), (0.76, 0.110), (0.66, 0.124), (0.54, 0.126), (0.40, 0.114), (0.26, 0.100), (0.12, 0.094), (0.02, 0.092)],
        n=52, high=[0.016, 0.018, 0.022, 0.026, 0.028, 0.027, 0.022, 0.010], up=[0.008, 0.026, 0.024, 0.020, 0.017, 0.012, 0.004, 0.0], ribs=(0.06, 0.36, 0.090),
        skull=[(0.788, 0.122), (0.798, 0.144), (0.826, 0.150), (0.856, 0.146), (0.890, 0.132), (0.94, 0.124), (0.985, 0.119), (1.0, 0.112), (0.99, 0.105), (0.90, 0.103), (0.84, 0.102), (0.805, 0.100)],
        jaw=[(0.808, 0.105), (0.802, 0.084), (0.83, 0.079), (0.90, 0.086), (0.98, 0.094), (0.992, 0.100), (0.90, 0.099), (0.85, 0.097)], eye=(0.862, 0.134),
        fore=[(0.752, 0.092), (0.735, 0.056), (0.705, 0.030), (0.694, 0.022)], blade=(0.750, 0.120), hand=[(0.654, 0.000), (0.650, 0.008), (0.662, -0.006)],
        flipper=[(0.765, 0.078), (0.748, 0.036), (0.708, 0.006), (0.652, -0.018), (0.640, -0.004), (0.668, 0.028), (0.718, 0.062), (0.735, 0.086)],
        hip=[(0.392, 0.078), (0.372, 0.072), (0.354, 0.070)], hind=[(0.372, 0.070), (0.388, 0.052), (0.368, 0.042)], foot=[(0.352, 0.032), (0.350, 0.037), (0.356, 0.028)],
        limb=0.008, far=None, fluke=[(0.060, 0.098), (0.030, 0.112), (-0.010, 0.150), (-0.040, 0.166), (-0.030, 0.130), (-0.016, 0.094), (-0.036, 0.058), (-0.052, 0.022), (-0.018, 0.040), (0.030, 0.076), (0.060, 0.086)],
        body=[(1.012, 0.112), (0.98, 0.086), (0.90, 0.072), (0.81, 0.058), (0.70, 0.030), (0.58, 0.024), (0.46, 0.042), (0.32, 0.060), (0.18, 0.066), (0.05, 0.080), (0.05, 0.106), (0.18, 0.130), (0.34, 0.150), (0.50, 0.166),
              (0.66, 0.168), (0.77, 0.152), (0.82, 0.164), (0.87, 0.156), (0.94, 0.134)]),
    "Basilosaurus": dict(
        spine=[(0.900, 0.060), (0.88, 0.059), (0.80, 0.066), (0.68, 0.060), (0.54, 0.050), (0.40, 0.056), (0.26, 0.066), (0.12, 0.060), (0.02, 0.050)],
        n=48, high=[0.008, 0.012, 0.015, 0.017, 0.018, 0.018, 0.015, 0.007], up=[0.004, 0.012, 0.009, 0.006, 0.005, 0.004, 0.002, 0.0], ribs=(0.05, 0.24, 0.046),
        skull=[(0.893, 0.066), (0.898, 0.077), (0.914, 0.080), (0.932, 0.077), (0.952, 0.070), (0.985, 0.064), (1.0, 0.059), (0.99, 0.055), (0.95, 0.054), (0.91, 0.053)],
        jaw=[(0.905, 0.055), (0.900, 0.045), (0.92, 0.042), (0.96, 0.047), (0.99, 0.051), (0.95, 0.052)], eye=(0.934, 0.070),
        fore=[(0.878, 0.050), (0.868, 0.031), (0.852, 0.018), (0.847, 0.014)], blade=(0.875, 0.066), hand=[(0.826, 0.002), (0.824, 0.007), (0.830, -0.002)],
        flipper=[(0.885, 0.043), (0.874, 0.020), (0.854, 0.004), (0.826, -0.009), (0.819, -0.001), (0.833, 0.016), (0.858, 0.033), (0.868, 0.046)],
        hip=[(0.330, 0.038), (0.321, 0.035), (0.313, 0.034)], hind=[(0.321, 0.034), (0.330, 0.024), (0.321, 0.018)], foot=[(0.314, 0.012), (0.313, 0.015)],
        limb=0.0055, far=None, fluke=[(0.030, 0.055), (0.014, 0.062), (-0.008, 0.080), (-0.022, 0.086), (-0.018, 0.070), (-0.011, 0.051), (-0.022, 0.032), (-0.030, 0.014), (-0.012, 0.024), (0.014, 0.040), (0.030, 0.046)],
        body=[(1.008, 0.059), (0.98, 0.043), (0.93, 0.035), (0.86, 0.024), (0.78, 0.016), (0.68, 0.022), (0.54, 0.027), (0.40, 0.034), (0.26, 0.044), (0.12, 0.044), (0.025, 0.044), (0.025, 0.057), (0.12, 0.078), (0.26, 0.089),
              (0.40, 0.079), (0.54, 0.073), (0.68, 0.083), (0.80, 0.090), (0.89, 0.079), (0.92, 0.088), (0.955, 0.077)]),
}


def whale(c, name, x, y, s, width=0.55, ghost=True, fine=True, leg="accent"):
    """One early whale as a skeleton; (x, y) is the point (0, 0) of its drawing and s its length."""
    a = WHALES[name]
    q = lambda pts: put(pts, x, y, s)  # noqa: E731
    pale, line_far = tint("muted", 0.93), tint("ink", 0.45)
    if ghost:
        for part in ("body", "fluke", "flipper"):
            if part in a:
                c.polygon(q(curve(a[part], 8, closed=True)), fill=GHOST, color=tint("water", 0.25), width=0.6, dash="dashed")

    def limb(joints, tips, fill, edge, dx=0.0, dy=0.0, turn=0.0):
        g = np.array(joints, float)
        if turn:
            g = sh.place(g - g[0], g[0], turn)
        end = np.array(tips, float) + (g[-1] - np.array(joints[-1]))
        g, end = g + (dx, dy), end + (dx, dy)
        w0 = a["limb"]
        for k, tip in enumerate(end):
            c.polygon(q(sh.tube(np.linspace(g[-1], tip, 5), np.array([0.42, 0.36, 0.34, 0.34, 0.24]) * w0)), fill=fill, color=edge, width=width * 0.6)
        for k in range(len(g) - 1, 0, -1):
            m = np.linspace(0, 1, 11)
            c.polygon(q(sh.tube(g[k - 1] + (g[k] - g[k - 1]) * m[:, None], w0 * (1 - 0.13 * k) * (0.72 + 0.42 * np.abs(2 * m - 1) ** 3))), fill=fill, color=edge, width=width * 0.8)

    if a["far"]:
        limb(a["fore"], a["hand"], pale, line_far, dx=a["far"][0] * 0.75, turn=-6)
        limb(a["hind"], a["foot"], tint(leg, 0.72), line_far, dx=a["far"][0], turn=-5)
    p = curve(a["spine"], 40)
    p = sh.resample(p, n=600)
    k = np.linspace(0, 1, 600)
    grid = lambda v: np.interp(k, np.linspace(0, 1, len(v)), v)  # noqa: E731
    high, up, nr = grid(a["high"]), grid(a["up"]), sh.normals(p)
    if nr[300][1] < 0:
        nr = -nr
    tg = sh.tangents(p)
    r0, r1, long = a["ribs"]
    for u in np.linspace(r0, r1, 13):
        i = int(u * 599)
        m = (u - r0) / (r1 - r0)
        f = long * (0.62 + 0.9 * m - 0.95 * m * m)
        c.spline(q([p[i], p[i] + (-0.10 * f, -0.30 * f), p[i] + (-0.10 * f, -0.68 * f), p[i] + (0.10 * f, -1.0 * f)]), color="ink", width=width * 1.5, cap="round")
        c.spline(q([p[i], p[i] + (-0.10 * f, -0.30 * f), p[i] + (-0.10 * f, -0.68 * f), p[i] + (0.10 * f, -1.0 * f)]), color=BONE, width=width * 0.6, cap="round")
    edges = np.linspace(0, 599, a["n"] + 1)
    for i in range(a["n"]):
        i0, i1 = int(edges[i] + 1.2), int(edges[i + 1] - 1.2)
        mid = (i0 + i1) // 2
        if up[mid] > 0.002 and fine:
            t = p[mid] + nr[mid] * (high[mid] / 2 + up[mid]) + tg[mid] * up[mid] * 0.35
            b0, b1 = p[mid] + nr[mid] * high[mid] * 0.4 - tg[mid] * 0.0035 * (1 + 40 * up[mid]) * 0.5, p[mid] + nr[mid] * high[mid] * 0.4 + tg[mid] * 0.0035 * (1 + 40 * up[mid]) * 0.5
            c.polygon(q([b0, t - tg[mid] * 0.0022, t + tg[mid] * 0.0022, b1]), fill=BONE, color="ink", width=width * 0.55)
        h0, h1 = high[i0] / 2, high[i1] / 2
        c.polygon(q([p[i0] + nr[i0] * h0, p[i1] + nr[i1] * h1, p[i1] - nr[i1] * h1, p[i0] - nr[i0] * h0]), fill=BONE, color="ink", width=width * 0.6)
    c.polygon(q(curve(a["jaw"], 6, closed=True)), fill=BONE, color="ink", width=width)
    c.polygon(q(curve(a["skull"], 6, closed=True)), fill=BONE, color="ink", width=width)
    c.polygon(q(oval(*a["eye"], 0.011 if a["limb"] > 0.007 else 0.006, 0.008 if a["limb"] > 0.007 else 0.0045)), fill=tint("ink", 0.45), color="ink", width=width * 0.6)
    b, f = np.array(a["blade"]), np.array(a["fore"][0])
    wide = 0.036 if a["limb"] > 0.009 else (0.032 if a["limb"] > 0.006 else 0.014)
    limb(a["fore"], a["hand"], BONE, "ink")
    c.polygon(q(curve([f + (0.007, 0), b + (wide * 0.55, 0.002), b + (0, 0.008), b - (wide * 0.6, 0.002), f - (0.007, 0)], 5, closed=True)), fill=BONE, color="ink", width=width * 0.8)
    limb(a["hind"], a["foot"], leg, "ink" if a["far"] else leg)
    c.polygon(q(rod(a["hip"], [a["limb"] * 1.25, a["limb"] * 0.95, a["limb"] * 0.8])), fill=BONE, color="ink", width=width * 0.8)


# ------------------------------------------------------------------------------------------------ horses: feet and teeth
def bones(c, pts, wides, color, width=0.6):
    """A chain of bones through the joints pts, one width for each bone."""
    for p, q, wide in zip(pts, pts[1:], wides):
        p, q = np.array(p, float), np.array(q, float)
        d = (q - p) * 0.035
        bone(c, p + d, q - d, wide, color, width=width, end=1.3)


def hoof(c, x, y, wide, high, color, width=0.6):
    """A hoof from the front: wide at the ground (y), narrow at the top."""
    c.polygon(curve([(x - 0.32 * wide, y + high), (x, y + 1.06 * high), (x + 0.32 * wide, y + high), (x + 0.47 * wide, y + 0.4 * high), (x + 0.5 * wide, y + 0.02), (x + 0.3 * wide, y), (x - 0.3 * wide, y),
                     (x - 0.5 * wide, y + 0.02), (x - 0.47 * wide, y + 0.4 * high)], 6, closed=True), fill=color, color="ink", width=width)


def wrist(c, x, y, wide, color, width=0.6):
    """The end of the forearm and the two rows of small bones of the wrist; y is their lower edge."""
    c.polygon(curve([(x - 0.42 * wide, y + 0.42), (x - 0.40 * wide, y + 0.30), (x - 0.5 * wide, y + 0.21), (x - 0.42 * wide, y + 0.175), (x + 0.42 * wide, y + 0.175), (x + 0.5 * wide, y + 0.21), (x + 0.40 * wide, y + 0.30), (x + 0.42 * wide, y + 0.42)], 6),
              fill=color, color="ink", width=width)
    for row, n in ((0.128, 3), (0.045, 3)):
        for k in range(n):
            u = x + ((k + 0.5) / n - 0.5) * wide
            c.polygon(sh.place(sh.blob(0.47 * wide / n, 0.038, rough=0, n=28, power=3.2), (u, y + row), 0, 1, False), fill=color, color="ink", width=width * 0.9)


def foot(c, name, x, y, s=1.0, width=0.6, top=True, middle="accent"):
    """A front foot from the front, with the ground at y and a height of about 1.4 s. The middle toe has its own colour."""
    q = lambda pts: [(x + u * s, y + v * s) for u, v in pts]  # noqa: E731
    k = lambda v: [u * s for u in v]  # noqa: E731
    if name == "Hyracotherium":
        if top:
            wrist(c, x, y + 0.98 * s, 0.42 * s, BONE, width)
        bones(c, q([(0.19, 0.95), (0.29, 0.52), (0.345, 0.36), (0.375, 0.24)]), k([0.055, 0.052, 0.045]), BONE, width)
        hoof(c, x + 0.395 * s, y + 0.10 * s, 0.10 * s, 0.13 * s, BONE, width)
        bones(c, q([(-0.15, 0.96), (-0.24, 0.42), (-0.285, 0.24), (-0.305, 0.12)]), k([0.075, 0.066, 0.058]), BONE, width)
        hoof(c, x - 0.315 * s, y + 0.02 * s, 0.12 * s, 0.10 * s, BONE, width)
        bones(c, q([(0.10, 0.96), (0.165, 0.42), (0.195, 0.24), (0.21, 0.12)]), k([0.075, 0.066, 0.058]), BONE, width)
        hoof(c, x + 0.217 * s, y + 0.02 * s, 0.12 * s, 0.10 * s, BONE, width)
        bones(c, q([(-0.02, 0.965), (-0.04, 0.38), (-0.045, 0.20), (-0.045, 0.10)]), k([0.10, 0.085, 0.075]), middle, width)
        hoof(c, x - 0.045 * s, y, 0.16 * s, 0.10 * s, middle, width)
    elif name == "Merychippus":
        if top:
            wrist(c, x, y + 0.98 * s, 0.34 * s, BONE, width)
        for d in (-1, 1):
            bones(c, q([(0.115 * d, 0.95), (0.150 * d, 0.44), (0.185 * d, 0.32), (0.195 * d, 0.23)]), k([0.042, 0.046, 0.042]), BONE, width)
            hoof(c, x + 0.198 * d * s, y + 0.13 * s, 0.075 * s, 0.10 * s, BONE, width)
        bones(c, q([(0, 0.955), (0, 0.40), (0, 0.22), (0, 0.12)]), k([0.155, 0.14, 0.13]), middle, width)
        hoof(c, x, y, 0.25 * s, 0.13 * s, middle, width)
    else:
        if top:
            wrist(c, x, y + 0.98 * s, 0.34 * s, BONE, width)
        for d in (-1, 1):
            c.polygon(sh.tube(np.array(q([(0.155 * d, 0.965), (0.150 * d, 0.80), (0.132 * d, 0.62), (0.124 * d, 0.55)])), np.array([0.066, 0.042, 0.028, 0.034]) * s), fill=BONE, color="ink", width=width)
        bones(c, q([(0, 0.95), (0, 0.42), (0, 0.25), (0, 0.14)]), k([0.17, 0.17, 0.17]), middle, width)
        hoof(c, x, y, 0.36 * s, 0.17 * s, middle, width)


def tooth(c, x, top, wide, crown, root, ridges=3, width=0.7):
    """A cheek tooth from the side: the crown from `top` down, then its roots."""
    h = wide / 2
    low = top - crown
    for d in (-1, 1):
        c.polygon(curve([(x + d * 0.02 * wide, low + 0.03), (x + d * 0.10 * wide, low - 0.35 * root), (x + d * 0.26 * wide, low - root), (x + d * 0.40 * wide, low - 0.6 * root), (x + d * 0.47 * wide, low + 0.03)], 6), fill=tint("membrane", 0.72), color="ink", width=width)
    cusps = []
    for k in range(ridges):
        a, b = x - h + wide * k / ridges, x - h + wide * (k + 1) / ridges
        cusps += [(a + 0.01, top - 0.030), ((a + b) / 2, top)]
    cusps += [(x + h - 0.01, top - 0.030)]
    side = min(0.05, 0.2 * crown)
    c.polygon(np.vstack([cusps, [(x + h, top - side), (x + 0.97 * h, low + side), (x + 0.84 * h, low), (x, low - 0.015), (x - 0.84 * h, low), (x - 0.97 * h, low + side), (x - h, top - side)]]), fill=IVORY, color="ink", width=width)
    for k in range(1, ridges):
        u = x - h + wide * k / ridges
        c.spline([(u, top - 0.03), (u + 0.012, top - crown * 0.5), (u - 0.006, low + 0.02)], color="ink", width=width * 0.6)
    for k in range(ridges):
        u = x - h + wide * (k + 0.72) / ridges
        c.spline([(u, top - 0.05), (u, low + 0.05)], color="muted", width=width * 0.45)


# ------------------------------------------------------------------------------------------------ small drawings
BEAST = [(0.02, 0.27), (0.10, 0.34), (0.24, 0.39), (0.40, 0.39), (0.55, 0.375), (0.66, 0.385), (0.74, 0.42), (0.80, 0.45), (0.87, 0.42), (0.95, 0.355), (0.995, 0.315), (0.985, 0.285), (0.90, 0.27), (0.80, 0.255), (0.72, 0.205), (0.60, 0.165),
         (0.42, 0.155), (0.25, 0.165), (0.10, 0.17), (0.03, 0.21)]


def beast(c, x, y, s, fill=None, color="ink", width=0.8, dash="dashed", heavy=0.0):
    """An early mammal with a long tail and flat feet; s is its length without the tail, (x, y) the ground under its hips."""
    fill = fill or tint("rna", 0.72)
    q = lambda pts: np.asarray(pts, float) * (s, s * (1 + heavy)) + np.array([x, y])  # noqa: E731
    k = 1 + heavy
    leg = lambda pts, wide: q(cut(rod(pts, [u * k for u in wide])))  # noqa: E731
    parts = [curve(BEAST, 6, closed=True), rod([(0.08, 0.26), (-0.10, 0.22), (-0.28, 0.11), (-0.46, 0.055), (-0.62, 0.07)], [0.11, 0.075, 0.05, 0.035, 0.012]),
             cut(rod([(0.14, 0.24), (0.20, 0.13), (0.11, 0.065), (0.13, 0.015), (0.215, 0.012)], [0.17 * k, 0.09 * k, 0.05 * k, 0.045 * k, 0.03])),
             cut(rod([(0.68, 0.26), (0.65, 0.14), (0.68, 0.07), (0.67, 0.015), (0.755, 0.012)], [0.14 * k, 0.075 * k, 0.055 * k, 0.045 * k, 0.03]))]
    for pts, wide in (([(0.24, 0.22), (0.31, 0.12), (0.24, 0.06), (0.26, 0.012), (0.335, 0.012)], [0.12, 0.08, 0.05, 0.04, 0.028]), ([(0.58, 0.22), (0.545, 0.13), (0.575, 0.06), (0.565, 0.012), (0.64, 0.012)], [0.1, 0.07, 0.05, 0.04, 0.028])):
        c.polygon(leg(pts, wide), fill=fill, color=color, width=width * 0.8, dash=dash)
    c.polygon(q(sh.union(parts, grain=0.008)), fill=fill, color=color, width=width, dash=dash)
    c.polygon(q(oval(0.755, 0.425, 0.038, 0.042, n=20)), fill=fill, color=color, width=width * 0.7)
    c.circle(q([(0.862, 0.365)])[0], 0.013 * s, fill=color, color=None, n=16)


def palm(c, x, y, s, width=0.7):
    """A palm tree of the height s."""
    top = np.array([x + 0.05 * s, y + 0.72 * s])
    c.polygon(sh.tube(curve([(x, y), (x + 0.02 * s, y + 0.38 * s), top], 8), np.interp(np.linspace(0, 1, 17), [0, 1], [0.085 * s, 0.05 * s])), fill=tint("membrane", 0.45), color="ink", width=width * 0.8)
    for deg, long in ((172, 0.40), (140, 0.42), (108, 0.36), (75, 0.36), (42, 0.42), (8, 0.40), (205, 0.34), (-28, 0.34)):
        a = np.radians(deg)
        tip = top + long * s * np.array([np.cos(a), np.sin(a) - 0.35])
        mid = top + 0.55 * long * s * np.array([np.cos(a), np.sin(a) + 0.12])
        c.polygon(sh.tube(curve([top, mid, tip], 7), np.interp(np.linspace(0, 1, 15), [0, 0.4, 1], [0.025 * s, 0.10 * s, 0.01 * s])), fill=tint("plastid", 0.35), color="ink", width=width * 0.6)
