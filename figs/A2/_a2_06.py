"""Helpers shared by the figures of A2, Chapter 6, "Nerves and brain in outline". One unit of a drawing is one inch on the page. The accent colour is the way of the signal in every figure of the chapter."""

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh
from bhb.figlib.tikz import MAIN  # noqa: F401

CODE = "A2"
GREY = tint("ink", 0.42)
MID = tint("ink", 0.68)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
SHADE = tint("accent", 0.82)
SKIN = tint("membrane", 0.93)
BONE = tint("membrane", 0.80)
NERVE = tint("wall", 0.55)
MEAT = tint("energy", 0.74)
WOOD = tint("rna", 0.62)
GLOW = tint("rna", 0.80)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def line(c, *pts, color="ink", width=1.3, **kw):
    c.spline(list(pts), color=color, width=width, cap="round", **kw)


def lead(c, *pts):
    """A thin line from a label to its part."""
    c.path(list(pts), color="ink", width=0.6)


def oval(x, y, a, b=0.0, n=48):
    return sh.blob(a, b or a, rough=0, n=n) + np.array([x, y])


def closed(*pts, n=8):
    return sh.spline(np.array(pts, float), n, closed=True)


def tube(pts, wide, n=8):
    """The outline of a limb round a curve. wide is one width or one for each point."""
    p = sh.spline(np.array(pts, float), n)
    v = np.broadcast_to(np.asarray(wide, float), (len(pts),))
    return sh.tube(p, np.interp(np.linspace(0, len(pts) - 1, len(p)), np.arange(len(pts)), v))


def put(x, y, s=1.0, angle=0.0, mirror=False):
    """A function that puts points of a drawing with its own origin at (x, y) on the canvas."""
    return lambda *pts: sh.place(np.array(pts, float), (x, y), angle, s, mirror)


def hammer(c, x, y, s=1.0, angle=0.0):
    """A rubber hammer whose head touches the point (x, y) from the right."""
    q = put(x, y, s, angle)
    c.polygon(q((0.16, -0.022), (0.72, -0.045), (0.72, 0.045), (0.16, 0.022)), fill=GREY, color="ink", width=0.8)
    c.polygon(q((0.0, 0.0), (0.09, -0.12), (0.17, -0.12), (0.17, 0.12), (0.09, 0.12)), fill="ink", color="ink", width=0.8)


def flame(c, x, y, s=1.0, fill="accent"):
    q = put(x, y, s)
    parts = (((0.13, 0.27), (0.16, 0.15), (0.11, 0.04), (0.0, 0.0), (-0.11, 0.04), (-0.16, 0.14), (-0.14, 0.25)), ((-0.14, 0.25), (-0.09, 0.20), (-0.05, 0.28), (0.02, 0.42)), ((0.02, 0.42), (0.05, 0.30), (0.08, 0.21), (0.13, 0.27)))
    c.polygon(np.concatenate([sh.spline(q(*p), 8)[:-1] for p in parts]), fill=fill, color="ink", width=0.8)


def pan(c, x, y, s=1.0):
    """A pan from the side. (x, y) is the end of its handle, and the pan lies to the right."""
    q = put(x, y, s)
    c.polygon(q((0.0, -0.03), (0.52, -0.05), (0.52, 0.03), (0.0, 0.04)), fill=GREY, color="ink", width=0.8)
    c.polygon(sh.spline(q((0.50, 0.08), (0.55, -0.12), (0.64, -0.15), (1.06, -0.15), (1.15, -0.12), (1.20, 0.08)), 5), fill=MID, color="ink", width=1.0)


# a hand from the side with its fingers to the right and the thumb below or above; the wrist is at (0, 0)
def fist(c, x, y, s=1.0, angle=0.0, mirror=False, width=1.0):
    """A closed hand round a rod that goes through (0.30, 0.0) of its own drawing."""
    q = put(x, y, s, angle, mirror)
    c.polygon(sh.spline(q((-0.04, 0.10), (0.12, 0.15), (0.30, 0.17), (0.44, 0.12), (0.48, 0.0), (0.42, -0.13), (0.26, -0.17), (0.10, -0.13), (-0.04, -0.10)), 6, closed=True), fill=SKIN, color="ink", width=width)
    for v in (0.055, -0.02, -0.095):
        c.path(sh.spline(q((0.47 - abs(v + 0.02) * 0.5, v), (0.34, v + 0.012), (0.24, v)), 5), color="ink", width=0.7 * width)
    c.polygon(sh.spline(q((0.08, 0.13), (0.22, 0.19), (0.36, 0.17), (0.38, 0.10), (0.26, 0.09), (0.12, 0.05)), 6, closed=True), fill=SKIN, color="ink", width=0.8 * width)


