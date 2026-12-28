"""F3, Chapter 14, fig:f3-14-nad. The ring of NAD without the hydride, and with it."""

import numpy as np
from _f3_14 import nicotinamide
from _f3_kit import CODE, both, chem, dots, inch, lines, push  # noqa: F401
from bhb.figlib import figure


@figure("f3-14-nad", size=(4.49, 2.8),
        alt="A reaction drawn with a two-way arrow. On the left a flat six-membered ring with a nitrogen and a"
            " plus charge, labelled N A D plus, the oxidised form, with one ring carbon marked as poor in"
            " electrons and an incoming curved arrow carrying a hydride to that carbon. On the right the same"
            " ring, now with an H added at that carbon and no charge, labelled N A D H, the reduced form. The"
            " forward arrow is labelled takes a hydride, reduced and the back arrow gives it back, oxidised."
            " Below, a small note names the rest of the molecule, built from the vitamin niacin. A caption reads N"
            " A D plus takes a hydride onto one ring carbon to become N A D H, and gives it back the other way.")
def nad(c):
    inch(c)
    m = nicotinamide(c, (0.72, 0.1), b=0.32)
    c.label(m["C4"] + (-0.13, 0.1), r"\delta^{+}", pos="center", color="accent")
    q = np.array([0.32, 1.12])
    c.label(q + (0.03, 0), r"\mathrm{H}^{-}", pos="center", color="accent")
    dots(c, q + (0.0, -0.11), 270, "accent")
    push(c, q + (0.05, -0.14), m["C4"] + (0.0, 0.07), bend=0.12)
    c.text(q + (0.26, 0.02), "a hydride", pos="right", gap=0, color="accent")
    both(c, 1.83, 2.75, 0.1, "takes a hydride:|reduced", "gives it back:|oxidised")
    nicotinamide(c, (3.42, 0.1), full=True, b=0.32)
    for x, s, words in ((0.72, "NAD+", "the oxidised form"), (3.5, "NADH", "the reduced form")):
        chem(c, (x, -0.84), s)
        c.text((x, -1.02), words, pos="center", color="muted")
    lines(c, (2.2, -1.25), "R is the rest of the molecule;|the ring comes from the vitamin niacin", pos="below", gap=0, color="muted")
