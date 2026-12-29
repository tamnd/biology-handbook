"""G2, Chapter 3, fig:g2-03-summary. The four results of the chapter in four cards."""

import numpy as np
from _g2_03 import CODE, NEW, OLD, OLD2, RNA, arcs, card, end, head, helix, inch, lines, pol, say, tipped  # noqa: F401
from bhb.figlib import BACK, figure

W, H = 2.52, 1.58


@figure(
    "g2-03-summary",
    size=(5.3, 3.45),
    alt=(
        "Four cards. Which model: one old helix gives two helices, each with one old and one new strand. Which end: a "
        "polymerase adds units at the 3 prime end of a strand on a template. At a fork: one new strand in one piece and "
        "one in pieces, each with an RNA start. How long: one origin and two forks for a ring, many origins for a long "
        "chromosome."
    ))
def summary(c):
    inch(c)
    cards = [(0, 0, "one old, one new"), (1, 0, "growth at the 3$^{\\prime}$ end"), (0, 1, "one strand in pieces"), (1, 1, "two forks per origin")]
    at = {}
    for i, (col, row, words) in enumerate(cards):
        x, y = col * (W + 0.14), -row * (H + 0.14)
        card(c, x, y, x + W, y + H)
        head(c, x + 0.12, y + H - 0.17, words, pos="right", gap=0)
        at[i] = (x, y)
    x, y = at[0]
    helix(c, x + 0.55, y + 0.65, 0.7, "o", "o", 0.12)
    helix(c, x + 1.85, y + 0.9, 0.7, "o", "n", 0.12)
    helix(c, x + 1.85, y + 0.42, 0.7, "n", "o", 0.12)
    c.arrow((x + 1.0, y + 0.72), (x + 1.4, y + 0.88), color="muted", width=1.2)
    c.arrow((x + 1.0, y + 0.58), (x + 1.4, y + 0.44), color="muted", width=1.2)
    x, y = at[1]
    c.path([(x + 0.3, y + 0.45), (x + 2.2, y + 0.45)], color=OLD, width=2.6)
    for u in np.arange(0.42, 1.4, 0.14):
        c.segment((x + u, y + 0.45), (x + u, y + 0.62), color="muted", width=0.7, layer=BACK)
    pol(c, x + 1.42, y + 0.56, 0.3, 0.27)
    tipped(c, [(x + 0.3, y + 0.62), (x + 1.45, y + 0.62)])
    end(c, (x + 0.3, y + 0.62), 5, pos="left")
    end(c, (x + 0.3, y + 0.45), 3, pos="left")
    end(c, (x + 2.2, y + 0.45), 5, pos="right")
    for k in range(3):
        c.circle((x + 1.75 + 0.1 * k, y + 1.08 - 0.05 * k), 0.045, fill="ink" if k else NEW, color="white", width=0.4)
    c.spline([(x + 1.7, y + 1.0), (x + 1.6, y + 0.9), (x + 1.57, y + 0.76)], width=0.9, arrow="->")
    x, y = at[2]
    yy = y + 0.65
    for s, col in ((1, OLD), (-1, OLD2)):
        c.path([(x + 0.2, yy + s * 0.32), (x + 1.55, yy + s * 0.32), (x + 1.85, yy + s * 0.055), (x + 2.35, yy + s * 0.055)], color=col, width=2.4)
    tipped(c, [(x + 0.2, yy - 0.2), (x + 1.58, yy - 0.2)])
    for a, b in ((1.52, 1.1), (1.0, 0.62), (0.54, 0.2)):
        c.path([(x + a, yy + 0.2), (x + a - 0.13, yy + 0.2)], color=RNA, width=3.0)
        tipped(c, [(x + a - 0.13, yy + 0.2), (x + b, yy + 0.2)])
    x, y = at[3]
    u, v, r = x + 0.6, y + 0.66, 0.36
    for s, col in ((1, OLD), (-1, OLD2)):
        c.path(arcs(u, v, r + 0.022 * s, 165, 375), color=col, width=1.6)
        c.path(np.vstack([arcs(u, v, r + 0.022 * s, 15, 15.1), arcs(u, v, r + 0.095 * s, 28, 152), arcs(u, v, r + 0.022 * s, 164.9, 165)]), color=col, width=1.6)
        c.path(arcs(u, v, r + 0.045 * s, 30, 150), color=NEW, width=1.6)
    for k, dy in enumerate((0.28, -0.1)):
        for s, col in ((1, OLD), (-1, OLD2)):
            c.path([(x + 1.2, v + dy + 0.022 * s), (x + 2.4, v + dy + 0.022 * s)], color=col, width=1.4, layer=BACK)
        for a, b in ((1.32, 1.52), (1.9, 2.18)) if k == 0 else ((1.24, 1.66), (1.78, 2.34)):
            c.polygon([(x + a, v + dy - 0.03), (x + b, v + dy - 0.03), (x + b, v + dy + 0.03), (x + a, v + dy + 0.03)], fill="white", color="white", width=0.3)
            for s, col in ((1, OLD), (-1, OLD2)):
                c.path([(x + a, v + dy + 0.022 * s), (x + a + 0.06, v + dy + 0.1 * s), (x + b - 0.06, v + dy + 0.1 * s), (x + b, v + dy + 0.022 * s)], color=col, width=1.4)
                c.path([(x + a + 0.06, v + dy + 0.05 * s), (x + b - 0.06, v + dy + 0.05 * s)], color=NEW, width=1.5)
