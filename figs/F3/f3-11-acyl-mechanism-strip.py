"""F3, Chapter 11, fig:f3-11-acyl-mechanism-strip. The mechanism of acyl transfer in four small frames."""

from _f3_11 import acyl, comes, halfstep
from _f3_kit import CODE, Mol, inch  # noqa: F401
from bhb.figlib import figure


@figure("f3-11-acyl-mechanism-strip", size=(5.29, 2.2),
        alt="A single strip read left to right with four small frames joined by reaction arrows. Frame one: a"
            " carbonyl carbon with chain R, double-bonded oxygen and leaving group L, and a nucleophile Nu below"
            " with a curved arrow to the carbon and a curved arrow from the double bond up to the oxygen. Frame"
            " two: the tetrahedral intermediate, a four-bonded carbon with R, Nu, L and an oxygen carrying a"
            " single bond and a minus charge. Frame three: the same carbon with a curved arrow from the oxygen"
            " minus back down to the carbon and a curved arrow from the carbon-to-L bond onto L. Frame four: the"
            " product carbonyl R-C double bond O joined to Nu, with L minus departed. A caption reads four arrows,"
            " one rest: add, make the intermediate, then eliminate.")
def acyl_mechanism_strip(c):
    inch(c)
    b = 0.33
    comes(c, (0.45, 0.1), b)
    c.arrow((0.98, 0), (1.22, 0), width=1.0)
    halfstep(c, (1.8, 0.05), b)
    c.text((1.8, -0.55), "one rest", pos="center", color="accent")
    c.arrow((2.32, 0), (2.56, 0), width=1.0)
    halfstep(c, (3.15, 0.05), b, arrows=True)
    c.arrow((3.72, 0), (3.96, 0), width=1.0)
    acyl(c, (4.45, 0.1), "Nu", b, shade=False, hi="X C-X")
    m = Mol(c, (5.0, 0.0), "L:L- 0,0")
    m.lone("L", 90)
    c.text((2.6, -0.85), "four arrows, one rest: add, make the intermediate, then eliminate", pos="center", color="muted")
