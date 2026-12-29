"""Shared helpers for the figures of E4, Chapter 16, What the whole record says. The drawings are our own and simplified.

One unit of a drawing is one inch on the page. The three tints stand for the three eras, OLD for the rock before them.
The orange accent marks the one thing to look at. The counts come from the data set data/E4/marine-genera."""

import csv
from pathlib import Path

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

LINE = 0.165                    # the distance of two lines of one label
ERA = {"old": "muted", "Paleozoic": "membrane", "Mesozoic": "plastid", "Cenozoic": "rna"}
GREY = tint("ink", 0.55)
PALE = tint("muted", 0.80)
WOOD = tint("muted", 0.62)
DARK = tint("ink", 0.25)
SHELL = tint("membrane", 0.80)
SKIN = tint("water", 0.62)
FIN = tint("water", 0.80)
DATA = Path(__file__).resolve().parents[2] / "data" / "E4" / "marine-genera" / "extract"


def era(ma, light=0.62):
    """The tint of the era of an age in millions of years."""
    name = "old" if ma > 538.8 else "Paleozoic" if ma > 251.902 else "Mesozoic" if ma > 66.0 else "Cenozoic"
    return tint(ERA[name], light)


def table(name):
    with (DATA / f"{name}.csv").open() as h:
        return list(csv.DictReader(h))


def w(frac):
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    """A label; a list of words gives lines under each other, the first at the height y."""
    for k, one in enumerate([words] if isinstance(words, str) else words):
        c.text((x, y - LINE * k), "\\strut " + one, pos=pos, color=color, **kw)


def line(c, *pts, color="ink", width=1.0, dash="solid"):
    c.path(list(pts), color=color, width=width, dash=dash)


def box(c, x0, y0, x1, y1, fill, color="ink", width=0.7):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width)


def oval(x, y, a, b=0.0, n=40, turn=0.0):
    return sh.place(sh.blob(a, b or a, rough=0, n=n), (x, y), turn, 1.0, False)


def curve(pts, n=12, closed=False):
    return sh.spline(np.array(pts, float), n=n, closed=closed)


def put(pts, x, y, s=1.0, turn=0.0, flip=False):
    return sh.place(np.asarray(pts, float), (x, y), turn, s, flip)


def both(upper):
    """A closed outline from its upper half, mirrored at the axis y = 0."""
    u = np.array(upper, float)
    return np.vstack([u, u[::-1] * np.array([1, -1])])


def number(c, x, y, words, r=0.095, fill="white", color="ink"):
    """A number in a small circle."""
    c.circle((x, y), r, fill=fill, color=color, width=0.8, n=40)
    say(c, x, y, str(words))




# ------------------------------------------------------------------------------------------------ four fossils
def trilobite(c, x, y, s, turn=0.0, rings=11, fill=SHELL, width=0.7):
    """A trilobite from above, of the length s, with its head to the right (turn = 0)."""
    q = lambda p: put(p, x, y, s, turn)                                              # noqa: E731
    x0, x1 = 0.17, -0.31
    half = lambda t: 0.275 - 0.10 * t ** 1.6                                         # noqa: E731
    axis = lambda t: 0.095 - 0.035 * t                                               # noqa: E731
    step = (x0 - x1) / rings
    tail = curve([(x1 + 0.01, 0.172), (-0.37, 0.155), (-0.44, 0.09), (-0.465, 0.0)], 8)
    c.polygon(q(both(tail)), fill=fill, color="ink", width=width)
    for k in reversed(range(rings)):
        t = (k + 0.5) / rings
        a, b = x0 - step * k, x0 - step * (k + 1)
        h, g = half(t), axis(t)
        for m in (1, -1):
            p = curve([(a, m * g), (a - 0.002, m * (g + 0.55 * (h - g))), (a - 0.012, m * h * 0.97), (b - 0.022, m * h), (b - 0.006, m * (g + 0.55 * (h - g))), (b, m * g)], 5)
            c.polygon(q(p), fill=fill, color="ink", width=width * 0.75)
        c.polygon(q(curve([(a + 0.006, 0), (a, g), (b, g), (b + 0.006, 0), (b, -g), (a, -g)], 5, True)), fill=fill, color="ink", width=width * 0.75)
    head = curve([(x0 - 0.045, 0.300), (x0 + 0.06, 0.292), (0.33, 0.235), (0.43, 0.135), (0.465, 0.0)], 10)
    inner = curve([(x0, 0.262), (x0 + 0.002, 0.13), (x0, 0.0)], 6)
    c.polygon(q(both(np.vstack([inner[::-1], head]))), fill=fill, color="ink", width=width)
    c.polygon(q(both(curve([(x0 + 0.012, 0.09), (0.27, 0.095), (0.36, 0.085), (0.402, 0.0)], 8))), fill=fill, color="ink", width=width)
    for m in (1, -1):
        c.polygon(q(put(oval(0, 0, 0.036, 0.020, 24), 0.275, m * 0.158, 1.0, -14 * m)), fill="ink", color="ink", width=0.4)


