"""F12, Chapter 2, fig:f12-02-buchner (section 2). The yeast juice of 1897: how it was made, and what bubbled."""

import numpy as np

from _f12_02 import DARK, FAINT, GREY, MID, PALE, RIPE, closed, line, oval, put, say, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.42
XS = [0.68, 1.98, 3.30, 4.62]
FLASK = [("living yeast", "cane sugar", 13), ("yeast juice", "cane sugar", 13), ("filtered juice", "cane sugar", 6), ("yeast juice", "milk sugar", 0)]


def flask(c, x, y, bubbles, cells=False):
    half = [(0.09, 0.78), (0.09, 0.50), (0.40, 0.02), (0.36, -0.03), (0, -0.03)]
    out = np.array(half + [(-a, b) for a, b in half[::-1]][1:]) + [x, y]
    c.polygon(out, fill="white", color=None)
    c.polygon(np.array([(0.246, 0.26), (0.385, 0.03), (0.35, -0.015), (-0.35, -0.015), (-0.385, 0.03), (-0.246, 0.26)]) + [x, y], fill=FAINT, color=None)
    c.path(np.array([(-0.246, 0.26), (0.246, 0.26)]) + [x, y], color="ink", width=0.8)
    c.path(out, color="ink", width=1.2)
    c.path([(x - 0.12, y + 0.79), (x + 0.12, y + 0.79)], color="ink", width=1.6)
    if cells:
        for px, py in ((-0.24, 0.04), (-0.08, 0.05), (0.09, 0.03), (0.25, 0.05), (-0.16, 0.12), (0.17, 0.13)):
            c.polygon(oval(x + px, y + py, 0.045, 0.035, 20), fill=GREY, color="ink", width=0.6)
    for i in range(bubbles):
        v = 0.09 + 0.62 * (i + 0.5) / bubbles
        wide = float(np.interp(v, [0.0, 0.46, 0.8], [0.27, 0.045, 0.035]))
        c.circle((x + wide * np.sin(2.4 * i), y + v), 0.026 + 0.008 * (i % 2), fill="white", color="accent", width=1.1)


@figure("f12-02-buchner", size=(W, H), aspect="equal",
        alt="Four flasks in a row. Flask 1, living yeast and cane sugar: many bubbles. Flask 2, yeast juice and cane sugar: many bubbles. Flask 3, filtered juice "
            "and cane sugar: bubbles, later. Flask 4, yeast juice and milk sugar: no bubbles. Above the flasks are a bowl with a pestle, where yeast is ground "
            "with sand, and a press from which juice drips.")
def buchner(c):
    c.view(0, W, 0, H)
    # the bowl with a pestle
    x, y = 1.35, 2.42
    c.polygon(sh.tube([(x + 0.10, y + 0.34), (x + 0.42, y + 0.92)], [0.15, 0.09]), fill=PALE, color="ink", width=1.0)
    c.polygon([(x - 0.48, y + 0.42)] + list(sh.spline([(x - 0.48, y + 0.42), (x - 0.38, y + 0.12), (x - 0.18, y), (x + 0.18, y), (x + 0.38, y + 0.12), (x + 0.48, y + 0.42)], 8)),
              fill="white", color="ink", width=1.3)
    c.polygon([(x - 0.41, y + 0.24)] + list(sh.spline([(x - 0.41, y + 0.24), (x - 0.34, y + 0.11), (x - 0.16, y + 0.04), (x + 0.16, y + 0.04), (x + 0.34, y + 0.11), (x + 0.41, y + 0.24)], 8)),
              fill=MID, color=None)
    say(c, x, y - 0.17, "yeast ground with sand")
    c.arrow((2.15, y + 0.40), (2.78, y + 0.40), width=1.6)
    # the press
    x = 3.62
    for dx in (-0.42, 0.42):
        c.path([(x + dx, y + 0.02), (x + dx, y + 0.86)], color="ink", width=2.4)
    c.path([(x - 0.50, y + 0.86), (x + 0.50, y + 0.86)], color="ink", width=3.0)
    c.path([(x, y + 0.98), (x, y + 0.66)], color="ink", width=3.0)
    c.path([(x - 0.18, y + 0.97), (x + 0.18, y + 0.97)], color="ink", width=2.0)
    c.polygon([(x - 0.30, y + 0.58), (x + 0.30, y + 0.58), (x + 0.30, y + 0.68), (x - 0.30, y + 0.68)], fill=DARK, color="ink", width=0.8)
    c.polygon([(x - 0.28, y + 0.42), (x + 0.28, y + 0.42), (x + 0.28, y + 0.58), (x - 0.28, y + 0.58)], fill=MID, color="ink", width=0.8)
    c.path([(x - 0.50, y + 0.40), (x + 0.50, y + 0.40)], color="ink", width=2.4)
    for dx, dy in ((-0.06, 0.33), (0.07, 0.29)):
        c.polygon(closed((x + dx, y + dy + 0.04), (x + dx + 0.022, y + dy - 0.01), (x + dx, y + dy - 0.03), (x + dx - 0.022, y + dy - 0.01), n=5), fill=RIPE, color="ink", width=0.6)
    c.polygon([(x - 0.20, y + 0.20), (x - 0.17, y), (x + 0.17, y), (x + 0.20, y + 0.20)], fill="white", color=None)
    c.polygon([(x - 0.187, y + 0.11), (x - 0.17, y), (x + 0.17, y), (x + 0.187, y + 0.11)], fill=RIPE, color=None)
    c.path([(x - 0.20, y + 0.20), (x - 0.17, y), (x + 0.17, y), (x + 0.20, y + 0.20)], color="ink", width=1.0)
    say(c, x, y - 0.17, "pressed: clear juice")
    for i, (x, (what, sugar, n)) in enumerate(zip(XS, FLASK, strict=True)):
        flask(c, x, 0.98, n, cells=i == 0)
        say(c, x - 0.52, 1.60, str(i + 1))
        say(c, x, 0.74, what)
        say(c, x, 0.54, sugar)
        say(c, x, 0.22, ("bubbles", "bubbles", "bubbles, later", "no bubbles")[i], color="accent")
