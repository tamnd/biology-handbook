"""F3, Chapter 3, fig:f3-03-carboxyl-charge. Acetic acid and acetate, before and after the proton leaves."""

from _f3_03 import COOH
from _f3_kit import CODE, Mol, both, f, inch, lines, patch  # noqa: F401
from bhb.figlib import figure


@figure("f3-03-carboxyl-charge",
    size=(4.49, 1.7),
    alt="Two line structures side by side, each with the carboxyl group lit on a dark red patch. On the left,"
    " acetic acid, whose carboxyl ends in O H, labelled whole acid. A double arrow points right, marked"
    " loses a proton, with plus H plus written below it. On the right, acetate, whose carboxyl now ends in"
    " O with a minus charge, labelled charged form. A note says at the pH of the body almost every"
    " carboxyl group is the charged form.")
def carboxyl_charge(c):
    inch(c)
    m = Mol(c, (0.3, 0), "C1 0,0; C2 C1 30; O1 C2 90 =; O2:OH C2 -30", b=0.33, width=1.1)
    m.patch("C2 O1 O2", COOH)
    lines(c, (0.62, -0.38), "acetic acid|whole acid", pos="below", gap=0)
    both(c, 1.55, 2.7, 0.12, over="loses a proton", under=f"${f('+ H+')}$")
    m = Mol(c, (3.2, 0), "C1 0,0; C2 C1 30; O1 C2 90 =; O2:O- C2 -30", b=0.33, width=1.1)
    m.patch("C2 O1 O2", COOH)
    lines(c, (3.52, -0.38), "acetate|charged form", pos="below", gap=0)
    lines(
        c,
        (2.1, -0.85),
        "at the pH of the body almost every|carboxyl group is the charged form",
        pos="below",
        gap=0,
        color="muted",
    )