def brachiopod(c, x, y, s, ribs=11, fill=SHELL, width=0.7):
    """A ribbed shell with two halves, in front view, with the short stalk below; s is its width."""
    q = lambda p: put(p, x, y, s)                                                    # noqa: E731
    c.polygon(q(curve([(-0.05, -0.02), (-0.045, -0.16), (-0.09, -0.27), (0.09, -0.27), (0.045, -0.16), (0.05, -0.02)], 6)), fill=PALE, color="ink", width=width)
    edge = curve([(-0.50, 0.04), (-0.49, 0.24), (-0.36, 0.50), (-0.12, 0.64), (0.12, 0.64), (0.36, 0.50), (0.49, 0.24), (0.50, 0.04)], 8)
    c.polygon(q(np.vstack([edge, [(0.12, -0.02), (0.0, -0.07), (-0.12, -0.02)]])), fill=fill, color="ink", width=width)
    inner = curve([(-0.47, 0.05), (-0.44, 0.23), (-0.31, 0.45), (-0.10, 0.56), (0.10, 0.56), (0.31, 0.45), (0.44, 0.23), (0.47, 0.05)], 8)
    c.polygon(q(np.vstack([inner, [(0.10, 0.02), (-0.10, 0.02)]])), fill=fill, color="ink", width=width)
    for k in range(1, ribs):
        e = inner[int(k * (len(inner) - 1) / ribs)]
        c.spline(q([(e[0] * 0.14, 0.05), (e[0] * 0.62, e[1] * 0.55), (e[0] * 0.97, e[1] * 0.97)]), color="ink", width=width * 0.6)


def ammonite(c, x, y, s, fill=SHELL, width=0.7):
    """The coiled house of an ammonite with ribs; s is its width."""
    r = lambda t: 0.5 * 0.42 ** ((2 * np.pi * 3 - t) / (2 * np.pi))                   # noqa: E731
    p = lambda t, k=1.0: np.array([r(t) * k * np.cos(t), r(t) * k * np.sin(t)])      # noqa: E731
    T = 2 * np.pi * 3
    c.polygon(put([p(t) for t in np.linspace(T - 2 * np.pi, T, 90)], x, y, s), fill=fill, color="ink", width=width)
    c.path(put([p(t) for t in np.linspace(1.0, T, 220)], x, y, s), color="ink", width=width)
    for t in np.arange(T - 4 * np.pi + 0.1, T - 0.05, 0.23):
        a, b = p(t, 0.47), p(t + 0.06, 0.97)
        m = (p(t - 0.05, 0.72))
        c.spline(put([a, m, b], x, y, s), color="ink", width=width * 0.65)


def snail(c, x, y, s, fill=SHELL, width=0.7):
    """A tall snail shell with its tip up, s high."""
    q = lambda p: put(p, x, y, s, 8)                                                 # noqa: E731
    n, top, ratio = 9, 0.5, 1.27
    size = np.array([ratio ** k for k in range(n)])
    edges = top - np.concatenate([[0], np.cumsum(size)]) / size.sum() * 0.82
    for k in range(n):
        a, b = edges[k], edges[k + 1]
        g = 0.225 * (top - b) / 0.82
        g0 = 0.225 * (top - a) / 0.82
        d = 0.10 * g / 0.225
        c.polygon(q(curve([(-g0 * 0.95, a - d * 0.3), (-g * 1.08, (a + b) / 2 - d * 0.35), (-g * 0.98, b - d * 0.3), (0, b - d * 0.05 + 0.0), (g * 0.98, b + d * 0.35), (g * 1.08, (a + b) / 2 + d * 0.3),
                           (g0 * 0.95, a + d * 0.3), (0, a + d * 0.1)], 6, True)), fill=fill, color="ink", width=width)
    b = edges[-1]
    c.polygon(q(curve([(-0.02, b + 0.07), (0.13, b + 0.10), (0.21, b + 0.01), (0.17, b - 0.11), (0.04, b - 0.15), (-0.03, b - 0.06)], 7, True)), fill=DARK, color="ink", width=width)


