"""F3, Chapter 12, fig:f3-12-aldol-strip. The aldol reaction in four steps: the enolate, its addition, the alkoxide, and
the product."""

import numpy as np
from _f3_12 import ringed, takes
from _f3_kit import CODE, Mol, Part, card, dots, f, inch, push  # noqa: F401
from bhb.figlib import figure


@figure("f3-12-aldol-strip", size=(5.29, 3.5),
        alt="Four panels in two rows of two, with the steps lettered. Panel one: a base, drawn as B with a lone"
            " pair, lifts a hydrogen off the alpha carbon of a carbonyl compound, with a curved arrow from the"
            " lone pair of the base to the hydrogen and a second one from the carbon-to-hydrogen bond onto the"
            " alpha carbon. Panel two: the enolate that results, its alpha carbon carrying a lone pair in the"
            " accent colour, with a second carbonyl compound drawn to the right, its carbonyl carbon marked delta"
            " plus; a curved arrow runs from the lone pair of the alpha carbon to that carbonyl carbon, and a"
            " second curved arrow lifts the pair of the carbon-to-oxygen double bond onto its oxygen. Panel three:"
            " the new carbon-to-carbon bond drawn between the two carbons and ringed; the oxygen now carries a"
            " negative charge, an alkoxide, and a curved arrow runs from its lone pair to a proton. Panel four:"
            " the neutral product, a chain with the first carbonyl kept at one end and a new O H group on the"
            " carbon two along, labelled a beta-hydroxy carbonyl; the new bond is ringed. A note reads the alpha"
            " carbon of one molecule joins to the carbonyl carbon of the other.")
def aldol_strip(c):
    inch(c)
    b = 0.36
    W, H = 1.29, 0.72
    def place(i, name):
        x, y = 1.3 + 2.66 * (i % 2), -1.53 * (i // 2)
        card(c, x - W, y - H, x + W, y + H)
        c.text((x - W + 0.08, y + H - 0.13), f"({'abcd'[i]})~{name}", pos="right", gap=0)
        return Part(c, (x, y))

    ACID = "C1:C 0,0; O1:O C1 90 =; R1:R C1 210; C2:C C1 330; H2:H C2 -45; H3:H C2 240"
    p = place(0, "lift the alpha H")
    m = Mol(p, (-0.5, 0.05), ACID + "; H1:H C2 30", b=b, width=1.2, hi="H1 C2-H1")
    m.at = np.array([-0.5, 0.05])
    takes(p, m, "H1", "C2", (0.62, 0.12), 180, bend=0.06)
    p.text((0.12, -0.58), "alpha carbon", pos="right", gap=0, color="muted")
    p.segment((0.09, -0.56), m["C2"] + (0.02, -0.1), color="muted", width=0.8)
    p = place(1, "the enolate adds")
    m = Mol(p, (-0.72, 0.0), ACID, b=b, width=1.2, hi="C2")
    q = m.lone("C2", 30, color="accent")
    p.label(m["C2"] + (0.05, 0.17), "-", pos="center", color="accent")
    n = Mol(p, (0.52, 0.0), "C3:C 0,0; O3:O C3 90 =; H4:H C3 215; R3:R C3 330", b=b, width=1.2)
    p.label(n["C3"] + (0.15, 0.08), r"\delta^{+}", pos="center", color="accent")
    push(p, q + (0.04, 0.03), n["C3"] + (-0.1, 0.02), bend=0.09)
    push(p, n.mid("C3", "O3", 0.55) + (-0.05, 0), n["O3"] + (-0.11, -0.02), bend=0.12)
    JOIN = "C1:C 0,0; O1:O C1 90 =; R1:R C1 210; C2:CH2 C1 330; C3:C C2 30; O3:{} C3 90; R3:R C3 330; H3:H C3 270"
    p = place(2, "the oxygen takes the pair")
    m = Mol(p, (-0.62, 0.0), JOIN.format("O-"), b=b, width=1.2, side={"C2": "below"}, hi="C2-C3")
    ringed(p, m, "C2", "C3", 0.11)
    m.lone("O3", 180)
    q = m["O3"] + np.array([0.17, -0.01])
    dots(p, q, 0, "accent")
    p.label((0.72, 0.42), f("H+"), pos="center", color="dna")
    push(p, q + (0.04, 0.0), (0.61, 0.42), bend=0.05)
    p.text((0.62, 0.12), "alkoxide", pos="center", color="muted")
    p = place(3, "the product")
    m = Mol(p, (-0.62, 0.0), JOIN.format("OH"), b=b, width=1.2, side={"C2": "below"}, hi="C2-C3")
    ringed(p, m, "C2", "C3", 0.11)
    p.text((0.1, -0.58), "beta-hydroxy carbonyl", pos="center", color="muted")
    c.text((2.63, -2.42), "the alpha carbon of one molecule joins to the carbonyl carbon of the other", pos="center", color="muted")
