"""E4, Chapter 14, fig:e4-14-opening-plate (index.md). The limestone at Gubbio with the clay, a hammer for scale, and two views through a
lens. The beds, the clay (1 cm) and the hammer (30 cm) share one scale; the shells are drawn from descriptions of planktonic foraminifera."""

import numpy as np

from _e4_14 import CLAY, NEW, NEW2, OLD, OLD2, line, oval, put, say, shell, w
from bhb.figlib import figure, tint
from bhb.figlib.bio.ink import scale_bar

W, H = w(1), 3.5
CM = 0.047                       # inches on the page for one centimetre of rock
X0, X1, BASE = 0.1, 3.0, 0.2


def edge(x, y, k):
    return y + 0.012 * np.sin(2.1 * x + 1.7 * k) + 0.008 * np.sin(5.3 * x + k)


@figure("e4-14-opening-plate", size=(W, H), aspect="equal",
        alt="A wall of layered limestone, three thick beds below and three above a thin dark band of clay, one centimetre thick. A hammer leans on the wall. Two round pictures at the "
            "right show a lens view: above the clay a few tiny round shells, below the clay many large shells with several chambers.")
def opening_plate(c):
    c.view(0, W, 0, H)
    xs = np.linspace(X0, X1, 40)
    thick = [11, 9, 13, 1, 12, 10, 10]
    y = BASE
    for k, t in enumerate(thick):
        low = [(x, edge(x, y, k) if k else y) for x in xs]
        top_y = y + t * CM
        # both faces of the clay have the same waves, so it is 1 cm thick everywhere
        j = 3 if k == 3 else k + 1
        high = [(x, edge(x, top_y, j)) for x in xs]
        c.polygon(low + high[::-1], fill=CLAY if k == 3 else (OLD if k < 3 else NEW), color="ink", width=0.8 if k != 3 else 0.4)
        if k == 3:
            clay = y + 0.5 * CM
        y = top_y
    rng = np.random.default_rng(3)
    y = BASE
    for k, t in enumerate(thick):          # short cracks across a bed
        if k != 3:
            for x in np.sort(rng.uniform(X0 + 0.2, X1 - 0.15, 3)):
                a, b = y + 0.12 * t * CM, y + (0.45 + 0.3 * rng.random()) * t * CM
                line(c, (x, a), (x + 0.03, (a + b) / 2), (x - 0.01, b), color=OLD2 if k < 3 else NEW2, width=0.9)
        y += t * CM
    # the hammer, 30 cm long
    s, turn = 30 * CM, 9
    at = lambda p: put(p, 0.62, BASE + 0.0, s, turn)  # noqa: E731
    c.polygon(at([(-0.045, 0.0), (0.045, 0.0), (0.05, 0.42), (0.032, 0.5), (0.03, 0.9), (-0.03, 0.9), (-0.032, 0.5), (-0.05, 0.42)]), fill=tint("accent", 0.35), color="ink", width=0.8)
    c.polygon(at([(-0.27, 0.83), (-0.1, 0.89), (0.06, 0.9), (0.09, 0.88), (0.2, 0.88), (0.2, 1.0), (0.09, 1.0), (0.05, 0.98), (-0.09, 0.97)]), fill=tint("ink", 0.6), color="ink", width=0.8)
    scale_bar(c, (2.35, 0.07), 10 * CM, text="10 cm")
    # two lenses
    cx, r = 4.42, 0.55
    for cy, spot, fill in ((2.88, (2.75, 2.62), NEW), (1.05, (2.75, 1.1), OLD)):
        line(c, spot, (cx - r * 0.98, cy + (0.1 if cy > 2 else 0.0)), width=0.7)
        c.circle(spot, 0.05, fill="white", color="ink", width=0.8, n=24)
        c.circle((cx, cy), r, fill=fill, color="ink", width=1.4, n=80)
    for x, y0, rr, t in ((-0.25, 0.2, 0.05, 0), (0.18, 0.28, 0.045, 80), (0.3, -0.12, 0.05, 150), (-0.1, -0.28, 0.045, 30), (-0.33, -0.12, 0.04, 200)):
        shell(c, cx + x, 2.88 + y0, rr, t, n=4, width=0.5)
    for x, y0, rr, t in ((-0.24, 0.2, 0.22, 20), (0.2, 0.24, 0.2, 140), (0.28, -0.17, 0.2, 250), (-0.09, -0.26, 0.21, 300), (-0.36, -0.13, 0.12, 80), (0.03, 0.02, 0.1, 10)):
        shell(c, cx + x, 1.05 + y0, rr, t, n=6)
    say(c, cx, 2.17, "above: few, tiny shells")
    line(c, (3.02, clay), (3.28, clay), color="accent", width=1.2)
    say(c, 3.3, clay, "clay, 1 cm", pos="right", color="accent")
    say(c, cx, 0.34, "below: many large shells")
    _ = oval
