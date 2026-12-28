"""F3, Chapter 6, fig:f3-06-resonance-acetate. The two drawn forms of acetate and the real ion between them."""

from _f3_06 import acetate
from _f3_kit import CODE, Mol, both, inch, push  # noqa: F401
from bhb.figlib import figure


@figure("f3-06-resonance-acetate", size=(5.02, 2.1),
        alt="The acetate ion drawn three ways. On the left, a first form has a methyl group joined to a carboxyl"
            " carbon, with a double bond to the upper oxygen and a single bond to the lower oxygen, which carries"
            " the negative charge. Two curved arrows show pairs of electrons moving: one from a lone pair of the"
            " lower oxygen into its bond, one from the double bond onto the upper oxygen. A double-headed arrow"
            " links it to a second form, the mirror image, with the double bond and the negative charge swapped"
            " between the two oxygens. On the right, after an equals sign, the real ion is drawn with two equal"
            " part-bonds, each oxygen carrying half the negative charge, marked delta minus. A caption reads"
            " neither form is real: the charge is spread over both oxygens.")
def resonance_acetate(c):
    inch(c)
    b = 0.45
    m = Mol(c, (0.2, 0), "C1:H3C 0,0; C2 C1 0; O1:O C2 60 =; O2:O- C2 -60", b=b, width=1.2, centre="C2=O1")
    m.lone("O2", 210, 300, color="ink")
    q = m.lone("O2", 210, color="accent")
    push(c, q + (-0.04, 0.0), m.mid("C2", "O2", 0.45) + (-0.05, 0.02), bend=0.12)
    push(c, m.mid("C2", "O1", 0.5) + (0.05, -0.03), m["O1"] + (0.1, -0.05), bend=-0.13)
    c.arrow((1.42, 0), (1.85, 0), width=1.0, both=True)
    m = Mol(c, (2.25, 0), "C1:H3C 0,0; C2 C1 0; O1:O- C2 60; O2:O C2 -60 =", b=b, width=1.2, centre="C2=O2")
    m.lone("O1", 60, 150)
    c.label((3.42, 0), "=", pos="center")
    acetate(c, (3.9, 0), b=b)
    c.text((1.62, -0.72), "two forms on paper", pos="center")
    c.text((4.2, -0.72), "the real ion", pos="center", color="accent")
    c.text((2.4, -1.0), "neither form is real: the charge is spread over both oxygens", pos="center", color="muted")
