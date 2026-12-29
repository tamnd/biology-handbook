"""F7, Chapter 15, fig:f7-15-line-from-control. The same sample with a line from the control and with a line by eye."""

import numpy as np
from _f7_15 import CELL, CODE, GLOW, axes, card, head, inch, lines, say, steps  # noqa: F401
from bhb.figlib import figure, tint

rng = np.random.default_rng(10)
CONTROL = 10 * 10 ** rng.normal(0, 0.22, 2000)
SAMPLE = np.concatenate([10 * 10 ** rng.normal(0, 0.22, 1200), 45 * 10 ** rng.normal(0, 0.25, 800)])
RULE, EYE = 32, 22
COUNTS = {line: (int((CONTROL > line).sum()), int((SAMPLE > line).sum())) for line in (RULE, EYE)}
assert COUNTS == {32: (20, 591), 22: (104, 787)}, COUNTS


@figure(
    "f7-15-line-from-control",
    size=(5.33, 3.3),
    alt=(
        "Two histograms of green light, one above the other. Above the control without a gene for GFP, one peak at 10. Below the "
        "sample, a high peak at 10 with a broad shoulder to the right. A solid line at 32 leaves 1 percent of the control and 30 "
        "percent of the sample on its right. A dashed line at 22 leaves 5 percent and 39 percent."
    ))
def line(c):
    inch(c)
    edges = np.geomspace(1, 1000, 46)
    for y, data, fill, words, k in ((1.95, CONTROL, CELL, "control:|no gene for GFP", 0), (0.5, SAMPLE, tint("plastid", 0.6), "sample:|a weak GFP", 1)):
        a = axes(c, 0.35, y, 3.3, 1.12, (1, 1000), (0, 300), xt=(1, 10, 100, 1000), xlog=True, marks=bool(k))
        c.path(steps(a, data, edges), closed=True, fill=fill, color="ink", width=0.8)
        lines(c, a(220, 215), words, pos="center")
        c.segment(a(RULE, 0), a(RULE, 300), color="accent", width=1.4)
        c.segment(a(EYE, 0), a(EYE, 300), color="water", width=1.4, dash="dashed")
        for x, line_ in ((4.05, EYE), (4.85, RULE)):
            n = COUNTS[line_][k]
            color = "accent" if line_ == RULE else "water"
            head(c, x, y + 0.62, rf"{round(n / 20)}\,\%", color=color)
            say(c, x, y + 0.38, str(n), color=color)
    lines(c, (4.05, 3.02), "line|by eye", color="water")
    lines(c, (4.85, 3.02), "line from|control", color="accent")
    say(c, 2.0, 0.18, "green light of one cell (units)")
    c.text((0.18, 1.75), r"\rotatebox{90}{\strut number of cells}", box=(0.45, 2.4))
    say(c, 4.45, 0.18, "cells above the line")
