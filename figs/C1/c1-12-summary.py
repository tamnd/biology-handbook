"""C1, Chapter 12, fig:summary. The whole chapter on one page. Across the top, the four parts named in order. In the
middle, the cyclic AMP relay as a funnel that widens from one receptor to about a hundred million sugar molecules.
Below, a loop of off-switches returns the cell to rest. Along the bottom, five small icons for the other signals: a
bacterium, taste, the eye, insulin and nerve to muscle. A drawing of our own, not to scale.

Numbers: about 10^8, the rule of thumb of alberts2023."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from bhb.figlib import tint
from _c1_12 import CELL, GPROTEIN, MESSENGER, RECEPTOR, RESPONSE, SIGNAL, SKIN, bilayer, dot, pocket, ring, seven


CODE = "C1"



@figure("c1-12-summary", size=(5.05, 3.6),
        alt="One wide figure of a cell. Across the top, the four parts named in order: signal molecule, receptor,"
            " relay, response. In the middle, the cyclic AMP relay drawn as a widening funnel from one receptor to"
            " a hundred million sugar molecules. At the left, a dashed loop of off-switches leads back to the"
            " receptor. Along the bottom, five small icons for the other signals: bacterium, taste, eye, insulin,"
            " nerve-to-muscle.")
def summary(c):
    inches(c, 5.05, 3.6)
    y = 3.26
    for x, wide, words, col in ((0.68, 1.3, "signal molecule", SIGNAL), (2.05, 0.86, "receptor", RECEPTOR), (3.25, 1.0, "relay", "ink"), (4.45, 0.86, "response", RESPONSE)):
        c.rounded_rect(x - wide / 2, y - 0.17, x + wide / 2, y + 0.17, 0.07, color=col, width=1.2)
        c.text((x, y), words, pos="center", color=col)
    for a, b in ((1.33, 1.62), (2.48, 2.75), (3.75, 4.02)):
        c.arrow((a + 0.02, y), (b - 0.02, y), color="ink")
    m = 2.05
    ys = (2.62, 2.12, 1.77, 1.45)
    c.polygon([(m - 0.3, 2.9), (m + 0.3, 2.9), (m + 1.3, 1.3), (m - 1.3, 1.3)], fill=tint("ink", 0.95), color=None)
    bilayer(c, m - 0.62, m + 0.62, ys[0], 0.2, [(m - 0.2, m + 0.2)])
    seven(c, m, ys[0], high=0.4, step=0.052, wide=0.045, lit=True)
    dot(c, pocket(m, ys[0], 0.4), 0.048)
    for k in range(6):
        c.circle((m + (k - 2.5) * 0.19, ys[1]), 0.06, fill=tint(GPROTEIN, 0.45), color=GPROTEIN, width=0.8)
    for k in range(20):
        ring(c, (m + (k - 9.5) * 0.085, ys[2] + (0.045 if k % 2 else -0.045)), 0.03, 1.0)
    rs = shape.rng("summary flood")
    for row in range(3):
        for k in range(32 + row):
            c.circle((m + (k - (31 + row) / 2) * 0.072 + 0.02 * rs.rand(), ys[3] + 0.07 - 0.065 * row), 0.021, fill=tint(RESPONSE, 0.2), color=None)
    for v, words, col in ((ys[0], "one receptor", RECEPTOR), (ys[1], "G proteins", GPROTEIN), (ys[2], "cyclic AMP", MESSENGER), (ys[3], r"sugar molecules,\\about 100 million", RESPONSE)):
        lines(c, (3.42, v), words, pos="right", align="left", color=col, gap=0)
    c.path([(m - 0.5, 1.24), (m - 0.5, 1.08), (0.32, 1.08), (0.32, ys[0]), (m - 0.68, ys[0])], color="muted", dash="dashed", arrow="->")
    lines(c, (0.4, 1.95), r"off-\\switches", pos="right", align="left", color="muted", gap=0)
    # Five other signals, small.
    y = 0.58
    xs = [0.5 + 1.0 * k for k in range(5)]
    x = xs[0]
    c.polygon(shape.place(shape.capsule(0.4, 0.2, 60), (x + 0.05, y)), fill=CELL, color=SKIN, width=1.2)
    t = np.linspace(0, 1, 40)
    c.polyline(np.stack([x - 0.15 - 0.3 * t, y + 0.04 * np.sin(15 * t)], axis=1), color=RESPONSE, width=1.2)
    x = xs[1]
    c.polygon(shape.place(shape.blob(0.11, 0.2), (x, y - 0.02)), fill=CELL, color=SKIN, width=1.2)
    for u in (-0.05, 0, 0.05):
        c.segment((x + u, y + 0.17), (x + u, y + 0.24), color=SKIN, width=1.1)
    x = xs[2]
    u = np.linspace(-1, 1, 40)
    lid = np.vstack([np.stack([0.24 * u, 0.13 * (1 - u ** 2)], axis=1), np.stack([-0.24 * u, -0.12 * (1 - u ** 2)], axis=1)])
    c.polygon(lid + [x, y], fill="white", color="ink", width=1.1)
    c.circle((x, y), 0.09, fill=tint(MESSENGER, 0.5), color="ink", width=0.8)
    c.circle((x, y), 0.04, fill="ink", color=None)
    x = xs[3]
    c.polygon([(x - 0.17, y - 0.15), (x + 0.17, y - 0.15), (x + 0.17, y + 0.1), (x - 0.17, y + 0.1)], fill=CELL, color=SKIN, width=1.2)
    dot(c, (x, y + 0.2), 0.045)
    x = xs[4]
    for k in range(4):
        c.segment((x - 0.2, y - 0.16 + 0.055 * k), (x + 0.2, y - 0.16 + 0.055 * k), color=RESPONSE, width=1.4)
    c.polyline([(x - 0.3, y + 0.24), (x - 0.1, y + 0.2), (x - 0.02, y + 0.1)], color="dna", width=1.6)
    c.circle((x - 0.01, y + 0.08), 0.03, fill="dna", color=None)
    for x, words in zip(xs, ("bacterium", "taste", "eye", "insulin", r"nerve to\\muscle")):
        lines(c, (x, y - 0.24), words, pos="below", gap=0)
