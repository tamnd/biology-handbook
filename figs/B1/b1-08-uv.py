"""B1, Chapter 8, fig:b1-08-uv (section 4). Ultraviolet light joins two T, and the copying of DNA stops there."""

import numpy as np

from _b1_08 import FAINT, PALE, SHADE, oval, rod, say, w, wavy
from bhb.figlib import figure

PANELS = 4
W, H = w(1), 3.5
TOP = "GCATTGAC"
PAIR = {"A": "T", "T": "A", "G": "C", "C": "G"}
DX = 0.27
X0 = -0.945


def base(c, x, y, letter, special=False):
    c.rounded_rect(x - 0.095, y - 0.10, x + 0.095, y + 0.10, 0.03, fill=SHADE if special else "white", color="accent" if special else "ink", width=1.3 if special else 0.7)
    c.text((x, y), letter, size="footnotesize")


def thread(c, letters, y, side, skip=(), special=(), x0=X0, squeeze=0.0):
    n = len(letters)
    xs = [x0 + DX * k for k in range(n)]
    if squeeze:
        xs[3] += squeeze
        xs[4] -= squeeze
    c.segment((xs[0] - 0.12, y + side * 0.19), (xs[-1] + 0.12, y + side * 0.19), color="ink", width=2.2)
    for k, u in enumerate(letters):
        if k in skip:
            continue
        c.segment((xs[k], y + side * 0.10), (xs[k], y + side * 0.19), color="ink", width=1.0)
        base(c, xs[k], y, u, k in special)
    return xs


def bonds(c, xs, y0, y1, skip=()):
    for k, x in enumerate(xs):
        if k not in skip:
            c.path([(x, y0), (x, y1)], color="muted", width=0.9, dash="dotted")


@figure("b1-08-uv", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Four panels with a short piece of DNA. (a) Two threads with letters face each other, two T stand side by side in the upper one, and a wavy arrow meets them. (b) The two T are joined by two short bars and have let go of the lower thread. (c) A round copying machine has put new letters below the upper thread from the right and has stopped before the joined pair. (d) A cell with four marks on its DNA, and a crossed-out arrow to two daughter cells.")
def strip(a, b, d, e):
    for c in (a, b, d, e):
        c.view(-1.28, 1.28, -0.72, 0.72)
    low = [PAIR[u] for u in TOP]
    xs = thread(a, TOP, 0.05, 1, special=(3, 4))
    thread(a, low, -0.33, -1)
    bonds(a, xs, -0.05, -0.23)
    wavy(a, (0.55, 0.68), (0.06, 0.30), n=4)
    a.caption = "light meets two T"
    xs = thread(b, TOP, 0.05, 1, special=(3, 4), squeeze=0.018)
    thread(b, low, -0.33, -1)
    bonds(b, xs, -0.05, -0.23, skip=(3, 4))
    for v in (0.02, 0.08):
        b.segment((xs[3] + 0.095, v), (xs[4] - 0.095, v), color="accent", width=2.0)
    b.caption = "two new bonds: a dimer"
    xs = thread(d, TOP, 0.12, 1, skip=(5,), special=(3, 4), squeeze=0.018)
    d.polygon(oval(xs[5] + 0.02, -0.05, 0.155, 0.42), fill=FAINT, color="ink", width=1.0)
    d.segment((xs[5], 0.22), (xs[5], 0.31), color="ink", width=1.0)
    base(d, xs[5], 0.12, TOP[5])
    for k in (5, 6, 7):
        base(d, xs[k], -0.26, low[k])
        d.segment((xs[k], -0.36), (xs[k], -0.45), color="ink", width=1.0)
        d.path([(xs[k], 0.02), (xs[k], -0.16)], color="muted", width=0.9, dash="dotted")
    d.segment((xs[5] - 0.10, -0.45), (xs[7] + 0.12, -0.45), color="ink", width=2.2)
    for v in (0.09, 0.15):
        d.segment((xs[3] + 0.095, v), (xs[4] - 0.095, v), color="accent", width=2.0)
    say(d, -0.55, -0.28, "stop", color="accent")
    d.segment((-0.16, -0.12), (-0.16, -0.44), color="accent", width=2.6)
    d.caption = "the copying machine stops"
    # one cell with a tangle
    e.polygon(rod(-0.62, 0, 1.12, 0.58), fill=PALE, color="ink", width=1.2)
    t = np.linspace(0, 2 * np.pi, 220)
    p = np.stack([-0.62 + 0.36 * np.cos(t) + 0.06 * np.cos(7 * t), 0.13 * np.sin(2 * t) + 0.07 * np.sin(5 * t + 1)], 1)
    e.path(list(p), color="ink", width=0.9)
    for k in (15, 70, 128, 180):
        e.circle(tuple(p[k]), 0.036, fill="accent", color="ink", width=0.6)
    e.arrow((0.05, 0), (0.50, 0), color="ink", width=1.4)
    for s in (1, -1):
        e.segment((0.16, -0.13 * s), (0.36, 0.13 * s), color="accent", width=2.4)
    for v in (0.24, -0.24):
        e.polygon(rod(0.88, v, 0.62, 0.30), fill="white", color="muted", width=0.9)
    e.caption = "no daughters"
