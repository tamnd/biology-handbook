"""A1, Chapter 2, fig:a1-02-embryo-layers (section 3). From a hollow ball to a body with two and with three layers, each cut through."""

import numpy as np

from _layers import INNER, MIDDLE, OUTER, dots, sheet
from _a1_02 import w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = w(1), 3.5
R, T = 0.56, 0.11


def arc(r, a0, a1, n=40):
    t = np.radians(np.linspace(a0, a1, n))
    return np.stack([r * np.cos(t), r * np.sin(t)], axis=1)


def closed(pts, n=160):
    return sh.resample(sh.spline(pts, 12, closed=True), n=n, closed=True)


def mirror(pts):
    """The points and their mirror images below the x axis, so that the whole runs once round."""
    p = np.asarray(pts, float)
    return np.vstack([p, (p[p[:, 1] > 0.001] * (1, -1))[::-1]])


def parts(c, loop, lips, wide=T):
    """A closed loop of cells in two colours. The inner layer runs once round from the first lip to the second."""
    p = np.asarray(loop, float)
    i, j = (int(np.argmin(np.hypot(*(p - q).T))) for q in lips)
    p, m = np.roll(p, -i, axis=0), (j - i) % len(p)
    nr = sh.normals(p, True) * wide / 2
    for run, fill in ((list(range(m, len(p))) + [0], OUTER), (list(range(m + 1)), INNER)):
        c.polygon(np.vstack([p[run] + nr[run], (p[run] - nr[run])[::-1]]), fill=fill, color="ink", width=0.6)
        for k in run[::4]:
            c.segment(p[k] + nr[k], p[k] - nr[k], color="ink", width=0.4)


@figure("a1-02-embryo-layers", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Four panels, each a cut through an early embryo, drawn as a ring of cells. Panel a: a hollow ball with one sheet of grey cells. Panel b: a "
            "part of the sheet on the right folds in. Panel c: two layers, an outer one in blue and an inner one in green, which forms a pocket "
            "with one opening. Panel d: a third layer in brown with dots lies between the two, and the inner layer is a tube with an opening at "
            "each end.")
def layers(a, b, d, e):
    plain = tint("muted", 0.72)
    for c in (a, b, d, e):
        c.view(-1.28, 1.28, -0.68, 0.68)
    sheet(a, arc(R, 0, 360, 73)[:-1], T, fill=plain, closed=True)
    a.text((0, 0), r"\strut hollow")
    a.caption = "a hollow ball"
    # a dent
    c = b
    sheet(c, closed(mirror(np.vstack([[(0.16, 0.0), (0.20, 0.13), (0.30, 0.20), (0.41, 0.21), (0.475, 0.27), (0.44, 0.355)], arc(R, 48, 172, 9)]))), T, fill=plain, closed=True)
    c.arrow((0.98, 0), (0.40, 0), width=1.2)
    c.caption = "one side folds in"
    # two layers
    c = d
    loop = closed(mirror(np.vstack([[(-0.36, 0.0), (-0.31, 0.15), (-0.18, 0.23), (0.05, 0.24), (0.28, 0.20), (0.41, 0.17), (0.50, 0.21), (0.485, 0.31)], arc(R, 42, 172, 9)])))
    parts(c, loop, [(0.50, -0.21), (0.50, 0.21)])
    c.text((-0.03, 0), r"\strut gut")
    c.path([(0.44, 0.0), (0.78, 0.0)], color="ink", width=0.6)
    c.text((0.79, 0), r"\strut mouth", pos="right")
    c.caption = "two layers"
    # three layers
    c = e
    for sg in (1, -1):
        half = [(0.0, 0.15), (0.4, 0.15), (0.72, 0.15), (0.89, 0.15), (0.98, 0.18), (1.01, 0.245), (0.97, 0.31), (0.84, 0.385), (0.48, 0.51), (0.0, 0.56)]
        p = np.array(half)
        loop = closed(np.vstack([p, (p[1:-1] * (-1, 1))[::-1]]) * (1, sg), 200)
        c.polygon(loop, fill=MIDDLE, color=None)
        c.stipple([q for q in dots(loop, step=0.085, margin=0.0, seed="embryo") if min(np.hypot(*(loop - q).T)) > T / 2 + 0.02], 0.022, color="series2", layer=2)
        parts(c, loop, [(-1.01, sg * 0.235), (1.01, sg * 0.235)])
    c.text((0, 0), r"\strut gut")
    c.caption = "three layers"
