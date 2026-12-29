"""G2, Chapter 10, fig:g2-10-summary (summary.md). The switch, the number and the virus."""

import numpy as np

from _g2_10 import REP, cro, dna, dot, gene, head, inch, reading, repressor, say
from bhb.figlib import BACK, figure, tint

W, H = 5.29, 2.75
GEN = tint("wall", 0.72)


@figure("g2-10-summary", size=(W, H),
        alt="Three panels. The switch: a repressor on an operator in front of the genes Z, Y, A, with an arrow from an inducer that lifts it. The number: a rising curve that levels "
            "off at s over k. The virus, twice: at peace, repressors sit on the operators 1 and 2 and a full arrow leads left into cI. At the outbreak, Cro sits on 3 and a full arrow leads right into cro.")
def summary(c):
    inch(c, W, H)
    boxes = [(0.02, 1.44, 3.10, H - 0.02, "The switch"), (3.22, 1.44, W - 0.02, H - 0.02, "The number"), (0.02, 0.02, W - 0.02, 1.32, "The virus")]
    for x0, y0, x1, y1, words in boxes:
        c.rounded_rect(x0, y0, x1, y1, 0.08, fill="white", color="muted", width=0.8, layer=BACK)
        head(c, x0 + 0.10, y1 - 0.15, words, pos="right")
    y = 1.78
    dna(c, 0.24, 2.90, y)
    gene(c, 0.42, 0.76, y, "O", fill=tint("series2", 0.72), color=REP)
    for a, b, w in ((0.98, 1.70, "Z"), (1.78, 2.24, "Y"), (2.32, 2.70, "A")):
        gene(c, a, b, y, w, fill=GEN)
    repressor(c, 0.59, y + 0.12, 1.2)
    reading(c, 0.98, 2.74, y - 0.22, on=False)
    for q in ((1.40, 2.24), (1.52, 2.32), (1.50, 2.16)):
        dot(c, *q)
    c.arrow((1.32, 2.24), (0.92, 2.20), color="series1", width=1.0)
    say(c, 1.64, 2.24, "inducer", pos="right", gap=0)
    x0, y0 = 3.66, 1.62
    c.arrow((x0, y0), (x0 + 1.46, y0), width=0.8)
    c.arrow((x0, y0), (x0, y0 + 0.80), width=0.8)
    t = np.linspace(0, 1, 50)
    c.path(np.stack([x0 + 1.34 * t, y0 + 0.58 * (1 - np.exp(-4.6 * t))], axis=1), color="series3", width=1.8)
    c.segment((x0, y0 + 0.585), (x0 + 1.38, y0 + 0.585), color="muted", width=0.7, dash="dashed")
    c.label((x0 - 0.03, y0 + 0.585), "s/k", pos="left", gap=1)
    y = 0.42
    for x, calm in ((0.24, True), (2.86, False)):
        dna(c, x, x + 2.18, y)
        gene(c, x + 0.08, x + 0.60, y, "cI", fill=GEN)
        gene(c, x + 1.62, x + 2.10, y, "cro", fill=GEN)
        for w, d in (("3", 0.83), ("2", 1.13), ("1", 1.43)):
            gene(c, x + d - 0.13, x + d + 0.13, y, w, fill=tint("series2", 0.72), color=REP, italic=False)
            if calm and w != "3":
                repressor(c, x + d, y + 0.12, 0.78)
            if not calm and w == "3":
                cro(c, x + d, y + 0.11, 1.0)
        reading(c, x + 0.74, x + 0.12, y - 0.25, on=calm)
        reading(c, x + 1.52, x + 2.10, y - 0.25, on=not calm)
        say(c, x + (0.40 if calm else 1.88), y + 0.32, "peace" if calm else "outbreak")
