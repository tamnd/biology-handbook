"""M1, Chapter 12, fig:m1-12-six-steps. The six steps by which chymotrypsin cuts a peptide bond, with each electron pair
and each proton."""

from _m1_12 import ENZ, POLAR, SUB, Mol, acid, dots, his, inch, push, wall
from bhb.figlib import BACK, figure

PANELS = 6
C, N, O, R = (1.30, 0.80), (1.03, 0.94), (1.30, 1.07), (1.56, 0.70)  # the carbon that is attacked, and its neighbours
SER = (1.24, 0.46)  # the oxygen of the serine when it is joined to the carbon
AWAY = (1.14, 0.38)  # and when it is not


def site(c, plus=False, joined=False, hydrogen=False, names=False):
    """The enzyme: its body, the aspartate, the histidine and the serine."""
    inch(c, 0.95)
    wall(c, [(0.02, 0.05), (0.02, 0.95), (0.10, 1.12), (0.20, 1.0), (0.19, 0.62), (0.31, 0.30), (0.70, 0.19),
             (1.10, 0.18), (1.50, 0.17), (1.70, 0.10), (1.66, -0.04), (0.90, -0.06), (0.20, -0.05)])
    acid(c, (0.155, 0.41))
    his(c, (0.50, 0.79), plus=plus, stem=(0.19, 0.99))
    if not plus:
        dots(c, (0.775, 0.79), 0, color=ENZ)
    s = SER if joined else AWAY
    c.circle(s, 0.14, fill=POLAR, color=None, layer=BACK, opacity=0.6)
    Mol(c, (0, 0), f"O1 {s[0]},{s[1]}; C1 {s[0]},0.14" + ("; H1 0.93,0.53" if hydrogen else ""),
        rings="O1-C1" + (" O1-H1" if hydrogen else ""), b=1.0, base=ENZ)
    if names:
        c.text((0.52, 1.10), "His", pos="center", size="small", color=ENZ)
        c.text((0.17, 0.19), "Asp", pos="center", size="small", color=ENZ)
        c.text((AWAY[0], 0.05), "Ser", pos="center", size="small", color=ENZ)


def acyl(c, more="", bonds="", double=True, minus=False, up=0.0, joined=False, hydroxyl=False):
    """The substrate round its carbon: the oxygen at the top, R at the right, and what `more` adds."""
    if joined:
        c.path([(C[0] - 0.005, C[1]), (SER[0] + 0.014, SER[1] + 0.082)], color=SUB, width=0.9)
    if hydroxyl:
        Mol(c, (0, up), f"C1 {C[0]},{C[1]}; O2 {N[0]},{N[1]}; H2 0.90,1.12", rings="C1-O2 O2-H2", b=1.0)
    top = "O1:O-" if minus else "O1"
    return Mol(c, (0, up), f"C1 {C[0]},{C[1]}; {top} {O[0]},{O[1]}; R1 {R[0]},{R[1]}; {more}",
               rings=("C1=O1" if double else "C1-O1") + " C1-R1 " + bonds, b=1.0, base=SUB)


def back(c):
    """The two arrows that both halfway stages share: the charge makes the double bond, the histidine keeps a pair."""
    push(c, (1.42, 1.09), (1.325, 0.94), 0.07)
    push(c, (0.765, 0.765), (0.68, 0.69), 0.05)


AMINE = f"N1 {N[0]},{N[1]}; H1 0.90,1.07; R2:R' 1.05,1.19"


@figure("m1-12-six-steps", size=(5.12, 3.42), panels=PANELS, cols=3, share=True,
        alt="Six panels. In each the enzyme is a plum edge at the bottom with an aspartate marked minus, a histidine"
            " ring and the oxygen of serine 195; the substrate is blue. One: the histidine takes the hydrogen of the"
            " serine, whose oxygen attacks the carbon of the peptide bond. Two: a carbon with four single bonds and a"
            " negative oxygen; the bond to nitrogen breaks. Three: the acyl group is on the serine, the piece with"
            " nitrogen has left, and water comes in. Four: the histidine takes a hydrogen of the water, whose oxygen"
            " attacks the carbon. Five: again four single bonds; the bond to the serine breaks. Six: the acid leaves"
            " and the serine has its hydrogen again.")
def draw(one, two, three, four, five, six):
    site(one, hydrogen=True, names=True)
    acyl(one, AMINE, "C1-N1 N1-H1 N1-R2")
    push(one, (0.81, 0.78), (0.905, 0.62), -0.04)
    push(one, (1.04, 0.455), (1.27, 0.75), -0.12)
    push(one, (1.345, 0.94), (1.39, 1.09), -0.07)
    one.caption = "the serine attacks"

    site(two, plus=True, joined=True)
    acyl(two, AMINE, "C1-N1 N1-H1 N1-R2", double=False, minus=True, joined=True)
    back(two)
    push(two, (1.17, 0.85), (0.92, 0.75), 0.07)
    two.caption = "first halfway stage"

    site(three, joined=True)
    acyl(three, joined=True)
    Mol(three, (0, 0), "N1:H2N 0.50,1.33; R1:R' 0.80,1.33", rings="N1-R1", b=1.0, base=SUB)
    three.arrow((1.04, 0.98), (0.80, 1.22), color="muted", width=1.0)
    Mol(three, (0, 0), "O1:H2O 1.36,1.33", b=1.0)
    three.arrow((1.19, 1.26), (1.09, 0.88), color="muted", width=1.0)
    three.caption = "the acyl-enzyme"

    site(four, joined=True)
    acyl(four, joined=True)
    Mol(four, (0, 0), "O1 1.09,1.08; H1 0.97,0.87; H2 0.95,1.21", rings="O1-H1 O1-H2", b=1.0)
    push(four, (0.79, 0.835), (0.905, 0.89), -0.035)
    push(four, (1.04, 0.955), (1.265, 0.79), 0.05)
    push(four, (1.345, 0.94), (1.39, 1.09), -0.07)
    four.caption = "water attacks"

    site(five, plus=True, joined=True)
    acyl(five, double=False, minus=True, joined=True, hydroxyl=True)
    back(five)
    push(five, (1.25, 0.64), (0.90, 0.72), -0.06)
    five.caption = "second halfway stage"

    site(six, hydrogen=True)
    acyl(six, up=0.18, hydroxyl=True)
    six.arrow((1.50, 1.12), (1.62, 1.32), color="muted", width=1.0)
    six.caption = "free again"
