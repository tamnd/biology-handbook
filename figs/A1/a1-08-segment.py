"""A1, Chapter 8, fig:a1-08-segment (section 1). Six rings of an earthworm opened from the side, and one ring cut across."""

import numpy as np

from _a1_08 import lead, say, w
from _layers import INNER, MIDDLE, OUTER, hollow, inner, legend, middle, oval, outer
from bhb.figlib import figure

W, H = w(1), 3.55
N, D, X0, Y = 6, 0.62, 0.40, 2.68


def box(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def coil(c, x, y, s, m=1):
    """A small coiled kidney."""
    t = np.linspace(0, 1, 40)
    p = np.stack([x + m * s * (0.9 * t - 0.45 + 0.16 * np.sin(5 * np.pi * t)), y + s * 0.42 * np.cos(4 * np.pi * t) * (1 - 0.3 * t)], axis=1)
    c.spline(p, color="ink", width=2.8)
    c.spline(p, color="series2", width=1.6)


@figure("a1-08-segment", size=(W, H), aspect="equal",
        alt="Panel a: a side view of six rings of an earthworm with the near wall removed. The body wall has a thin outer layer and a thicker middle layer. "
            "Five thin walls part six rooms. The gut runs through all rooms. Below it runs a nerve cord with one knot in each ring. Each ring has one small "
            "coiled kidney on this side and short bristles below. Panel b: the same worm cut across one ring, with outer layer, middle layer, white cavity, "
            "gut with an inner layer, two kidneys, the nerve cord below and four pairs of bristles.")
def segment(c):
    c.view(0, W, 0, H)
    say(c, 0.02, H - 0.12, "(a)", pos="right")
    x1 = X0 + N * D
    top, low = Y + 0.44, Y - 0.44
    for k in range(N):
        a = X0 + k * D
        for d in (0.24, 0.31):
            c.path([(a + d, low + 0.06), (a + d + 0.02, low - 0.10)], color="ink", width=1.1)
    c.polygon(box(X0, low, x1, top), fill="white", color=None)
    for m, y in ((1, top), (-1, low)):
        c.polygon(box(X0, y - m * 0.17, x1, y - m * 0.05), fill=MIDDLE, color="ink", width=0.5)
        c.stipple([(X0 + 0.05 + 0.075 * k, y - m * (0.085 if k % 2 else 0.135)) for k in range(int(N * D / 0.075))], 0.02, color="series2", layer=2)
        for k in range(N):
            a = X0 + k * D
            c.spline([(a, y - m * 0.05), (a + 0.02, y - m * 0.01), (a + 0.10, y), (a + D - 0.10, y), (a + D - 0.02, y - m * 0.01), (a + D, y - m * 0.05)], fill=OUTER, color="ink", width=0.7)
    for k in range(1, N):
        c.segment((X0 + k * D, low + 0.17), (X0 + k * D, top - 0.17), color="ink", width=1.3)
    gy = Y + 0.06
    c.polygon(box(X0 - 0.10, gy - 0.115, x1 + 0.10, gy + 0.115), fill=INNER, color="ink", width=0.6)
    for x in np.arange(X0 - 0.03, x1 + 0.08, 0.075):
        c.segment((x, gy - 0.115), (x, gy + 0.115), color="series3", width=0.5)
    c.polygon(box(X0 - 0.10, gy - 0.05, x1 + 0.10, gy + 0.05), fill="white", color="ink", width=0.8)
    ny = Y - 0.215
    c.polygon(box(X0 - 0.10, ny - 0.018, x1 + 0.10, ny + 0.018), fill=OUTER, color="ink", width=0.5)
    for k in range(N):
        a = X0 + k * D
        c.polygon(oval(a + 0.40, ny, 0.075, 0.042), fill=OUTER, color="ink", width=0.7)
        coil(c, a + 0.20, Y - 0.125, 0.17)
    say(c, x1 + 0.16, gy, "gut", pos="right")
    say(c, x1 + 0.16, ny, "nerve cord", pos="right")
    say(c, X0 + 2.5 * D, H - 0.12, "wall between two rings")
    lead(c, (X0 + 2 * D, H - 0.23), (X0 + 2 * D, top - 0.22))
    for x, y, words, u in ((X0 + 0.17, Y - 0.17, "kidney", 0.35), (X0 + 2 * D + 0.40, ny - 0.02, "knot of nerve cells", 1.95), (X0 + 4.45 * D, low - 0.09, "bristles", 3.45)):
        lead(c, (x, y), (x, 2.05))
        say(c, x, 1.94, words)
    # the cut across
    say(c, 0.02, 1.62, "(b)", pos="right")
    x, y, r = 1.86, 0.86, 0.74
    for a in (-128, -118, -62, -52, -22, -12, 192, 202):
        t = np.radians(a)
        d = np.array([np.cos(t), np.sin(t)])
        c.path([np.array([x, y]) + d * (r - 0.06), np.array([x, y]) + d * (r + 0.09)], color="ink", width=1.2)
    outer(c, oval(x, y, r))
    middle(c, oval(x, y, r - 0.045), holes=[oval(x, y, r - 0.20)])
    hollow(c, oval(x, y, r - 0.20), width=0.6)
    inner(c, oval(x, y + 0.10, 0.21), oval(x, y + 0.10, 0.12), cells=0.07)
    c.polygon(oval(x, y - 0.40, 0.09, 0.055), fill=OUTER, color="ink", width=0.8)
    coil(c, x - 0.32, y - 0.19, 0.24)
    coil(c, x + 0.32, y - 0.19, 0.24, m=-1)
    say(c, 0.96, 1.18, "gut", pos="left")
    lead(c, (0.98, 1.18), (x - 0.17, y + 0.12))
    say(c, 0.96, 0.67, "kidney", pos="left")
    lead(c, (0.98, 0.67), (x - 0.44, y - 0.19))
    say(c, 0.96, 0.16, "nerve cord", pos="left")
    lead(c, (0.98, 0.16), (x - 0.08, y - 0.41))
    say(c, 2.86, 0.16, "a pair of bristles", pos="right")
    lead(c, (2.84, 0.16), (x + 0.48, y - 0.70))
    for k, (kind, name) in enumerate((("outer", "outer layer"), ("middle", "middle layer"), ("inner", "inner layer"), ("cavity", "cavity"))):
        legend(c, 3.45, 1.50 - 0.27 * k, [(kind, name)])
