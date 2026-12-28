"""F3, Chapter 8, fig:f3-08-sam-targets. SAM gives its methyl group to a base of DNA, to a protein and to a small
molecule."""

import math

import numpy as np
from _f3_08 import CYTOSINE, CYTOSINE_BONDS, sam
from _f3_kit import CODE, Mol, Part, card, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-08-sam-targets",
    size=(5.29, 3.5),
    alt="On the left SAM, with a red methyl group on a plus-charged sulfur and two boxes for the adenosyl"
    " group and the methionine chain. Three arrows lead out from the methyl group to three targets. The"
    " top arrow points to the base cytosine of DNA, with a methyl now on its ring. The middle arrow points"
    " to a protein chain with a lysine side chain, whose nitrogen now carries a methyl. The bottom arrow"
    " points to a small molecule, noradrenaline, which becomes adrenaline after a methyl joins its"
    " nitrogen. Below SAM a box reads SAH, neutral, is left behind. A note reads one carrier, one move,"
    " three families of target.")
def sam_targets(c):
    inch(c)
    m = sam(c, (0.85, 0.15), b=0.3)
    c.text((0.45, 0.98), "SAM", pos="center")
    start = m["C"] + (0.24, 0)
    ys = (1.08, 0.08, -0.95)
    for y, _bend in zip(ys, (0.05, 0, -0.05), strict=True):
        c.arrow(start + (0.0, 0.1 * np.sign(y - 0.1) if abs(y) > 0.2 else 0), (2.3, y), color="accent", width=1.1)
    Mol(c, (2.85, ys[0]), CYTOSINE + "; M:CH3 C5 30; R:DNA N1 270", CYTOSINE_BONDS, b=0.23, hi="M C5-M")
    lines(c, (3.95, ys[0]), "a base of DNA:|a mark on a gene", pos="right", align="left", gap=0)
    p = Part(c, (2.5, ys[1]))
    xs = np.linspace(-0.32, 0.32, 40)
    p.curve([(0.03 * math.sin(x * 25), x) for x in xs], color="protein", width=3)
    k = Mol(
        c,
        (2.5, ys[1]),
        "C1 0,0; C2 C1 30; C3 C2 -30; C4 C3 30; C5 C4 -30; N:NH2 C5 30; M:CH3 N -30",
        b=0.23,
        hi="M N-M",
        side={"N": "above"},
    )
    c.label(k["N"], "+", pos="below", gap=2.5)
    lines(c, (3.95, ys[1]), "a lysine side chain:|tunes the protein", pos="right", align="left", gap=0)
    a = Mol(
        c,
        (2.45, ys[2] - 0.02),
        "M:CH3 0,0; N:NH2 M -30 - 1.6; C1 N 30; C2 C1 -30; O:OH C2 -90 >; C3 C2 30; C4 C3 90 =; C5 C4 30; C6 C5 -30 =; "
        "C7 C6 -90; C8 C7 -150 =; O3:OH C5 90; O4:OH C6 30",
        "C8-C3",
        b=0.23,
        hi="M M-N",
        side={"N": "below"},
    )
    c.label(a["N"], "+", pos="above", gap=2.5)
    lines(c, (3.95, ys[2]), "noradrenaline|becomes adrenaline", pos="right", align="left", gap=0)
    card(c, 0.05, -1.28, 1.35, -0.68)
    lines(c, (0.7, -0.98), "SAH, neutral,|is left behind", pos="center")
    c.text((2.6, -1.62), "one carrier, one move, three families of target", pos="center", color="muted")
