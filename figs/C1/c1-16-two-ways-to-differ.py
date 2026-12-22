"""C1, Chapter 16, fig:two-ways-to-differ. Two ways that cells could come to differ: throw genes away, or switch them
on and off. Schematic, not to scale."""

import numpy as np

from bhb.figlib import figure, tint

import _c1_16 as k

CODE = "C1"

SKIN, MUSCLE = 0, 2       # which of the five genes is the skin gene and the muscle gene


def gene_row(c, cx, cy, states, bw=0.2, gap=0.08):
    """A row of genes centred on (cx, cy). states is a list of "plain", "off", "on" or None (a gene thrown away)."""
    n = len(states)
    span = n * bw + (n - 1) * gap
    x0 = cx - span / 2
    for i, s in enumerate(states):
        if s is None:
            continue
        k.gene_bar(c, x0 + i * (bw + gap), cy - 0.06, bw, 0.12, state=s)


def daughter(c, at, kept, present, name):
    """A skin or muscle cell: `kept` is the lit gene; `present` is the list of genes it still holds (others gone)."""
    k.cell(c, at, 0.92, kind=k.MATURE, seed=int(abs(at[0]) * 7) + 1, nucleus=False)
    states = ["off"] * 5
    states[kept] = "on"
    states = [states[i] if i in present else None for i in range(5)]
    gene_row(c, at[0], at[1], states)
    c.text((at[0], at[1] - 1.05), name, pos="below")


@figure("c1-16-two-ways-to-differ", size=(4.0, 2.5), aspect="auto",
        alt="Two columns from the same egg, which holds five genes. Left, throw away: a skin cell holds only the skin "
            "gene and a muscle cell holds only the muscle gene, the others gone. Right, switch on and off: a skin cell "
            "holds all five genes but only the skin gene is lit, and a muscle cell holds all five but only the muscle "
            "gene is lit. A mark shows the right column is the way the body uses.")
def two_ways_to_differ(c):
    c.segment((0, -1.6), (0, 4.2), color="light", width=0.6, dash="dashed")
    for X, head, accent in ((-3.3, "throw away", False), (3.3, "switch on and off", True)):
        col = "accent" if accent else "ink"
        c.text((X, 4.5), head, pos="above", color=col)
        if accent:
            k.tick(c, (X - 2.3, 4.6), s=0.4)
        k.egg(c, (X, 2.7), 0.95)
        gene_row(c, X, 2.5, ["plain"] * 5)
        c.text((X, 1.55), "egg", pos="below", color="muted")
        skin, muscle = (X - 1.25, -0.1), (X + 1.25, -0.1)
        k.diff_arrow(c, (X - 0.4, 1.8), (skin[0], skin[1] + 1.0))
        k.diff_arrow(c, (X + 0.4, 1.8), (muscle[0], muscle[1] + 1.0))
        present = [SKIN] if not accent else [0, 1, 2, 3, 4]
        daughter(c, skin, SKIN, present, "skin cell")
        present = [MUSCLE] if not accent else [0, 1, 2, 3, 4]
        daughter(c, muscle, MUSCLE, present, "muscle cell")
