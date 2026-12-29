"""G2, Chapter 11, fig:g2-11-summary (summary.md). The same gene in two cells; a drawing, not to scale."""

import math

import numpy as np

from _g2_11 import GEN, REP, STRAND, beads, head, inch, lump, polymerase, reading, say, spool, wave
from bhb.figlib import BACK, MARK, figure, tint

W, H = 5.29, 3.4


@figure("g2-11-summary", size=(W, H),
        alt="Two rows, for two cells with the same gene. Top, a red cell precursor: the thread is open at the far switch and at the promoter, coloured factors sit at both places, the thread between them makes a "
            "loop, a full arrow leads into the gene and messages leave. Bottom, a skin cell: the same thread is wound on beads from end to end, and a dashed arrow stands at the gene.")
def summary(c):
    inch(c, W, H)
    for y0, y1 in ((1.34, H - 0.03), (0.03, 1.24)):
        c.rounded_rect(0.03, y0, W - 0.03, y1, 0.14, fill=tint("wall", 0.93), color="muted", width=0.9, layer=BACK)
    head(c, 0.14, H - 0.19, "red cell precursor", pos="right")
    head(c, 0.14, 1.08, "skin cell", pos="right")
    y = 1.98
    t = np.linspace(-0.42 * math.pi, 1.42 * math.pi, 70)[::-1]
    cx, cy, r = 2.02, 2.62, 0.52
    ring = np.stack([cx + 1.1 * r * np.cos(t), cy + r * np.sin(t)], axis=1)
    c.spline(np.vstack([[(0.16, y), (0.60, y), (1.30, y), (1.70, y + 0.03)], ring, [(2.34, y + 0.03), (2.70, y), (3.60, y), (5.10, y)]]), color=STRAND[0], width=1.8, layer=BACK)
    for a in np.linspace(222, -42, 13):
        u = math.radians(a)
        spool(c, cx + 1.1 * r * math.cos(u), cy + r * math.sin(u), 0.092, a - 90)
    for x in (0.30, 0.52, 0.74, 0.96, 4.70, 4.92):
        spool(c, x, y, 0.092)
    polymerase(c, 2.72, y + 0.02, 0.88)
    for x, dy, fam, key in ((1.38, 0.06, "series1", 1), (1.62, 0.11, "series2", 2), (1.86, 0.16, "series1", 3), (2.10, 0.15, "series2", 4), (2.33, 0.08, "series1", 6)):
        lump(c, x, y + dy, 0.125, fam, key=key, layer=MARK)
    for k in range(3):
        d = 0.21 * k
        wave(c, [(3.06, y + 0.20 + d), (3.50, y + 0.30 + d), (4.14, y + 0.34 + d)], waves=7)
    say(c, 4.62, y + 0.62, "messages", color="series3")
    for base, on in ((y, True), (0.62, False)):
        c.rounded_rect(1.26 if on else 0.92, base - 0.25, 1.72 if on else 1.40, base - 0.17, 0.01, fill=tint("series2", 0.45), color=REP, width=0.8)
        c.rounded_rect(2.86, base - 0.25, 4.30, base - 0.17, 0.01, fill=GEN, color="ink", width=0.8)
        reading(c, 2.86, 4.34, base - 0.34, on=on)
        say(c, 1.49 if on else 1.16, base - 0.42, "far switch")
        say(c, 4.62, base - 0.30, "gene")
    beads(c, [(0.20 + 0.196 * k, 0.62 + 0.014 * (-1) ** k) for k in range(26)], r=0.10)
