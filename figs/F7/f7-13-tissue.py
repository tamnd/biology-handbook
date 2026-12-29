"""F7, Chapter 13, fig:f7-13-tissue. A slice with both antibodies, with the second only, and what the pair cannot tell."""

import numpy as np
from _f7_13 import BROWN, CODE, SECOND, SHADE, antibody, blob, card, head, inch, lines, slab
from bhb.figlib import figure


@figure(
    "f7-13-tissue",
    size=(5.29, 2.75),
    alt=(
        "(a) both antibodies: a round slice with many small blue nuclei and three brown islands. (b) second only: the "
        "same slice with blue nuclei and no brown. (c) A close view with two proteins side by side, X in blue and a wrong "
        "protein in grey. On each sits a first antibody, on this a second one with an enzyme, and brown grains lie around both."
    ))
def tissue(c):
    inch(c)
    for x, name, brown in ((0.72, "(a)~both", True), (2.24, "(b)~second only", False)):
        slab(c, x, 0.98, 0.68, brown=brown)
        head(c, x, 1.88, name)
    head(c, 4.14, 1.88, "(c)~brown twice")
    card(c, 3.08, 0.22, 5.2, 1.7)
    rng = np.random.default_rng(4)
    for x, fill, seed in ((3.62, "series1", 2), (4.68, SHADE, 7)):
        blob(c, x - 0.08, 0.5, 0.13, fill, seed=seed)
        p = antibody(c, x + 0.04, 0.63, 0.4)
        a = p(0, 0.86)
        antibody(c, a[0] + 0.12, a[1] + 0.02, 0.36, turn=-22, color=SECOND, enzyme=True)
        for _ in range(16):
            u, v = rng.normal(0, 0.13), rng.normal(0, 0.09)
            c.circle((a[0] + 0.12 + u, min(a[1] + 0.42 + v, 1.62)), 0.026, fill=BROWN, color=None)
    lines(c, (3.6, 0.04), "X", color="series1")
    lines(c, (4.66, 0.04), "not X", color="series2")
