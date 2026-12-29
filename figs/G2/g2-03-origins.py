"""G2, Chapter 3, fig:g2-03-origins. One origin and two forks copy the ring of E. coli; many origins copy a human
chromosome."""

import numpy as np
from _g2_03 import CODE, NEW, OLD, OLD2, arcs, head, inch, lead, lines, say  # noqa: F401
from bhb.figlib import figure

R = 0.62


def bubble(c, x0, x1, y, gap=0.11):
    """An opened stretch from x0 to x1 with its two new strands."""
    e = min(0.09, (x1 - x0) / 3)
    for s, col in ((1, OLD), (-1, OLD2)):
        c.path([(x0, y + 0.025 * s), (x0 + e, y + gap * s), (x1 - e, y + gap * s), (x1, y + 0.025 * s)], color=col, width=1.8)
        c.path([(x0 + e * 0.95, y + (gap - 0.055) * s), (x1 - e * 0.95, y + (gap - 0.055) * s)], color=NEW, width=1.8)


def line(c, y, x0, x1, holes):
    x = x0
    for a, b in [*holes, (x1, x1)]:
        for s, col in ((1, OLD), (-1, OLD2)):
            if a > x:
                c.path([(x, y + 0.025 * s), (a, y + 0.025 * s)], color=col, width=1.4)
        if b > a:
            bubble(c, a, b, y)
        x = b


@figure(
    "g2-03-origins",
    size=(5.3, 2.5),
    alt=(
        "Left: the ring of DNA of E. coli, open at the top, with two forks that move away from one origin in the two "
        "directions and will meet at the bottom. It has 4.64 million base pairs. Right: a stretch of a human chromosome "
        "at three times. First two short bubbles are open, later four bubbles of different sizes, and at the end the "
        "bubbles have met and the stretch is two double helices."
    ))
def origins(c):
    inch(c)
    x = 0.92
    for s, col in ((1, OLD), (-1, OLD2)):
        c.path(arcs(x, 0, R + 0.025 * s, 165, 375), color=col, width=1.8)
        c.path(np.vstack([arcs(x, 0, R + 0.025 * s, 15, 15.1), arcs(x, 0, R + 0.12 * s, 24, 156), arcs(x, 0, R + 0.025 * s, 164.9, 165)]), color=col, width=1.8)
        c.path(arcs(x, 0, R + 0.06 * s, 26, 154), color=NEW, width=1.8)
    c.segment((x, R + 0.17), (x, R + 0.27), width=1.0)
    say(c, x, R + 0.36, "origin")
    for a, b in ((8, -22), (172, 202)):
        c.path(arcs(x, 0, R + 0.2, a, b), color="ink", width=1.1, arrow="->")
    say(c, x, -R - 0.16, "forks meet")
    lines(c, (x, 0), "4.64 million|base pairs")
    head(c, 0.0, 1.28, "\\emph{E. coli}", pos="right", gap=0)
    head(c, 2.15, 1.28, "human chromosome", pos="right", gap=0)
    X0, X1 = 2.15, 5.15
    line(c, 0.62, X0, X1, [(2.62, 2.92), (4.05, 4.42)])
    line(c, 0.0, X0, X1, [(2.36, 3.18), (3.34, 3.62), (3.78, 4.69), (4.8, 5.02)])
    for s in (1, -1):
        c.path([(X0, -0.62 + 0.13 * s), (X1, -0.62 + 0.13 * s)], color=OLD if s > 0 else OLD2, width=1.8)
        c.path([(X0, -0.62 + 0.075 * s), (X1, -0.62 + 0.075 * s)], color=NEW, width=1.8)
    for y0 in (0.42, -0.2):
        c.arrow((3.65, y0), (3.65, y0 - 0.2), color="muted", width=1.2)
    say(c, 3.65, -0.98, "one origin in about 190,000 pairs")
