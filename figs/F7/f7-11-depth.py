"""F7, Chapter 11, fig:f7-11-depth. (a) Thirty reads over one letter. (b) The share of the genome with no read against the depth.

(a) The starts of the reads are drawn by lot. (b) The line is exp(-c). The dots are the yeast reads, extract/depth.csv."""

import math

import numpy as np
from _f7_11 import BACK, CODE, head, inch, lines, say, table, tint  # noqa: F401
from bhb.figlib import figure


@figure(
    "f7-11-depth",
    size=(5.29, 3.5),
    alt=(
        "(a) Thirty grey bars, the reads, lie at different places under each other. All of them cross one marked column. In the "
        "column stand 29 dots and one cross. (b) The share with no read, in percent, against the depth from 0 to 5. A falling line "
        "goes through 37 at depth 1 and 14 at depth 2. Nine dots for the yeast reads fall more slowly and end at 22 at depth 2.1."
    ))
def depth(c):
    inch(c)
    head(c, 0, 3.42, "(a)~One letter, 30 reads", pos="right", gap=0)
    rng = np.random.default_rng(11)
    x = 1.05
    c.rounded_rect(x - 0.07, 0.3, x + 0.07, 3.2, 0.02, fill=tint("series2", 0.85), color="series2", width=0.8, layer=BACK)
    wrong = 17
    for k in range(30):
        y = 3.12 - 0.0945 * k
        a = x - rng.uniform(0.1, 0.95)
        for p, q in ((a, x - 0.055), (x + 0.055, a + 1.1)):
            c.segment((p, y), (max(q, p + 0.02), y), color="muted", width=2.0)
        if k == wrong:
            for s in (-1, 1):
                c.segment((x - 0.045, y - 0.045 * s), (x + 0.045, y + 0.045 * s), color="ink", width=1.8)
        else:
            c.circle((x, y), 0.026, fill="series1", color=None, n=24)
    say(c, 0, 0.08, "29 for A, 1 for C", pos="right", gap=0)
    x0, y0, wide, high = 3.05, 0.55, 2.05, 2.4
    head(c, 2.62, 3.42, "(b)~No read, \\%", pos="right", gap=0)
    c.polyline([(x0, y0 + high + 0.05), (x0, y0), (x0 + wide, y0)], color="ink", width=0.9)
    for v in (0, 50, 100):
        c.tick((x0, y0 + high * v / 100), (1, 0))
        say(c, x0 - 0.07, y0 + high * v / 100, str(v), pos="left", gap=0)
    for v in range(6):
        c.tick((x0 + wide * v / 5, y0), (0, 1))
        say(c, x0 + wide * v / 5, y0 - 0.15, str(v))
    t = np.linspace(0, 5, 60)
    c.polyline(np.stack([x0 + wide * t / 5, y0 + high * np.exp(-t)], axis=1), color="series1", width=2.0)
    for r in table("depth.csv"):
        c.circle((x0 + wide * float(r["depth"]) / 5, y0 + high * float(r["share_with_no_read"])), 0.04, fill="series2", color="white", width=0.4, n=36)
    lines(c, (x0 + wide * 0.45, y0 + high * 0.42), "yeast reads", pos="right", gap=0, color="series2")
    lines(c, (x0 + wide * 0.62, y0 + high * 0.13), r"$e^{-c}$", pos="right", gap=0, color="series1")
    say(c, x0 + wide / 2, 0.12, "depth $c$")
