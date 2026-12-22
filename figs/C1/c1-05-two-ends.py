"""C1, Chapter 5, fig:two-ends. One membrane lipid: a water-loving head and two water-fearing tails. Lengths in
nanometres."""

import numpy as np

from bhb.figlib import figure

from bhb.figlib import tint

from _c1_05 import CODE, HEAD, lipid  # noqa: F401

W = 3.7  # about 0.7 of the text block (0.7 x 5.3 in), the width of the figure block


@figure("c1-05-two-ends", size=(W, 2.9),
        alt="One membrane lipid. A round head on top, marked with a plus and a minus for its charge and labelled "
            "water-loving, carries two wavy tails below, labelled water-fearing. A bracket marks the whole as about "
            "two nanometres long.")
def two_ends(c):
    L = 2.0                                   # the lipid is about 2 nm from the head top to the tail tips
    g = lipid(c, (0, L), angle=-90, length=L, width=1.4, head_r=0.5, tail_len=1.0,
              head_fill=tint(HEAD, 0.6))
    head = g["head"]
    c.text((head[0], head[1] + 0.85), "water-loving", pos="above")
    # the charge of the phosphate head: the one key thing, in the accent
    c.label((head[0] - 0.26, head[1]), "+", pos="center", color="accent", math=False, size="large")
    c.label((head[0] + 0.26, head[1]), "-", pos="center", color="accent", math=False, size="large")
    c.text((0.75, 0.55), "water-fearing", pos="right")
    # the bracket marks the whole length, about 2 nm
    c.brace((-1.0, 0.0), (-1.0, L), r"\approx 2\ \mathrm{nm}")
    assert round(L, 1) == 2.0