# ------------------------------------------------------------------------------------------------ three fishes, head to the left
def fin(c, q, a, b, edge, rays=8, fill=FIN, width=0.6, start=0.0):
    """A fin with its root from a to b and its outer edge along the points edge (from a to b), with rays."""
    e = curve(edge, 8)
    c.polygon(q(np.vstack([[a], e, [b]])), fill=fill, color="ink", width=width)
    a, b = np.array(a, float), np.array(b, float)
    for t in np.linspace(0.06, 0.94, rays):
        p, z = a + (b - a) * t, e[int(t * (len(e) - 1))]
        c.path(q([p + (z - p) * start, p + (z - p) * 0.93]), color="ink", width=width * 0.5)


def lobe(c, q, pts, wide, fill=SKIN, width=0.7):
    """A stalk of flesh through the points, wide at each of them."""
    c.polygon(q(sh.tube(curve(pts, 8), np.interp(np.linspace(0, len(pts) - 1, (len(pts) - 1) * 8 + 1), np.arange(len(pts)), wide))), fill=fill, color="ink", width=width)


def latimeria(c, x, y, s, width=0.8):
    """A coelacanth of today, s long, with the tip of its snout at (x, y)."""
    q = lambda p: put(p, x, y, s)                                                    # noqa: E731
    fin(c, q, (0.665, 0.065), (0.915, 0.010), [(0.665, 0.065), (0.715, 0.120), (0.80, 0.142), (0.885, 0.118), (0.925, 0.055), (0.918, 0.012)], 15)
    fin(c, q, (0.665, -0.070), (0.915, -0.012), [(0.665, -0.070), (0.715, -0.125), (0.80, -0.146), (0.885, -0.120), (0.925, -0.056), (0.918, -0.014)], 15)
    fin(c, q, (0.915, 0.012), (0.915, -0.014), [(0.915, 0.012), (0.955, 0.034), (0.995, 0.022), (1.0, -0.002), (0.995, -0.026), (0.955, -0.036), (0.915, -0.014)], 7)
    fin(c, q, (0.365, 0.090), (0.425, 0.088), [(0.365, 0.090), (0.385, 0.165), (0.425, 0.198), (0.475, 0.178), (0.495, 0.130), (0.425, 0.088)], 8)
    fin(c, q, (0.605, 0.105), (0.625, 0.085), [(0.605, 0.105), (0.618, 0.160), (0.655, 0.182), (0.695, 0.160), (0.700, 0.118), (0.625, 0.085)], 9)
    fin(c, q, (0.610, -0.112), (0.632, -0.095), [(0.610, -0.112), (0.625, -0.168), (0.665, -0.190), (0.715, -0.168), (0.715, -0.125), (0.632, -0.095)], 9)
    lobe(c, q, [(0.555, 0.055), (0.590, 0.088), (0.625, 0.103)], [0.060, 0.046, 0.030])
    lobe(c, q, [(0.560, -0.060), (0.595, -0.095), (0.630, -0.112)], [0.060, 0.046, 0.030])
    fin(c, q, (0.478, -0.128), (0.500, -0.110), [(0.478, -0.128), (0.490, -0.180), (0.525, -0.198), (0.565, -0.172), (0.560, -0.135), (0.500, -0.110)], 9)
    lobe(c, q, [(0.425, -0.070), (0.460, -0.103), (0.497, -0.123)], [0.055, 0.045, 0.030])
    body = curve([(0.000, 0.004), (0.018, 0.038), (0.065, 0.068), (0.125, 0.088), (0.20, 0.098), (0.32, 0.104), (0.44, 0.100), (0.56, 0.084), (0.68, 0.058), (0.80, 0.036), (0.90, 0.017), (0.935, 0.0),
                  (0.90, -0.018), (0.80, -0.040), (0.68, -0.066), (0.56, -0.088), (0.44, -0.102), (0.32, -0.106), (0.21, -0.100), (0.13, -0.084), (0.055, -0.056), (0.014, -0.030)], 8, True)
    c.polygon(q(body), fill=SKIN, color="ink", width=width)
    for t in np.linspace(0.27, 0.80, 12):                       # rows of scales
        h = np.interp(t, [0.2, 0.44, 0.56, 0.68, 0.80], [0.098, 0.100, 0.084, 0.058, 0.036])
        c.spline(q([(t, h * 0.82), (t + 0.018, h * 0.4), (t + 0.022, 0.0), (t + 0.018, -h * 0.4), (t, -h * 0.84)]), color="ink", width=width * 0.35)
    c.spline(q([(0.222, 0.080), (0.245, 0.02), (0.235, -0.045), (0.195, -0.088)]), color="ink", width=width)
    c.spline(q([(0.008, -0.020), (0.050, -0.022), (0.100, -0.042)]), color="ink", width=width)
    c.polygon(q(oval(0.082, 0.028, 0.0175)), fill="white", color="ink", width=width * 0.8)
    c.polygon(q(oval(0.082, 0.028, 0.0085)), fill="ink", color="ink", width=0.3)
    fin(c, q, (0.300, -0.062), (0.305, -0.040), [(0.300, -0.062), (0.325, -0.108), (0.372, -0.122), (0.402, -0.086), (0.380, -0.050), (0.305, -0.040)], 9)
    lobe(c, q, [(0.238, -0.020), (0.275, -0.036), (0.312, -0.055)], [0.048, 0.042, 0.028])


