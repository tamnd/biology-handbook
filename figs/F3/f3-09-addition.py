"""F3, Chapter 9, fig:f3-09-addition. Water adds across a double bond in two steps, by way of a carbocation."""

from _f3_kit import CODE, Mol, dots, f, go, inch, lines, push  # noqa: F401
from bhb.figlib import figure


@figure("f3-09-addition",
    size=(5.29, 2.7),
    alt="A two-step addition of water across a double bond, drawn left to right. On the left, a"
    " carbon-to-carbon double bond; a proton written H plus sits below it. A curved arrow runs from the"
    " double bond to the proton. In the middle, the product of the first step: one carbon now carries the"
    " new hydrogen, the other is a flat carbon with a plus charge, a carbocation; a water molecule with a"
    " lone pair approaches it, and a curved arrow runs from the water oxygen to the positive carbon. On"
    " the right, after a quick loss of a proton, the product: the two carbons joined by a single bond, one"
    " carrying the added hydrogen and the other carrying a new O H group. A note reads the double bond"
    " takes a proton, then a water oxygen adds to the carbocation.")
def addition(c):
    inch(c)
    b = 0.36
    y = 0.2
    m = Mol(
        c, (0.35, y), "C1:C 0,0; C2:C C1 0 = 1.25; C3 C1 160 /; C4 C1 205 >; C5 C2 20 /; C6 C2 -25 >", b=b, width=1.2
    )
    p = m["C1"] + (-0.08, -0.52)
    c.label(p, f("H+"), pos="center", color="accent")
    push(c, m.mid("C1", "C2", 0.5) + (0, -0.06), p + (0.14, 0.02), bend=-0.08)
    go(c, 1.28, 1.63, y)
    m = Mol(
        c,
        (2.1, y),
        "C1:C 0,0; C2:C+ C1 0 - 1.25; H:H C1 -90; C3 C1 160 /; C4 C1 205 >; C5 C2 20 /; C6 C2 -25 >",
        b=b,
        width=1.2,
        hi="C2 H C1-H",
    )
    q = m["C2"] + (0.12, 0.72)
    Mol(c, q, "O:H2O 0,0")
    dots(c, q + (-0.0, -0.14), -90, "dna")
    push(c, q + (-0.03, -0.2), m["C2"] + (-0.01, 0.12), bend=-0.07)
    go(c, 3.05, 3.55, y, over="$-\\,\\mathrm{H^{+}}$")
    Mol(
        c,
        (4.1, y),
        "C1:C 0,0; C2:C C1 0 - 1.25; H:H C1 -90; O:OH C2 90; C3 C1 160 /; C4 C1 205 >; C5 C2 20 /; C6 C2 -25 >",
        b=b,
        width=1.2,
        hi="O C2-O H C1-H",
    )
    c.text((2.3, -0.55), "carbocation", pos="center", color="accent")
    lines(
        c,
        (2.55, -0.75),
        "the double bond takes a proton,|then a water oxygen adds to the carbocation",
        pos="below",
        gap=0,
        color="muted",
    )
