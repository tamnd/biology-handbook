"""C1, Chapter 10, fig:lab-streaming (06-watch-it-yourself.md). A waterweed cell from above, its chloroplast discs
carried round a steady loop, and a chart of how far one disc travels against time: a straight line, because the disc is
carried at a steady speed in one direction. A random walk would bend over. The speed is simulated. Our own drawing and
chart. One unit of the cell drawing is roughly one micrometre."""

import numpy as np

from bhb.figlib import figure, tint
from bhb.figlib import physics as ph

from _c1_10 import PLASTID, MEMBRANE, smooth_arrow

CODE = "C1"

SLOPE = 4.0      # the simulated disc speed, micrometres per second: the straight line reads 4 um/s


def disc(c, p, accent=False):
    """A chloroplast disc seen from above."""
    color = "accent" if accent else PLASTID
    c.circle(p, 0.55, fill=tint("accent" if accent else PLASTID, 0.5), color=color, width=0.9)


def cell(c):
    """A waterweed cell from above: a ring of chloroplast discs carried round a steady loop."""
    c.rounded_rect(0.8, 1.2, 9.2, 9.8, 0.6, fill=tint(MEMBRANE, 0.12), color=MEMBRANE, width=1.3)
    xr_, xl = 7.4, 2.6
    ys = np.arange(3.0, 8.1, 1.25)
    # discs drifting up the right side and down the left side
    for y in ys:
        disc(c, (xr_, y))
    for y in ys:
        disc(c, (xl, y))
    for x in (4.1, 5.9):
        disc(c, (x, 8.9))
        disc(c, (x, 2.1))
    # the one tracked disc, in the accent, matched to the line of the chart
    disc(c, (xr_, 5.5), accent=True)
    c.text((xr_ + 0.6, 5.5), "one disc", pos="right", color="accent", size="footnotesize")
    # the steady loop: up the right, across the top, down the left, across the bottom
    smooth_arrow(c, (xr_, 3.2), (xr_, 7.9), color=PLASTID, width=1.3)
    smooth_arrow(c, (xl, 7.9), (xl, 3.2), color=PLASTID, width=1.3)
    c.path([(xr_, 8.9), (5.9, 9.4), (4.1, 9.4), (xl, 8.9)], color=PLASTID, width=1.3, arrow="->", smooth=True)
    c.path([(xl, 2.1), (4.1, 1.6), (5.9, 1.6), (xr_, 2.1)], color=PLASTID, width=1.3, arrow="->", smooth=True)
    c.text((5.0, 10.6), "discs carried round a loop", pos="above", color="ink")


@figure("c1-10-lab-streaming", size=(4.2, 2.31), aspect="auto",
        alt="Left: a waterweed cell seen from above, a ring of green chloroplast discs carried round a steady loop, up "
            "one side and down the other, with one disc marked in rust-red. Right: a chart of distance travelled "
            "against time. The marked disc gives a straight line through the origin with a slope of about 4 micrometres "
            "a second, labelled simulated. A faint dashed curve shows that a random walk would bend over.")
def lab_streaming(c):
    assert SLOPE == 4.0
    cell(c)
    f = ph.Frame(c, (0, 5), (0, 22), box=(11.8, 1.6, 19.4, 9.6))
    f.axes(r"\mathrm{time}\ (\mathrm{s})", r"\mathrm{distance}\ (\mu\mathrm{m})", "", "",
           xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 5, 10, 15, 20])
    # a random walk would bend over: its distance grows as the square root of time
    walk = lambda x: 20.0 * np.sqrt(x / 5.0)
    c.path(f.fn(walk, 0.02, 5), color="muted", width=1.0, dash="dashed")
    c.text(f(4.6, walk(4.6)), "a random walk", pos="above", color="mutedtext", size="footnotesize")
    c.text(f(4.6, walk(4.6) - 2.2), "bends over", pos="above", color="mutedtext", size="footnotesize")
    # the marked disc: a straight line through the origin, slope 4 um/s
    line = lambda x: SLOPE * x
    assert line(5) == 20.0
    c.path(f.fn(line, 0, 5), color="accent", width=1.6)
    c.text(f(3.3, 7.2), r"\mathrm{about}\ 4\ \mu\mathrm{m/s}", pos="right", color="accent", size="footnotesize", math=True)
    c.text(f(3.5, 5.2), "(simulated)", pos="right", color="accent", size="footnotesize")