def miguashaia(c, x, y, s, width=0.8):
    """The coelacanth Miguashaia, restored, s long; the body bends up into the tail."""
    q = lambda p: put(p, x, y, s)                                                    # noqa: E731
    fin(c, q, (0.70, -0.040), (0.90, 0.055), [(0.70, -0.040), (0.735, -0.115), (0.79, -0.140), (0.845, -0.105), (0.875, -0.040), (0.90, 0.055)], 13)
    fin(c, q, (0.76, 0.060), (0.985, 0.142), [(0.76, 0.060), (0.80, 0.110), (0.87, 0.145), (0.94, 0.163), (0.985, 0.142)], 12)
    fin(c, q, (0.90, 0.055), (0.985, 0.135), [(0.90, 0.055), (0.935, 0.070), (0.965, 0.098), (0.985, 0.135)], 5)
    fin(c, q, (0.485, 0.080), (0.535, 0.074), [(0.485, 0.080), (0.520, 0.140), (0.570, 0.158), (0.590, 0.130), (0.535, 0.074)], 6)
    fin(c, q, (0.605, 0.066), (0.670, 0.056), [(0.605, 0.066), (0.640, 0.136), (0.700, 0.160), (0.730, 0.125), (0.670, 0.056)], 7)
    fin(c, q, (0.575, -0.075), (0.635, -0.062), [(0.575, -0.075), (0.605, -0.140), (0.655, -0.160), (0.690, -0.125), (0.635, -0.062)], 7)
    fin(c, q, (0.420, -0.095), (0.470, -0.088), [(0.420, -0.095), (0.445, -0.150), (0.495, -0.165), (0.525, -0.130), (0.470, -0.088)], 6)
    body = curve([(0.000, -0.012), (0.012, 0.030), (0.055, 0.075), (0.120, 0.098), (0.20, 0.103), (0.32, 0.098), (0.45, 0.086), (0.58, 0.069), (0.70, 0.056), (0.80, 0.072), (0.90, 0.112), (0.985, 0.142),
                  (0.93, 0.085), (0.86, 0.030), (0.78, -0.018), (0.70, -0.044), (0.58, -0.076), (0.45, -0.094), (0.32, -0.100), (0.20, -0.096), (0.10, -0.080), (0.030, -0.050)], 8, True)
    c.polygon(q(body), fill=SKIN, color="ink", width=width)
    for t in np.linspace(0.27, 0.70, 11):
        h = np.interp(t, [0.2, 0.45, 0.58, 0.70], [0.098, 0.088, 0.070, 0.048])
        c.spline(q([(t, h * 0.82), (t + 0.018, h * 0.4), (t + 0.022, 0.0), (t + 0.018, -h * 0.4), (t, -h * 0.84)]), color="ink", width=width * 0.35)
    c.spline(q([(0.205, 0.086), (0.232, 0.02), (0.220, -0.045), (0.180, -0.084)]), color="ink", width=width)
    c.spline(q([(0.006, -0.030), (0.050, -0.032), (0.100, -0.050)]), color="ink", width=width)
    c.polygon(q(oval(0.066, 0.030, 0.0165)), fill="white", color="ink", width=width * 0.8)
    c.polygon(q(oval(0.066, 0.030, 0.0080)), fill="ink", color="ink", width=0.3)
    fin(c, q, (0.285, -0.070), (0.290, -0.048), [(0.285, -0.070), (0.310, -0.112), (0.350, -0.122), (0.372, -0.092), (0.350, -0.060), (0.290, -0.048)], 7)
    lobe(c, q, [(0.225, -0.030), (0.260, -0.046), (0.295, -0.062)], [0.042, 0.038, 0.026])


