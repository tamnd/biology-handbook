"""E4, Chapter 1, fig:e4-01-decay-curve (04-from-atoms-to-years.md). What becomes of 1,000 atoms of uranium-238."""

import numpy as np

from _e4_01 import CODE, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.4
LAMBDA = 1.55125e-10                    # for each year, Jaffey and others (1971)
X0, X1, Y0, Y1 = 0.62, 5.0, 0.62, 3.0


def at(t, n):
    """t in billions of years, n in atoms."""
    return X0 + (X1 - X0) * np.asarray(t) / 10, Y0 + (Y1 - Y0) * np.asarray(n) / 1000


@figure("e4-01-decay-curve", size=(W, H), aspect="equal",
        alt="Uranium-238 falls from 1,000 atoms and lead-206 rises as its mirror image over 10 billion years; they cross at one half-life, 500 atoms.")
def decay(c):
    c.view(0, W, 0, H)
    for n in range(200, 1001, 200):
        c.segment(at(0, n), at(10, n), color="light", width=0.4)
    c.segment((X0, Y0), (X1 + 0.1, Y0), color="ink", width=0.7)
    c.segment((X0, Y0), (X0, Y1 + 0.1), color="ink", width=0.7)
    for t in range(0, 11, 2):
        x, y = at(t, 0)
        c.tick((x, y), (0, -1), 3.5)
        say(c, float(x), Y0 - 0.15, str(t))
    for n in range(0, 1001, 200):
        x, y = at(0, n)
        c.tick((x, y), (-1, 0), 3.5)
        say(c, X0 - 0.07, float(y), "1,000" if n == 1000 else str(n), pos="left")
    say(c, (X0 + X1) / 2, 0.24, "billion years")
    say(c, X0 - 0.45, Y1 + 0.27, "atoms", pos="right")
    t = np.linspace(0, 10, 200)
    u = 1000 * np.exp(-LAMBDA * t * 1e9)
    c.path(np.stack(at(t, u), axis=1), color="series1", width=1.8)
    c.path(np.stack(at(t, 1000 - u), axis=1), color="series2", width=1.8, dash="dashed")
    # zircon 91500
    age = 1.0624
    left = 1000 * np.exp(-LAMBDA * age * 1e9)
    x, y = at(age, 0)
    c.segment((x, Y0), (x, Y1 + 0.02), color="ink", width=0.8)
    for n, col in ((left, "series1"), (1000 - left, "series2")):
        c.circle(at(age, n), 0.035, fill="white", color=col, width=1.4, n=30)
    say(c, float(x), Y1 + 0.13, "zircon 91500", pos="right")
    # one half-life
    half = np.log(2) / LAMBDA / 1e9
    hx, hy = at(half, 500)
    c.segment((hx, Y0), (hx, hy), color="muted", width=0.7, dash="dashed")
    c.circle((hx, hy), 0.035, fill="ink", color="ink", width=1.0, n=30)
    say(c, float(hx) + 0.08, Y0 + 0.24, "one half-life", pos="right")
    say(c, *map(float, at(7.75, 868)), "lead-206", color="series2")
    say(c, *map(float, at(8.55, 340)), "uranium-238", color="series1")
