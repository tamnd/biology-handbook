"""G2, Chapter 11, fig:g2-11-globin-loop (section 6), with mech:g2-11-globin-on. Three states of one piece of DNA; a drawing, not to scale."""

import math

import numpy as np

from _g2_11 import GEN, REP, STRAND, beads, inch, lump, polymerase, reading, say, spool, wave
from bhb.figlib import BACK, MARK, figure, tint

PANELS = 3
W, H = 5.18, 3.35
NAMES = ["packed", "opened", "looped"]


@figure("g2-11-globin-loop", size=(W, H), panels=PANELS, cols=3, share=False,
        alt="Three panels. a, a thread on many beads, with a gene box at the right and a dashed arrow. b, the beads are gone at two places; blue and orange proteins sit at the far region at the left and one at the "
            "promoter of the gene. c, the thread forms a large loop with beads, the proteins of both places touch each other, a plum polymerase stands at the gene and a full arrow leads into it, with a teal RNA "
            "wave.")
def loop(*panels):
    for k, c in enumerate(panels):
        inch(c, 1.70, 2.35)
        far, prom, end = ((0.14, 0.52), 1.02, 1.62) if k < 2 else ((0.16, 0.54), 0.86, 1.62)
        y = 1.05
        if k < 2:
            xs = [0.10 + 0.149 * j for j in range(11)]
            skip = () if k == 0 else (1, 2, 6)
            beads(c, [(x, y + 0.012 * (-1) ** j) for j, x in enumerate(xs)], r=0.082, skip=skip)
        else:
            t = np.linspace(-0.40 * math.pi, 1.40 * math.pi, 60)[::-1]
            ring = np.stack([0.70 + 0.45 * np.cos(t), 1.70 + 0.45 * np.sin(t)], axis=1)
            line = np.vstack([[(0.02, y), (0.18, y), (0.36, y), (0.50, y + 0.05)], ring, [(0.90, y + 0.05), (1.04, y), (1.30, y), (1.66, y)]])
            c.spline(line, color=STRAND[0], width=1.7, layer=BACK)
            for a in np.linspace(218, -38, 11):
                r = math.radians(a)
                spool(c, 0.70 + 0.45 * math.cos(r), 1.70 + 0.45 * math.sin(r), 0.082, a - 90)
            spool(c, 1.60, y, 0.082)
        if k == 1:
            lump(c, 0.25, y + 0.06, 0.085, "series1", key=1, layer=MARK)
            lump(c, 0.41, y + 0.07, 0.085, "series2", key=2, layer=MARK)
            lump(c, 0.99, y + 0.05, 0.085, "series1", key=6, layer=MARK)
        if k == 2:
            polymerase(c, 1.17, y + 0.01, 0.60)
            lump(c, 0.34, y + 0.06, 0.095, "series1", key=1, layer=MARK)
            lump(c, 0.52, y + 0.12, 0.105, "series2", key=2, layer=MARK)
            lump(c, 0.71, y + 0.14, 0.105, "series2", key=3, layer=MARK)
            lump(c, 0.88, y + 0.08, 0.095, "series1", key=6, layer=MARK)
            wave(c, [(1.24, y + 0.13), (1.36, y + 0.30), (1.46, y + 0.55), (1.60, y + 0.72)], waves=5)
        c.rounded_rect(far[0], 0.78, far[1], 0.86, 0.01, fill=tint("series2", 0.45), color=REP, width=0.8)
        c.rounded_rect(prom + 0.08, 0.78, end, 0.86, 0.01, fill=GEN, color="ink", width=0.8)
        say(c, 0.02 if k < 2 else 0.02, 0.63, "far region", pos="right", gap=0)
        reading(c, prom + 0.08, end + 0.02, 0.64, on=k == 2)
        say(c, (prom + 0.08 + end) / 2, 0.45, r"\textit{HBB}")
        c.caption = NAMES[k]