def open_hand(c, x, y, s=1.0, angle=0.0, mirror=False, width=1.0):
    """A hand with spread fingers, the wrist at (0, 0) and the fingers to the right."""
    q = put(x, y, s, angle, mirror)
    for a, b, v in (((0.20, 0.10), (0.52, 0.20), 0.075), ((0.24, 0.04), (0.60, 0.07), 0.08), ((0.24, -0.03), (0.58, -0.06), 0.08), ((0.20, -0.09), (0.48, -0.17), 0.07), ((0.06, 0.10), (0.24, 0.32), 0.085)):
        c.polygon(tube(q(a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 0.01), b), v * s, 4), fill=SKIN, color="ink", width=width)
    c.polygon(sh.spline(q((-0.04, 0.09), (0.10, 0.13), (0.24, 0.12), (0.29, 0.0), (0.24, -0.12), (0.10, -0.13), (-0.04, -0.09)), 6, closed=True), fill=SKIN, color="none", width=0)
    c.path(sh.spline(q((-0.04, 0.09), (0.05, 0.11)), 4), color="ink", width=width)
    c.path(sh.spline(q((-0.04, -0.09), (0.10, -0.13), (0.20, -0.12)), 4), color="ink", width=width)


def cord(c, x, y, r, grey=GREY, roots=True, left=True):
    """A slice across the cord with its back to the top: a white rim, a grey butterfly, and on one side two roots that join. Returns the points of the way of a signal: the end of the joined nerve, the place where the back root enters, the motor cell and the place where the front root leaves."""
    m = -1 if left else 1
    q = lambda *p: np.array([(x + m * r * u, y + r * v) for u, v in p])     # noqa: E731
    if roots:
        for way in (((0.42, 0.72), (0.86, 0.98), (1.36, 0.72), (1.86, 0.10)), ((0.52, -0.66), (1.00, -0.72), (1.46, -0.36), (1.86, 0.10))):
            c.polygon(tube(q(*way), 0.24 * r), fill=NERVE, color="ink", width=0.8)
        c.polygon(tube(q((1.80, 0.10), (2.12, 0.02), (2.50, -0.06)), 0.40 * r), fill=NERVE, color="ink", width=0.8)
        c.polygon(oval(*q((1.12, 0.89))[0], 0.32 * r, 0.24 * r), fill=NERVE, color="ink", width=0.8)
    c.polygon(oval(x, y, 1.04 * r, 0.90 * r), fill="white", color="ink", width=1.0)
    wing = [(0.0, 0.14), (0.16, 0.18), (0.34, 0.50), (0.46, 0.72), (0.54, 0.66), (0.42, 0.24), (0.44, 0.0), (0.66, -0.24), (0.62, -0.56), (0.40, -0.62), (0.22, -0.36), (0.12, -0.16), (0.0, -0.12)]
    both = [(-u, v) for u, v in wing[::-1]][1:-1]
    c.polygon(sh.spline(q(*wing, *both), 5, closed=True), fill=grey, color="ink", width=0.7)
    c.path(q((0, 0.90), (0, 0.24)), color="ink", width=0.6)
    c.path(q((0, -0.90), (0, -0.24)), color="ink", width=0.9)
    return q((2.50, -0.06), (0.42, 0.72), (0.48, -0.42), (0.52, -0.66))


def hatch(c, pts, step=0.07, angle=45.0, color="ink", width=0.7):
    """Slanted lines inside a closed shape."""
    a = np.radians(angle)
    u, n = np.array([np.cos(a), np.sin(a)]), np.array([-np.sin(a), np.cos(a)])
    p = np.asarray(pts, float)
    s, t = p @ u, p @ n
    for h in np.arange(t.min() + step / 2, t.max(), step):
        s2, t2 = np.roll(s, -1), np.roll(t, -1)
        hit = (t > h) != (t2 > h)
        x = np.sort(s[hit] + (h - t[hit]) / (t2[hit] - t[hit]) * (s2[hit] - s[hit]))
        for x0, x1 in zip(x[::2], x[1::2]):
            c.segment(tuple(x0 * u + h * n), tuple(x1 * u + h * n), color=color, width=width)
