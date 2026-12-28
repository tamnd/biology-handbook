"""Helpers shared by the figures of F12, Chapter 4, "What food becomes". One unit of a drawing is one inch on the page.

Each colour keeps its meaning through the chapter: blue is water, yellow is starch and sugar, green is fibre, red clay is protein,
brown is fat. The body is drawn from the front in its own box: y = 0 at the crotch, 1.0 at the shoulders, 1.52 at the crown.
"""

import numpy as np

from bhb.figlib.bio import shape as sh

CODE = "F12"


def tint(colour, k):
    """A hex colour with the share k of white."""
    return "#" + "".join(f"{round(int(colour[i:i + 2], 16) * (1 - k) + 255 * k):02X}" for i in (1, 3, 5))


BLUE, GOLD, GREEN, CLAY, BROWN, SLATE, WOOD = "#2493B8", "#E9B93A", "#1E6E46", "#B5654A", "#6B4A2F", "#6E8798", "#8A6A48"
WATER = tint(BLUE, 0.55)
STARCH = tint(GOLD, 0.15)
FIBRE = tint(GREEN, 0.25)
PROTEIN = tint(CLAY, 0.15)
FAT = tint(BROWN, 0.10)
SKIN = tint(CLAY, 0.90)
GUT = tint("#C4746A", 0.55)
GUT2 = tint("#C4746A", 0.25)
LIVER = tint("#8C4A3C", 0.30)
GRAIN = "#F6F0DF"
STEEL = tint(SLATE, 0.45)
AIR = tint(BLUE, 0.88)
BLOOD = tint("#B03A2E", 0.25)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def line(c, *pts, color="ink", width=1.3, **kw):
    c.spline([tuple(p) for p in pts], color=color, width=width, cap="round", **kw)


def lead(c, *pts):
    c.path(list(pts), color="ink", width=0.6)


def rect(c, x0, y0, x1, y1, fill, color=None, width=0.8):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width)


def oval(x, y, a, b=0.0, n=40):
    return sh.blob(a, b or a, rough=0, n=n) + np.array([x, y])


def put(x, y, s, angle=0.0, flip=False):
    return lambda pts: sh.place(np.asarray(pts, float), (x, y), angle, s, flip)


def closed(*pts, n=8):
    return sh.spline(list(pts), n, closed=True)


def curve(pts, n=80):
    """A smooth line through the points with n equal steps."""
    p = sh.spline(list(pts), 24)
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
    t = np.linspace(0, d[-1], n)
    return np.stack([np.interp(t, d, p[:, 0]), np.interp(t, d, p[:, 1])], axis=1)


def pipe(c, pts, wide, fill, edge=1.0):
    """A tube with an outline; `wide` is in points."""
    c.spline([tuple(p) for p in pts], color="ink", width=wide + 2 * edge, cap="round")
    c.spline([tuple(p) for p in pts], color=fill, width=wide, cap="round")


def beads(c, pts, r, fill=STARCH, width=0.8, cut=()):
    """Beads on a string. After each index in `cut` the string is open."""
    for i in range(len(pts) - 1):
        if i not in cut:
            c.path([tuple(pts[i]), tuple(pts[i + 1])], color="ink", width=1.1)
    for p in pts:
        c.circle(tuple(p), r, fill=fill, color="ink", width=width)


def scissors(c, x, y, s, angle=0.0, open_=22, k=1.0):
    """Scissors, about 1 long at s = 1, with the pin at (x, y) and the blades towards `angle`; `open_` is half the angle between the blades."""
    for m in (1, -1):
        q = put(x, y, s, angle + m * open_)
        c.polygon(q([(-0.06, 0.035), (0.05, 0.055), (0.55, 0.0), (0.05, -0.035), (-0.06, -0.035)]), fill=STEEL, color="ink", width=0.7 * k)
        g = put(x, y, s, angle + m * open_)
        c.path(g([(-0.05, 0), (-0.24, 0)]), color="ink", width=3.0 * k)
        c.polygon(g(oval(-0.34, 0, 0.12, 0.085, 24)), fill="white", color="ink", width=1.7 * k)
    c.circle((x, y), 0.028 * s, fill="ink", color=None)


# ------------------------------------------------------------------------------------------------ the body
TRUNK = [(-0.075, 1.16), (-0.085, 1.07), (-0.20, 1.015), (-0.335, 0.965), (-0.36, 0.86), (-0.295, 0.70), (-0.275, 0.50), (-0.30, 0.25), (-0.33, 0.05), (-0.325, -0.14)]