def foreyia(c, x, y, s, width=0.8):
    """The coelacanth Foreyia, restored, s long, with its dome of a head and its small mouth that points down."""
    q = lambda p: put(p, x, y, s)                                                    # noqa: E731
    fin(c, q, (0.66, 0.080), (0.80, 0.005), [(0.66, 0.080), (0.72, 0.170), (0.82, 0.205), (0.93, 0.165), (0.99, 0.070), (1.0, 0.0)], 13)
    fin(c, q, (0.66, -0.085), (0.80, -0.005), [(0.66, -0.085), (0.72, -0.172), (0.82, -0.205), (0.93, -0.165), (0.99, -0.070), (1.0, 0.0)], 13)
    fin(c, q, (0.40, 0.165), (0.50, 0.130), [(0.40, 0.165), (0.43, 0.285), (0.50, 0.335), (0.58, 0.300), (0.61, 0.215), (0.50, 0.130)], 9)
    fin(c, q, (0.565, 0.115), (0.62, 0.090), [(0.565, 0.115), (0.600, 0.200), (0.650, 0.215), (0.680, 0.165), (0.62, 0.090)], 6)
    fin(c, q, (0.565, -0.120), (0.62, -0.095), [(0.565, -0.120), (0.595, -0.200), (0.645, -0.218), (0.680, -0.170), (0.62, -0.095)], 6)
    fin(c, q, (0.420, -0.185), (0.460, -0.170), [(0.420, -0.185), (0.440, -0.235), (0.480, -0.245), (0.500, -0.210), (0.460, -0.170)], 5)
    body = curve([(0.30, 0.205), (0.40, 0.172), (0.50, 0.135), (0.60, 0.100), (0.70, 0.062), (0.82, 0.018), (0.86, 0.0), (0.82, -0.020), (0.70, -0.066), (0.60, -0.108), (0.50, -0.158), (0.40, -0.200),
                  (0.30, -0.215), (0.22, -0.150), (0.20, 0.0), (0.22, 0.15)], 8, True)
    c.polygon(q(body), fill=SKIN, color="ink", width=width)
    for t in np.linspace(0.43, 0.76, 9):
        h = np.interp(t, [0.40, 0.50, 0.60, 0.70, 0.82], [0.172, 0.137, 0.100, 0.060, 0.018])
        c.spline(q([(t, h * 0.82), (t + 0.016, h * 0.4), (t + 0.020, 0.0), (t + 0.016, -h * 0.4), (t, -h * 0.86)]), color="ink", width=width * 0.35)
    head = curve([(0.012, -0.090), (0.010, -0.020), (0.030, 0.070), (0.080, 0.155), (0.155, 0.215), (0.235, 0.232), (0.310, 0.208), (0.355, 0.140), (0.372, 0.040), (0.360, -0.070), (0.320, -0.165),
                  (0.250, -0.215), (0.170, -0.210), (0.120, -0.185), (0.085, -0.205), (0.050, -0.190), (0.030, -0.145)], 8, True)
    c.polygon(q(head), fill=tint("water", 0.48), color="ink", width=width)
    c.spline(q([(0.110, 0.180), (0.175, 0.120), (0.225, 0.030), (0.235, -0.060), (0.205, -0.140), (0.150, -0.195)]), color="ink", width=width * 0.8)
    c.spline(q([(0.022, 0.040), (0.090, 0.040), (0.150, 0.080), (0.180, 0.115)]), color="ink", width=width * 0.6)
    c.spline(q([(0.030, -0.138), (0.052, -0.128), (0.078, -0.140), (0.092, -0.168)]), color="ink", width=width)
    c.polygon(q(oval(0.100, -0.015, 0.024)), fill="white", color="ink", width=width * 0.8)
    c.polygon(q(oval(0.100, -0.015, 0.011)), fill="ink", color="ink", width=0.3)
    fin(c, q, (0.392, -0.075), (0.392, -0.045), [(0.392, -0.075), (0.425, -0.092), (0.450, -0.068), (0.436, -0.042), (0.392, -0.045)], 4)


# ------------------------------------------------------------------------------------------------ small signs
def counters(c, x, y, heap, d, wide=4, fill=tint("accent", 0.35), gap=0.06):
    """Counters on steps above y: heap[k] counters on the step k + 1, in rows of `wide`; the steps are one gap apart."""
    r, base = d / 2, y
    for n in heap:
        rows = int(np.ceil(n / wide))
        for i in range(n):
            row = i // wide
            many = min(wide, n - row * wide)
            c.circle((x + (i % wide - (many - 1) / 2) * d, base + r + row * d), r * 0.92, fill=fill, color="ink", width=0.5, n=24)
        base += max(rows, 1) * d + gap
    return base
