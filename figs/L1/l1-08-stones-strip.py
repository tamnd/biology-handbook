"""L1, Chapter 8, fig:l1-08-stones-strip. Connell's experiment in six panels, with six small barnacles. Our own drawing."""

import numpy as np

from _l1_08 import CODE, SEA, STRONG, WEAK, ROCK, barnacle, sea, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.5
PW, PH = 1.74, 1.30
SMALL = [(0.13, 0.30), (0.24, 0.74), (0.38, 0.22), (0.63, 0.30), (0.76, 0.74), (0.90, 0.24)]

PANELS = 6


def spot(u, v):
    """A place on the top of the stone; u runs along the front, v to the back."""
    return 0.10 + 1.28 * u + 0.18 * v, 0.34 + 0.52 * v


def stone(c, water=False, screw=False, half=False):
    if water:
        c.polygon([(0, 0.62), (PW, 0.62), (PW, 1.0), (0, 1.0)], fill=SEA, color=None)
        sea(c, 0, PW, 1.0, high=0.015, waves=8, color="water", width=0.9)
    a, b, d, e = spot(0, 0), spot(1, 0), spot(1, 1), spot(0, 1)
    c.polygon([a, b, d, e], fill=ROCK, color="ink", width=0.9)
    c.polygon([a, b, (b[0], b[1] - 0.13), (a[0], a[1] - 0.13)], fill=tint("muted", 0.50), color="ink", width=0.9)
    c.polygon([b, d, (d[0], d[1] - 0.13), (b[0], b[1] - 0.13)], fill=tint("muted", 0.42), color="ink", width=0.9)
    if half:
        c.segment(spot(0.5, 0), spot(0.5, 1), color="ink", width=1.0, dash="dashed")
    if screw:
        x, y = spot(0.5, 0.5)
        c.polygon([(x + 0.075 * np.cos(t), y + 0.045 * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 7)[:-1]], fill=tint("ink", 0.25), color="ink", width=0.8)
        c.segment((x - 0.04, y), (x + 0.04, y), color="white", width=1.0)


def dots(c, lo, hi, n, key):
    g, got = sh.rng("young", key), []
    while len(got) < n:
        u, v = g.uniform(lo, hi), g.uniform(0.08, 0.94)
        x, y = spot(u, v)
        clear = all(abs(x - spot(*q)[0]) > 0.115 or not -0.05 < y - spot(*q)[1] < 0.10 for q in SMALL)
        if clear and np.hypot(x - spot(0.5, 0.5)[0], 1.5 * (y - spot(0.5, 0.5)[1])) > 0.13 and abs(u - 0.5) > 0.03 and all(np.hypot(x - a, y - b) > 0.065 for a, b in got):
            got.append((x, y))
    for q in got:
        c.circle(q, 0.021, fill="white", color="ink", width=0.5, n=14)


def cones(c, items):
    """Cones (u, v, size, fill, angle) from the back to the front."""
    for u, v, s, fill, angle in sorted(items, key=lambda t: -t[1]):
        barnacle(c, *spot(u, v), s, fill, angle=angle, width=0.7)


def halves(c):
    c.text((0.50, 1.15), "\\strut left as it is")
    c.text((1.32, 1.15), "\\strut cleared")


@figure("l1-08-stones-strip", size=(W, H), panels=6, cols=3, aspect="equal",
        alt="Six panels: a stone with six small grey barnacles high on the shore; the stone held by a screw low on the shore; white young that settle in spring; the right half cleared with a"
            " needle; in summer large white barnacles push the grey ones on the left half; a year later only the right half has grey ones.")
def stones_strip(*cs):
    names = ["high on the shore", "carried down", "young settle in spring", "a coin chooses a half", "in summer", "after one year"]
    for c, name in zip(cs, names, strict=True):
        c.view(0, PW, 0, PH)
        c.caption = name
    a, b, d, e, f, g = cs
    six = [(u, v, 0.18, WEAK, 0) for u, v in SMALL]
    stone(a)
    cones(a, six)
    a.text((PW / 2, 0.07), "\\strut grey: \\textit{Chthamalus}")
    stone(b, water=True, screw=True)
    cones(b, six)
    stone(d, water=True, screw=True)
    dots(d, 0.02, 0.98, 44, "c")
    cones(d, six)
    d.text((PW / 2, 0.07), "\\strut white: \\textit{Semibalanus}")
    stone(e, screw=True, half=True)
    dots(e, 0.02, 0.47, 22, "d")
    cones(e, six)
    halves(e)
    x, y = spot(0.79, 0.50)
    e.polygon([(x, y), (PW - 0.10, y + 0.085), (PW - 0.10, y + 0.115)], fill="ink", color="ink", width=0.5)
    e.segment((PW - 0.12, y + 0.10), (PW - 0.01, y + 0.13), color="membrane", width=4.0)
    stone(f, screw=True, half=True)
    cones(f, [(0.13, 0.30, 0.18, WEAK, 0), (0.27, 0.78, 0.18, WEAK, 24), (0.40, 0.12, 0.18, WEAK, 0),
              (0.09, 0.62, 0.27, STRONG, 0), (0.25, 0.26, 0.29, STRONG, 0), (0.41, 0.60, 0.25, STRONG, 0), (0.06, 0.06, 0.25, STRONG, 0)]
          + [(u, v, 0.19, WEAK, 0) for u, v in SMALL[3:]])
    halves(f)
    stone(g, screw=True, half=True)
    cones(g, [(0.10, 0.78, 0.33, STRONG, 0), (0.33, 0.80, 0.33, STRONG, 0), (0.07, 0.40, 0.34, STRONG, 0), (0.29, 0.44, 0.35, STRONG, 0), (0.10, 0.04, 0.35, STRONG, 0), (0.36, 0.08, 0.35, STRONG, 0)]
          + [(u, v, 0.25, WEAK, 0) for u, v in SMALL[3:]])
    halves(g)