def body(c, q, fill=SKIN, arms=True, width=1.1, mouth=True):
    """The outline of a person from the front, cut at the thighs."""
    if arms:
        for m in (1, -1):
            c.polygon(q(sh.tube(sh.spline([(m * 0.30, 0.88), (m * 0.385, 0.72), (m * 0.45, 0.48), (m * 0.47, 0.22), (m * 0.47, 0.08)], 10), np.linspace(0.135, 0.085, 41))), fill=fill, color="ink", width=width)
    half = np.vstack([sh.spline(TRUNK, 8), sh.spline([(-0.02, -0.14), (-0.01, -0.04), (0.0, -0.015)], 6)])
    out = np.vstack([half, (half * [-1, 1])[::-1][1:]])
    c.polygon(q(out), fill=fill, color=None)
    c.path(q(half[:73]), color="ink", width=width)
    c.path(q((half * [-1, 1])[:73]), color="ink", width=width)
    c.path(q(np.vstack([half[73:], (half[73:] * [-1, 1])[::-1][1:]])), color="ink", width=width * 0.8)
    for m in (1, -1):
        c.polygon(q(oval(m * 0.165, 1.31, 0.03, 0.05, 20)), fill=fill, color="ink", width=width * 0.8)
    c.polygon(q(closed((0, 1.52), (0.12, 1.475), (0.165, 1.35), (0.145, 1.21), (0.07, 1.125), (0, 1.11), (-0.07, 1.125), (-0.145, 1.21), (-0.165, 1.35), (-0.12, 1.475))), fill=fill, color="ink", width=width)
    for m in (1, -1):
        c.polygon(q(oval(m * 0.062, 1.345, 0.013, 0.017, 14)), fill="ink", color=None)
    line(c, *q([(0.0, 1.335), (0.018, 1.285), (0.0, 1.275)]), width=0.8 * width)
    if mouth:
        c.polygon(q(closed((-0.055, 1.215), (0, 1.226), (0.055, 1.215), (0, 1.185))), fill=GUT2, color="ink", width=0.8 * width)


STOMACH = closed((0.025, 0.74), (0.09, 0.80), (0.18, 0.77), (0.215, 0.66), (0.18, 0.55), (0.08, 0.485), (-0.035, 0.475), (-0.055, 0.515), (0.03, 0.545), (0.075, 0.62), (0.05, 0.69))
LIVER_FORM = closed((-0.245, 0.62), (-0.225, 0.72), (-0.12, 0.775), (0.03, 0.765), (0.13, 0.735), (0.05, 0.68), (-0.06, 0.62), (-0.15, 0.555), (-0.235, 0.545))
PANCREAS = closed((-0.075, 0.445), (0.0, 0.462), (0.10, 0.470), (0.19, 0.500), (0.185, 0.475), (0.10, 0.438), (0.0, 0.420), (-0.06, 0.405))
FOOD_PIPE = [(0.0, 1.20), (0.004, 1.05), (0.0, 0.90), (0.035, 0.74)]
COLON = [(-0.185, 0.065), (-0.20, 0.17), (-0.20, 0.30), (-0.185, 0.375), (-0.09, 0.365), (0.02, 0.345), (0.11, 0.365), (0.195, 0.385), (0.215, 0.29), (0.21, 0.16), (0.17, 0.065), (0.09, 0.055), (0.03, 0.045), (0.005, -0.01)]
SMALL = [(-0.03, 0.495), (-0.085, 0.485), (-0.115, 0.44), (-0.10, 0.39), (-0.075, 0.33), (-0.05, 0.295), (0.02, 0.285), (0.10, 0.30), (0.125, 0.265), (0.08, 0.235), (0.0, 0.225), (-0.09, 0.245), (-0.125, 0.205), (-0.08, 0.175), (0.0, 0.17),
         (0.09, 0.185), (0.13, 0.15), (0.08, 0.115), (0.0, 0.11), (-0.07, 0.125), (-0.12, 0.10), (-0.165, 0.085)]


def gut(c, q, s, k=1.0):
    """The way of the food inside `body`, with the liver and the pancreas. s is the scale of q, for the widths of the tubes."""
    pt = 72.27 * s
    pipe(c, q(FOOD_PIPE), 0.034 * pt, GUT, 0.7 * k)
    c.polygon(q(PANCREAS), fill=STARCH, color="ink", width=0.8 * k)
    pipe(c, q(SMALL), 0.036 * pt, GUT, 0.7 * k)
    pipe(c, q(COLON), 0.058 * pt, GUT2, 0.8 * k)
    c.polygon(q(STOMACH), fill=GUT, color="ink", width=1.0 * k)
    c.polygon(q(LIVER_FORM), fill=LIVER, color="ink", width=0.9 * k)


# ------------------------------------------------------------------------------------------------ things on the table
def heap(c, x, y, a, b, key, n=60, size=0.05, fill=GRAIN, color=SLATE):
    """A heap of rice, 2a wide and b high, on the line y."""
    out = np.vstack([sh.spline([(x - a, y), (x - 0.72 * a, y + 0.62 * b), (x - 0.2 * a, y + b), (x + 0.32 * a, y + 0.92 * b), (x + 0.78 * a, y + 0.52 * b), (x + a, y)], 8)])
    c.polygon(out, fill=fill, color="ink", width=0.8)
    rs = sh.rng("heap", key)
    done = []
    for _ in range(4000):
        u, v = rs.uniform(-0.88, 0.88), rs.uniform(0.08, 0.86)
        if u * u + v * v > 0.74:
            continue
        p = np.array([x + a * u, y + b * v])
        if all(np.hypot(*(p - d)) > size * 1.05 for d in done):
            done.append(p)
            t = rs.uniform(0, np.pi)
            d = np.array([np.cos(t), np.sin(t)]) * size * 0.34
            c.path([tuple(p - d), tuple(p + d)], color=tint(color, 0.35), width=0.9)
        if len(done) >= n:
            break


