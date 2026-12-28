"""F3, Chapter 11, fig:f3-11-aspirin-serine. Aspirin gives its acetyl group to the serine of an enzyme, and
salicylate leaves."""

from _f3_11 import aspirin, enzyme, salicylate
from _f3_kit import CODE, Mol, go, inch, lines, push  # noqa: F401
from bhb.figlib import figure


@figure("f3-11-aspirin-serine",
    size=(5.29, 2.8),
    alt="A reaction drawn left to right. On the left, aspirin: a six-membered ring carrying a carboxylic acid"
    " group and, above it, an acetyl ester drawn as CH3-C double bond O joined through an oxygen to the"
    " ring. A serine in the pocket of the enzyme reaches in from the right with an O H group whose oxygen"
    " lone pair has a curved arrow to the acetyl carbonyl carbon. A reaction arrow points right. On the"
    " right: the acetyl group now joined to the serine oxygen as an ester, CH3-CO-O-serine, and salicylate"
    " leaving as the ring carrying a free O H and its carboxylate. The active site is marked blocked. A"
    " note reads aspirin hands its acetyl group to the serine; salicylate leaves and the enzyme is"
    " stopped.")
def aspirin_serine(c):
    inch(c)
    m = aspirin(c, (0.62, -0.2), b=0.26)
    enzyme(c, 1.6, -0.75, 2.35, 1.05, 1.85, 0.05, 0.85)
    s = Mol(c, (1.99, 0.36), "C1 0,0; O:HO C1 180", b=0.27, width=1.2, base="ink")
    q = s.lone("O", 120, color="accent")
    push(c, q + (-0.03, 0.03), m["C"] + (0.1, 0.03), bend=-0.08)
    push(c, m.mid("C", "O1", 0.5) + (-0.05, 0), m["O1"] + (-0.1, -0.02), bend=0.1)
    c.text((2.07, 0.16), "Ser", pos="center")
    c.text((0.65, -0.68), "aspirin", pos="center")
    c.text((1.98, -0.35), "enzyme", pos="center", color="protein")
    go(c, 2.42, 2.66, 0.1)
    enzyme(c, 3.2, -0.75, 3.95, 1.05, 3.45, 0.05, 0.85)
    Mol(
        c,
        (3.59, 0.36),
        "C1 0,0; O:O C1 180; C:C O 150; O1:O C 90 =; M:H3C C 210",
        b=0.27,
        width=1.2,
        hi="C O1 M C=O1 C-M O-C",
    )
    c.text((3.67, 0.16), "Ser", pos="center")
    c.text((3.58, -0.35), "blocked", pos="center", color="accent")
    salicylate(c, (4.85, 0.05), b=0.25)
    c.text((4.8, -0.68), "salicylate", pos="center")
    lines(
        c,
        (2.6, -0.98),
        "aspirin hands its acetyl group to the serine;|salicylate leaves, and the enzyme is stopped",
        pos="below",
        gap=0,
        color="muted",
    )
