"""F3, Chapter 9, fig:f3-09-which-end. The proton adds so as to leave the steadier carbocation, and the OH lands on
the middle carbon."""

from _f3_09 import propene
from _f3_kit import CODE, Mol, f, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-09-which-end",
    size=(5.29, 3.4),
    alt="A three-carbon alkene, written H two C double bond C H minus C H three, reacting with water, shown"
    " choosing between two products. In the middle, two possible carbocations are drawn: on the left a"
    " carbocation with the plus charge on the end carbon, labelled on one carbon neighbour, less steady;"
    " on the right a carbocation with the plus charge on the middle carbon, labelled on two carbon"
    " neighbours, steadier. An arrow from the steadier carbocation leads to the product: propan-2-ol, with"
    " the O H on the middle carbon and a new hydrogen on the end carbon. A note reads the proton adds to"
    " give the steadier carbocation, so the O H lands on the more substituted carbon.")
def which_end(c):
    inch(c)
    propene(c, (2.05, 1.35), b=0.45)
    c.label((3.45, 1.35), f("+ H+").replace("+ ", "+\\;"), pos="center")
    c.arrow((2.1, 1.15), (1.35, 0.72), color="muted", width=1.0)
    c.arrow((3.1, 1.15), (3.85, 0.72), color="accent", width=1.3)
    Mol(c, (0.55, 0.45), "C1:H3C 0,0; C3:CH2 C1 0; C2:CH2+ C3 0 - 1.2", b=0.45, width=1.2)
    lines(c, (1.05, 0.22), "on one carbon neighbour,|less steady", pos="below", gap=0, color="muted")
    Mol(c, (3.6, 0.45), "C1:H3C 0,0; C3:CH+ C1 0; C2:CH3 C3 0 - 1.3", b=0.45, width=1.2, hi="C3")
    lines(c, (4.1, 0.22), "on two carbon neighbours,|steadier", pos="below", gap=0, color="accent")
    c.arrow((4.1, -0.2), (4.1, -0.52), width=1.1)
    c.label((4.2, -0.36), r"+\,\mathrm{H_2O},\;-\,\mathrm{H^{+}}", pos="right")
    Mol(
        c,
        (3.6, -1.18),
        "C1:H3C 0,0; C3:CH C1 0; O:OH C3 90; C2:CH2 C3 0 - 1.2; H:H C2 90",
        b=0.45,
        width=1.2,
        hi="O C3-O H C2-H",
    )
    c.text((4.1, -1.42), "propan-2-ol", pos="center")
    lines(
        c,
        (1.55, -0.95),
        "the proton adds to give the steadier|carbocation, so the OH lands on the|more substituted carbon",
        pos="center",
        color="muted",
    )