def bowl(c, x, y, s, key=1, rice=True):
    """A bowl with rice from the side, s wide, with its foot at (x, y)."""
    if rice:
        heap(c, x, y + 0.46 * s, 0.45 * s, 0.24 * s, key, n=26, size=0.09 * s)
    q = put(x, y, s)
    c.polygon(q([(-0.16, 0.0), (0.16, 0.0), (0.15, 0.06), (-0.15, 0.06)]), fill=tint(SLATE, 0.35), color="ink", width=0.8)
    c.polygon(q(np.vstack([sh.spline([(-0.50, 0.48), (-0.44, 0.28), (-0.30, 0.12), (-0.14, 0.05)], 6), sh.spline([(0.14, 0.05), (0.30, 0.12), (0.44, 0.28), (0.50, 0.48)], 6)])), fill="white", color="ink", width=1.0)
    line(c, *q([(-0.465, 0.36), (-0.2, 0.335), (0.2, 0.335), (0.465, 0.36)]), color=tint(BLUE, 0.15), width=1.4)


FISH = closed((0.50, 0.0), (0.40, 0.075), (0.18, 0.15), (-0.08, 0.13), (-0.30, 0.045), (-0.50, 0.15), (-0.45, 0.0), (-0.50, -0.15), (-0.30, -0.045), (-0.08, -0.13), (0.18, -0.145), (0.40, -0.07))


def fish(c, q, k=1.0, fill=tint(SLATE, 0.35)):
    """A whole fish, one unit long, with its head at the right."""
    c.polygon(q(closed((0.12, 0.13), (0.0, 0.21), (-0.12, 0.10), n=6)), fill=fill, color="ink", width=0.7 * k)
    c.polygon(q(FISH), fill=fill, color="ink", width=1.0 * k)
    c.polygon(q(closed((0.44, -0.03), (0.18, -0.12), (-0.08, -0.105), (-0.28, -0.03), (0.0, -0.045), (0.24, -0.045), n=6)), fill=tint(SLATE, 0.78), color=None)
    line(c, *q([(0.27, 0.12), (0.22, 0.0), (0.27, -0.115)]), width=0.8 * k)
    c.polygon(q(oval(0.375, 0.025, 0.026)), fill="white", color="ink", width=0.7 * k)
    c.polygon(q(oval(0.375, 0.025, 0.011)), fill="ink", color=None)
    line(c, *q([(0.485, -0.015), (0.44, -0.02)]), width=0.8 * k)
    c.polygon(q(closed((0.14, 0.0), (0.02, 0.035), (0.0, -0.04), n=6)), fill=tint(SLATE, 0.55), color="ink", width=0.6 * k)


def leafy(c, x, y, s, angle, fill, width=0.7):
    """One boiled leaf with a pale stalk."""
    q = put(x, y, s, angle)
    c.polygon(q(closed((0.0, 0.03), (0.30, 0.17), (0.52, 0.25), (0.78, 0.20), (1.0, 0.02), (0.80, -0.20), (0.50, -0.22), (0.28, -0.15), (0.0, -0.03))), fill=fill, color="ink", width=width)
    c.path(q([(0.0, 0.0), (0.82, 0.0)]), color=tint(GREEN, 0.80), width=1.6)
    for u in (0.35, 0.55):
        for m in (1, -1):
            c.path(q([(u, 0), (u + 0.16, 0.12 * m)]), color=tint(GREEN, 0.75), width=0.6)


def arrow(c, x0, x1, y, wide, fill):
    """A fat arrow from left to right; `wide` is its breadth."""
    h = max(0.13, 0.62 * wide)
    c.polygon([(x0, y - wide / 2), (x1 - h, y - wide / 2), (x1 - h, y - wide / 2 - 0.07), (x1, y), (x1 - h, y + wide / 2 + 0.07), (x1 - h, y + wide / 2), (x0, y + wide / 2)], fill=fill, color="ink", width=0.8)


def microbe(c, x, y, s, angle, fill=tint(GREEN, 0.60)):
    """A rod with round ends, s long."""
    p = put(x, y, s, angle)([(-0.30, 0), (0.30, 0)])
    c.spline([tuple(v) for v in p], color="ink", width=0.42 * s * 72.27, cap="round")
    c.spline([tuple(v) for v in p], color=fill, width=0.42 * s * 72.27 - 1.5, cap="round")
