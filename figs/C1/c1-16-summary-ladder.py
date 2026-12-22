"""C1, Chapter 16, fig:summary-ladder. The chapter on one page: on the left, the ladder of potency with its two
arrows; on the right, the blood family, one slow stem cell feeding many fast mature cells; between them, the one
sentence that ties the book together. Schematic, not to scale."""

import numpy as np

from bhb.figlib import figure, tint

import _c1_16 as k

CODE = "C1"

RUNGS = (("totipotent", "accent"), ("pluripotent", k.STEM), ("multipotent", k.STEM), ("specialised", k.MATURE))


@figure("c1-16-summary-ladder", size=(5.0, 3.4), aspect="auto",
        alt="Two halves. On the left, a ladder of four rungs from totipotent at the top down to specialised at the "
            "bottom; a solid down arrow is labelled differentiation and a dashed up arrow is labelled reprogramming. "
            "On the right, one slow stem cell with a self-renewal loop fans out through arrows to many fast mature "
            "cells. A line between the halves reads: same DNA, different genes switched on.")
def summary_ladder(c):
    # Left: the ladder of potency.
    ys = np.linspace(2.2, -2.0, 4)
    for y, (name, col) in zip(ys, RUNGS, strict=True):
        c.rounded_rect(-4.3, y - 0.3, -2.3, y + 0.3, 0.1, color=col, width=1.0, fill=tint(col, 0.7))
        c.text((-3.3, y), name, pos="center")
    c.arrow((-4.65, 2.2), (-4.65, -2.0), color=k.INK, width=1.1)
    c.text((-4.8, 0.1), "differentiation", pos="left")
    c.arrow((-1.95, -2.0), (-1.95, 2.2), color="muted", width=0.9, dash="dashed")
    c.text((-1.8, 0.1), "reprogramming", pos="right", color="muted")

    # Right: the blood family, one slow stem feeding many fast cells.
    stem = (1.6, 0.0)
    c.circle(stem, 0.4, color=k.STEM, width=1.1, fill=tint(k.STEM, 0.6))
    k.loop_arrow(c, (stem[0], stem[1] + 0.55), 0.3)
    c.text((stem[0], stem[1] - 0.55), "one slow stem", pos="below", color="muted")
    tipy = np.linspace(2.0, -2.0, 5)
    for y in tipy:
        c.arrow((stem[0] + 0.45, 0.0), (3.7, y), color=k.COMMIT, width=0.8)
        c.circle((4.0, y), 0.22, color=k.MATURE, width=1.0, fill=tint(k.MATURE, 0.8))
    c.text((4.3, 2.0), "many fast cells", pos="right", color="muted")

    # Between the halves: the one sentence.
    c.text((0.0, -3.1), "same DNA, different genes switched on", pos="center", color="accent")
