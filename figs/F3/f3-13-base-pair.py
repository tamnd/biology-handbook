"""F3, Chapter 13, fig:f3-13-base-pair. Adenine with thymine by two hydrogen bonds, guanine with cytosine by three."""

import numpy as np
from _f3_13 import base, bond_h, pentagon_places
from _f3_kit import CODE, both, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-13-base-pair", size=(5.02, 3.6),
        alt="Two base pairs drawn one above the other, each a wide purine on the left joined to a narrow"
            " pyrimidine on the right by dashed lines for the hydrogen bonds. The top pair is adenine joined to"
            " thymine by two dashed lines, labelled two hydrogen bonds. The bottom pair is guanine joined to"
            " cytosine by three dashed lines, labelled three hydrogen bonds. A double-headed arrow between the two"
            " pairs, marked the same width from sugar to sugar, shows that both span the same width across the"
            " helix. A caption reads each pair sets a wide purine against a narrow pyrimidine.")
def base_pair(c):
    inch(c)
    b = 0.29
    gap = 2.07
    X = 1.9
    for y, p, q, words, links in ((0.85, "A", "T", "two|hydrogen|bonds", (("H61", "O4"), ("N1", "H3"))), (-0.93, "G", "C", "three|hydrogen|bonds", (("O6", "H41"), ("H1", "N3"), ("H21", "O2")))):
        u = base(c, (X, y), p, b, tail="", far=1.0)
        v = base(c, (X + (2 + gap) * b, y), q, b, tail="", far=1.0)
        for i, j in links:
            bond_h(c, u[i], v[j])
        lines(c, (4.15, y), words, pos="center", color="accent")
        c.text(np.array([X, y]) + b * pentagon_places()[3], p, pos="center", color="muted")
        c.text((X + (2 + gap) * b, y), q, pos="center", color="muted")
        ends = u["C9"][0], v["C9"][0]
    y = 0.0
    c.arrow((ends[0], y), (ends[1], y), both=True, color="muted", width=1.0)
    for x in ends:
        c.segment((x, y - 0.1), (x, y + 0.1), color="muted", width=1.0)
    c.text((sum(ends) / 2 - 0.1, y + 0.13), "the same width from sugar to sugar", pos="center", color="muted")
    c.text((2.35, -1.8), "each pair sets a wide purine against a narrow pyrimidine", pos="center", color="muted")
