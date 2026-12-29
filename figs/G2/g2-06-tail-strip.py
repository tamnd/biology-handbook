"""G2, Chapter 6, fig:g2-06-tail-strip. How the tail is made: a signal, a cut, and bases A that no template sets."""

import numpy as np
from _g2_06 import BASE, CODE, DNA1, DNA2, FIVE, PLUM, RNA, THREE, blob, inch, letters  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 3
GREY = tint("muted", 0.55)
STEP = 0.165


@figure(
    "g2-06-tail-strip",
    size=(5.29, 3.4),
    alt=(
        "Three panels. Panel a: a plum polymerase on double blue DNA at the right, and an orange RNA that leaves it to the left. The RNA "
        "carries the letters A A U A A A, and behind them a dashed line marks the cut. Panel b: the RNA ends at the cut. A grey enzyme "
        "stands at its 3' end and has added four letters A; the polymerase runs on with the rest of the RNA. Panel c: the finished RNA has a "
        "cap at its 5' end, the signal, and a row of letters A at its 3' end."
    ))
def tail_strip(c):
    inch(c)
    for k, (y, words) in enumerate(((3.27, "the signal is copied, and the RNA is cut behind it"), (2.03, "an enzyme adds one A after another"), (0.79, "the finished end"))):
        c.text((0, y), r"\strut\textbf{(" + "abc"[k] + ")}~" + words, pos="right", gap=0)

    def dna(x, y):
        c.path([(1.6, y + 0.035), (5.25, y + 0.035)], color=DNA2, width=1.4)
        c.path([(1.6, y - 0.035), (5.25, y - 0.035)], color=DNA1, width=1.4)
        blob(c, x, y, 0.36, 0.25, fill=PLUM, seed=3)
        c.text((1.6, y), "DNA", pos="left", gap=3)

    def signal(x, y):
        letters(c, x, y + 0.015, "AAUAAA", STEP)

    # (a)
    y = 2.4
    dna(4.35, 2.87)
    c.spline([(0.3, y), (1.5, y), (3.0, y), (3.7, y + 0.03), (4.1, y + 0.2), (4.2, 2.72)], color=RNA, width=2.2)
    signal(1.35, y)
    c.circle((0.3, y), 0.1, fill="ink", color="ink")
    c.text((0.2, y), FIVE, pos="left", gap=2.5)
    c.path([(3.0, y - 0.18), (3.0, y + 0.2)], color="ink", width=1.1, dash="dashed")
    c.text((3.05, y - 0.15), "cut", pos="right", gap=1.5)
    c.text((4.75, 2.87), "polymerase", pos="below", gap=16)
    # (b)
    y = 1.16
    dna(4.75, 1.63)
    blob(c, 3.98, y + 0.06, 0.24, 0.2, fill=GREY, seed=5)
    c.path([(0.3, y), (3.0 + 4 * STEP + 0.05, y)], color=RNA, width=2.2)
    signal(1.35, y)
    letters(c, 3.1, y + 0.015, "AAAA", STEP)
    c.circle((0.3, y), 0.1, fill="ink", color="ink")
    c.text((0.2, y), FIVE, pos="left", gap=2.5)
    c.text((3.1 + 3.3 * STEP, y), THREE, pos="below", gap=3)
    c.text((4.2, y - 0.1), "enzyme", pos="right", gap=0)
    c.spline([(4.63, 1.48), (4.6, 1.36), (4.75, 1.3), (4.95, 1.32)], color=RNA, width=2.2)
    c.text((4.95, 1.32), FIVE, pos="right", gap=2.5)
    # (c)
    y = 0.3
    n = 10
    c.path([(0.3, y), (3.1 + n * STEP, y)], color=RNA, width=2.2)
    c.circle((0.3, y), 0.1, fill="ink", color="ink")
    signal(1.35, y)
    letters(c, 3.1, y + 0.015, "A" * n, STEP)
    c.text((0.2, y), FIVE, pos="left", gap=2.5)
    c.text((3.1 + n * STEP, y), THREE, pos="right", gap=2.5)
    c.text((0.3, y - 0.1), "cap", pos="below", gap=2)
    c.text((1.35 + 2.5 * STEP, y), "signal", pos="below", gap=6)
    c.text((3.1 + (n - 1) / 2 * STEP, y), "tail", pos="below", gap=6)
