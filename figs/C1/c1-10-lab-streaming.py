"""C1, Chapter 10, fig:lab-streaming (06-watch-it-yourself.md). A waterweed cell from above, its chloroplast discs
carried round a steady loop, and a chart of how far one disc travels against time: a straight line, because the disc is
carried at a steady speed in one direction. A random walk would bend over. The speed is simulated. Our own drawing and
chart. One unit of the cell drawing is roughly one micrometre."""

import numpy as np

from _c1_kit import lines, plot_in
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from _c1_10 import PLASTID


CODE = "C1"

SLOPE = 4.0      # the simulated disc speed, micrometres per second: the straight line reads 4 um/s


@figure("c1-10-lab-streaming", size=(4.4, 2.35), alt="Left: a waterweed cell seen from above, a ring of green chloroplast discs carried round a steady loop, up "
            "one side and down the other, with one disc marked in rust-red. Right: a chart of distance travelled "
            "against time. The marked disc gives a straight line through the origin with a slope of about 4 micrometres "
            "a second, labelled simulated. A faint dashed curve shows that a random walk would bend over.")
def lab_streaming(c):
    assert SLOPE == 4.0
    f = plot_in(c, 4.4, 2.35, (0, 5), (0, 22), "time (s)", "distance (µm)", left=2.0, right=0.2, xticks=[0, 1, 2, 3, 4, 5],
                yticks=[0, 5, 10, 15, 20])
    # The cell from above: a wall, and discs round the inside of it, carried round one loop.
    x0, x1, y0, y1 = 0.08, 1.4, 0.3, 1.82
    c.rounded_rect(x0, y0, x1, y1, 0.1, fill=tint(PLASTID, 0.93), color="wall", width=2.2)
    seen = [(x, y) for y in np.linspace(y0 + 0.36, y1 - 0.36, 5) for x in (x0 + 0.16, x1 - 0.16)]
    seen += [(x, y) for x in np.linspace(x0 + 0.3, x1 - 0.3, 4) for y in (y0 + 0.15, y1 - 0.15)]
    marked = (x1 - 0.16, y0 + 0.36 + (y1 - y0 - 0.72) / 2)
    for p in seen:
        mine = abs(p[0] - marked[0]) + abs(p[1] - marked[1]) < 0.01
        c.circle(p, 0.075, fill=tint("accent" if mine else PLASTID, 0.5), color="accent" if mine else PLASTID, width=0.9)
    a, b, m, n = x0 + 0.34, x1 - 0.34, y0 + 0.34, y1 - 0.34
    c.arrow((b, m + 0.1), (b, n - 0.1), color="ink", width=1.1)
    c.arrow((a, n - 0.1), (a, m + 0.1), color="ink", width=1.1)
    c.path(shape.spline(np.array([(b, n - 0.02), (b - 0.1, n + 0.03), (a + 0.12, n + 0.03)])), color="ink", width=1.1, arrow="->")
    c.path(shape.spline(np.array([(a, m + 0.02), (a + 0.1, m - 0.03), (b - 0.12, m - 0.03)])), color="ink", width=1.1, arrow="->")
    c.text(((a + b) / 2, marked[1]), "one disc", pos="center", color="accent")
    lines(c, ((x0 + x1) / 2, 0.24), "discs go round", pos="below", gap=0)
    # A random walk would bend over: its distance grows as the square root of the time.
    t = np.linspace(0.02, 5, 80)
    c.path(f.pts(t, 5.4 * np.sqrt(t)), color="muted", width=1.1, dash="dashed")
    c.path(f.pts([0, 5], [0, SLOPE * 5]), color="accent", width=1.6)
    c.text(f(3.95, 17.2), "about 4 µm/s", pos="left", color="accent", gap=1)
    c.text(f(5.0, 7.2), "a random walk", pos="left", color="mutedtext", gap=0)
