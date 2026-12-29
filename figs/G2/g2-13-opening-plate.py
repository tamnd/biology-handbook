"""G2, Chapter 13, fig:g2-13-opening-plate (index.md). A bottle of insulin and the bacterium that carries a gene for a chain of it."""

import math

import numpy as np

from _g2_13 import CELL, STRAND, inch, lead, ring, say, vial
from bhb.figlib import BACK, FILL, figure
from bhb.figlib.bio import shape as sh

W, H = 5.29, 2.75


@figure("g2-13-opening-plate", size=(W, H),
        alt="Left, a small glass bottle with a label that says insulin. Right, one long cell with rounded ends, drawn large. A tangled grey line fills its middle, its chromosome. Around it lie five small grey "
            "rings, the plasmids, and each ring has a short orange piece.")
def opening(c):
    inch(c, W, H)
    vial(c, 0.86, 0.42, 1.62, "insulin")
    x, y, long, wide = 3.50, 1.42, 3.4, 1.50
    c.path(sh.capsule(long, wide, 90) + np.array([x, y]), closed=True, fill=CELL, color="ink", width=1.4, layer=BACK)
    c.path(sh.capsule(long - 0.12, wide - 0.12, 90) + np.array([x, y]), closed=True, color="ink", width=0.6, layer=BACK)
    rs = sh.rng("chromosome", 5)
    t = np.linspace(0, 2 * math.pi, 420, endpoint=False)
    px, py = np.zeros_like(t), np.zeros_like(t)
    for k in range(3, 24):
        a = 1.0 / k ** 0.55
        px += a * rs.normal() * np.cos(k * t + rs.uniform(0, 6.28))
        py += a * rs.normal() * np.cos(k * t + rs.uniform(0, 6.28))
    line = np.stack([x + 0.62 * np.tanh(px / 1.5), y + 0.42 * np.tanh(py / 1.5)], axis=1)
    c.spline(line, closed=True, color=STRAND[0], width=0.9, layer=FILL)
    for k, (dx, dy) in enumerate(((-1.24, 0.12), (-0.88, -0.44), (0.92, -0.42), (1.28, 0.10), (0.86, 0.46))):
        s = 0.12 + 0.19 * k
        ring(c, x + dx, y + dy, 0.17, gene=(s, s + 0.20), color="series2", wide=1.3, gap=0.045, thick=3.6)
    say(c, 2.86, 0.36, "plasmid", pos="center")
    lead(c, (2.80, 0.47), (2.66, 0.80))
    say(c, 4.42, 0.36, "chromosome", pos="center")
    lead(c, (4.20, 0.47), (3.86, 1.08))
    say(c, 3.50, 2.50, "a cell of \\textit{E. coli}")
