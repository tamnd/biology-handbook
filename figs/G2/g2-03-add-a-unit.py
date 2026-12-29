"""G2, Chapter 3, fig:g2-03-add-a-unit. One nucleotide joins the 3' end: the oxygen of the 3' OH attacks the phosphorus
next to the sugar, and pyrophosphate leaves."""

import numpy as np
from _g2_03 import BACK, CODE, NEW, OLD, Mol, head, inch, lead, lines, push, say, tint  # noqa: F401
from bhb.figlib import figure

B = 0.255
RING = "O4:O 0,0; C1 O4 -36; C2 C1 -108; C3 C2 180; C4 C3 108"


def base(c, m, letter, color):
    p = m["C9"]
    c.rounded_rect(p[0], p[1] - 0.12, p[0] + 0.3, p[1] + 0.12, 0.05, fill=tint(color, 0.7), color=color, width=0.8, layer=BACK)
    c.text((p[0] + 0.15, p[1]), r"\textbf{" + letter + "}")


@figure(
    "g2-03-add-a-unit",
    size=(5.3, 3.3),
    alt=(
        "Before: the last sugar of the growing strand has a free OH at its 3 prime carbon. Beside it is a "
        "nucleotide with three phosphates, alpha, beta and gamma. One curved arrow goes from the oxygen of "
        "the OH to the alpha phosphorus, a second from the bond between alpha and beta to the oxygen between "
        "them. After: one phosphate joins the two sugars, pyrophosphate has left, and the new nucleotide "
        "carries a free 3 prime OH."))
def add_a_unit(c):
    inch(c)
    # before
    old = Mol(c, (0.62, 2.78), RING + "; C9 C1 25 - 1.0; C5 C4 105; O5:O C5 60; O3:OH C3 -90", rings="C4-O4", b=B, hi="O3")
    base(c, old, "A", "#1D4ED8")
    c.path([old.off("O5", 85, 0.08), old.off("O5", 88, 0.24)], width=0.9, dash="dashed")
    new = Mol(
        c,
        (1.62, 1.28),
        RING
        + "; C9 C1 25 - 1.0; C5 C4 105; O5:O C5 75; O3:OH C3 -90; Pa:P O5 90; A1:O Pa 125 =; A2:O- Pa 60; Oab:O Pa 0; Pb:P Oab 0; "
        "B1:O Pb 90 =; B2:O- Pb -90; Obg:O Pb 0; Pg:P Obg 0; G1:O Pg 90 =; G2:O- Pg -90; G3:O- Pg 0",
        rings="C4-O4",
        b=B,
    )
    base(c, new, "C", "#86198F")
    for a, w in (("Pa", r"\alpha"), ("Pb", r"\beta"), ("Pg", r"\gamma")):
        c.label(new[a] + (0.0, 0.47), w)
    push(c, old.off("O3", -60, 0.12), new.off("Pa", 178, 0.1), bend=-0.17)
    push(c, new.mid("Pa", "Oab", 0.5) - (0, 0.03), new.off("Oab", -70, 0.1), bend=-0.2)
    head(c, 0.0, 3.42, "before", pos="right", gap=0)
    say(c, 0.0, 1.8, "3$^{\\prime}$ end of", pos="right", gap=0)
    say(c, 0.0, 1.62, "the strand", pos="right", gap=0)
    # after
    X = 3.2
    c.arrow((2.62, 1.05), (3.02, 1.05), color="muted", width=1.4)
    one = Mol(c, (X + 0.42, 2.78), RING + "; C9 C1 25 - 1.0; C5 C4 105; O5:O C5 60; O3:O C3 -90; P O3 -35; P1:O P 60 =; P2:O- P -5; N5:O P -90", rings="C4-O4", b=B, hi="O3 P O3-P")
    base(c, one, "A", "#1D4ED8")
    c.path([one.off("O5", 85, 0.08), one.off("O5", 88, 0.24)], width=0.9, dash="dashed")
    n5 = one["N5"]
    c5 = n5 + B * np.array([np.cos(np.radians(-105)), np.sin(np.radians(-105))])
    c4 = c5 + B * np.array([np.cos(np.radians(-75)), np.sin(np.radians(-75))])
    # the ring starts at its oxygen, one bond up and to the right of C4
    o4 = c4 + B * np.array([np.cos(np.radians(36)), np.sin(np.radians(36))])
    two = Mol(c, o4, RING + "; C9 C1 25 - 1.0; C5 C4 105; O3:OH C3 -90", rings="C4-O4", b=B, hi="")
    base(c, two, "C", "#86198F")
    d = (n5 - c5) / np.linalg.norm(n5 - c5)
    c.path([c5, n5 - 0.075 * d], width=0.9)
    say(c, two["O3"][0] + 0.25, two["O3"][1], "new 3$^{\\prime}$ end", pos="right", gap=2)
    Mol(c, (4.46, 1.86), "P 0,0; A:O- P 180; D:O P 90 =; E:O- P -90; O:O P 0; Q:P O 0; F:O Q 90 =; G:O- Q -90; H:O- Q 0", b=B, side=None)
    say(c, 4.72, 2.38, "pyrophosphate")
    head(c, X - 0.08, 3.42, "after", pos="right", gap=0)
