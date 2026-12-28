"""F3, Chapter 11, fig:f3-11-penicillin-pbp. The serine of an enzyme opens the strained four-membered ring of
penicillin."""

from _f3_11 import enzyme
from _f3_kit import CODE, Mol, chem, go, inch, lines, push  # noqa: F401
from bhb.figlib import figure


@figure("f3-11-penicillin-pbp",
    size=(5.29, 2.9),
    alt="A reaction drawn left to right. On the left, penicillin drawn with its four-membered beta-lactam"
    " ring highlighted, a square with a carbonyl carbon and a nitrogen, labelled strained. An enzyme"
    " serine reaches in from below with an O H group whose oxygen lone pair has a curved arrow to the"
    " carbonyl carbon of the ring. After a reaction arrow, on the right: the ring has opened, the nitrogen"
    " now carrying a hydrogen, and the acyl carbon is joined to the serine oxygen as an ester; the active"
    " site is marked blocked. A note reads the serine opens the strained amide ring and ends up acylated,"
    " so the wall-building enzyme is stopped.")
def penicillin_pbp(c):
    inch(c)
    b = 0.33
    m = Mol(
        c,
        (0.8, 0.12),
        "C7:C 0,0; C6 0,1; C5 1,1; N4:N 1,0; S1:S 1.95,1.31; C2 2.54,0.5; C3 1.95,-0.31; O7:O C7 205 =; NA:HN C6 135 >; "
        "H5:H C5 100 /; CM1 C2 70; CM2 C2 0; O3:COO- C3 270 /",
        "C7-C6 C6-C5 C5-N4 N4-C7 C5-S1 S1-C2 C2-C3 C3-N4",
        b=b,
        width=1.1,
        hi="C7 N4 C7-C6 C6-C5 C5-N4 N4-C7",
    )
    enzyme(c, 0.2, -1.2, 1.4, -0.55, -0.88, 0.62, 0.98, up=True)
    s = Mol(c, (0.8, -0.8), "C1 0,0; O:OH C1 90", b=0.32, width=1.2)
    q = s.lone("O", 100, color="accent")
    push(c, q + (-0.03, 0.04), m["C7"] + (-0.01, -0.1), bend=0.05)
    push(c, m.mid("C7", "N4", 0.5) + (0, -0.03), m["N4"] + (-0.04, -0.12), bend=-0.08)
    c.text((0.8, -1.05), "enzyme", pos="center", color="protein")
    c.text((1.02, -0.76), "Ser", pos="right", gap=0)
    chem(c, m["NA"] - (0.115, 0), "RCO", pos="left", gap=0)
    c.text((0.15, 1.05), "the strained beta-lactam ring", pos="right", gap=0, color="accent")
    go(c, 2.4, 2.8, 0.1)
    enzyme(c, 2.95, -1.2, 4.15, -0.55, -0.88, 3.37, 3.73, up=True)
    m = Mol(
        c,
        (3.55, -0.8),
        "C1 0,0; O:O C1 90; C7:C O 60; O7:O C7 120 =; C6 C7 0; NA:NHCOR C6 -60 /; C5 C6 60; N4:NH C5 0; C3 N4 72; C2 C3 144; "
        "S1:S C2 216; O3:COO- C3 0 /; CM1 C2 60; CM2 C2 120; H5:H C5 200 /",
        "S1-C5",
        b=0.32,
        width=1.1,
        side={"N4": "below"},
        hi="C7 O7 C7=O7 O-C7",
    )
    c.text((3.55, -1.05), "blocked", pos="center", color="accent")
    c.text((3.77, -0.76), "Ser", pos="right", gap=0)
    c.text((4.75, -0.7), "ring opened", pos="center")
    lines(
        c,
        (2.6, -1.35),
        "the serine opens the strained amide ring and ends up acylated,|so the enzyme that builds the wall is stopped",
        pos="below",
        gap=0,
        color="muted",
    )
