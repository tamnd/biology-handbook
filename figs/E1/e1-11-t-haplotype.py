"""E1, Chapter 11, fig:e1-11-t-haplotype (06-conflict-inside.md). The share of mice with one t copy over 30 generations,
from the count of ex:e1-11-t-count, and the share in wild mice from Ardlie and Silver (1998)."""

from _e1_11 import CODE, carriers, frame, path, sheet, w, words  # noqa: F401
from bhb.figlib import figure

WILD = 0.06


@figure("e1-11-t-haplotype", size=(w(0.95), 7.2 / 2.54), aspect="equal",
        alt="A graph of the share of mice that carry one t copy, from 0 to 1, against generation 0 to 30. A solid curve"
            " starts at 0.02, climbs in an S shape and bends into a level dashed line at two thirds. A thin dashed"
            " curve, marked fair draw, starts at 0.30 and falls. A dotted level line near 0.06 marks the share found in"
            " wild mice.")
def t_haplotype(c):
    up, fair = path(0.02, 30, 0.9), path(0.30, 12, 0.5)
    assert abs(carriers(2 / 3, 0.9) - 2 / 3) < 1e-9 and round(carriers(0.2, 0.9), 3) == 0.248
    assert round(carriers(0.6, 0.9), 3) == 0.616
    sheet(c, 12.75, 7.2)
    at = (0.9, 1.15, 12.3, 6.25)
    f = frame(c, (0, 30), (0, 1), at, [0, 5, 10, 15, 20, 25, 30], [0, 0.2, 0.4, 0.6, 0.8, 1], xname="generation",
              yname="share of mice that carry one t")
    c.segment(f(0, 2 / 3), f(30, 2 / 3), color="muted", width=1.0, dash="dashed")
    words(c, *f(0.4, 0.725), "two thirds", pos="right")
    c.segment(f(0, WILD), f(30, WILD), width=1.4, dash="dotted")
    words(c, *f(30, 0.12), "wild mice", pos="left")
    c.path([f(i, v) for i, v in enumerate(fair)], width=1.1, dash="dashed")
    words(c, *f(1.0, 0.335), "fair draw", pos="right")
    c.path([f(i, v) for i, v in enumerate(up)], color="accent", width=1.9)
    words(c, *f(13.6, 0.45), "nine of ten young get t", pos="right", color="accent")
