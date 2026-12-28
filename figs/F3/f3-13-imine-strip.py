"""F3, Chapter 13, fig:f3-13-imine-strip. An amine adds to a carbonyl group, makes a carbinolamine, and loses water to
the imine."""

from _f3_kit import CODE, Mol, card, f, inch, push  # noqa: F401
from bhb.figlib import figure


@figure("f3-13-imine-strip", size=(5.29, 2.5),
        alt="A single strip read left to right with three frames joined by reaction arrows. Frame one: a carbonyl"
            " carbon with a double-bonded oxygen, and a primary amine R-N H 2 below with a curved arrow from the"
            " nitrogen lone pair to the carbon and a curved arrow from the double bond up to the oxygen. Frame"
            " two: the carbinolamine, a tetrahedral carbon carrying an O H group and an N H R group. Frame three:"
            " the same carbon with its O H now O H 2 plus, a curved arrow from the nitrogen lone pair to the"
            " carbon-to-nitrogen bond and one from the carbon-to-oxygen bond onto the oxygen; an arrow marked"
            " minus water leads to the product imine, a carbon joined to the nitrogen by a double bond, C double"
            " bond N-R. The frame is labelled water leaves, the imine. A caption reads add the amine, make the"
            " carbinolamine, then lose water to the imine.")
def imine_strip(c):
    inch(c)
    b = 0.37
    for x0, x1 in ((0, 1.35), (1.65, 2.8), (3.1, 5.26)):
        card(c, x0, -0.95, x1, 0.95)
    for x in (1.5, 2.95):
        c.arrow((x - 0.12, 0), (x + 0.12, 0), width=1.1)
    m = Mol(c, (0.66, 0.2), "C:C 0,0; O:O C 90 =; C1 C 210; C2 C 330", b=b, width=1.2)
    n = Mol(c, (0.66, -0.42), "N:H2N 0,0; R1:R N -30", b=0.36, width=1.2, base="dna")
    q = n.lone("N", 90, color="accent")
    push(c, q + (-0.03, 0.04), m["C"] + (-0.02, -0.1), bend=0.05)
    push(c, m.mid("C", "O", 0.5) + (0.05, 0), m["O"] + (0.11, -0.02), bend=-0.12)
    c.text((0.67, -0.79), "add the amine", pos="center")
    Mol(c, (2.22, 0.1), "C:C 0,0; O:OH C 90; C1 C 200; C2 C 245; N:NHR C 330", b=b, width=1.2, hi="N C-N")
    c.text((2.22, -0.79), "carbinolamine", pos="center", color="accent")
    m = Mol(c, (3.62, 0.1), "C:C 0,0; O:OH2+ C 90; C1 C 200; C2 C 245; N:NHR C 335 - 1.2", b=b, width=1.2)
    q = m.lone("N", 90, color="accent")
    push(c, q + (0.0, 0.05), m.mid("C", "N", 0.45) + (0.02, 0.05), bend=0.07)
    push(c, m.mid("C", "O", 0.5) + (-0.04, 0), m["O"] + (-0.11, -0.03), bend=0.1)
    c.arrow((4.28, 0.05), (4.52, 0.05), width=1.0)
    c.label((4.4, 0.1), f("-H2O"), pos="above", color="dna")
    Mol(c, (4.82, 0.1), "C:C 0,0; C1 C 100; C2 C 220; N:N C 330 =; R1:R N 270", b=0.33, width=1.2, hi="C N C=N")
    c.text((4.18, -0.79), "water leaves, the imine", pos="center")
    c.text((2.63, -1.13), "add the amine, make the carbinolamine, then lose water to the imine", pos="center", color="muted")
