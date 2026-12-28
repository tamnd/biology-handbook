"""F3, Chapter 8, fig:f3-08-two-step. Two steps: the leaving group goes first, then the nucleophile comes to either
face."""

from _f3_08 import cation
from _f3_kit import CODE, Mol, card, inch, lines, push  # noqa: F401
from bhb.figlib import figure


@figure("f3-08-two-step", size=(5.29, 2.7),
        alt="A two-step substitution in two panels. Panel 1, step one: a carbon joined to three groups and to a"
            " leaving group L, with one curved arrow from the carbon-to-L bond onto L; an arrow leads to a flat"
            " carbon with three bonds and a plus charge, labelled carbocation, the reactive intermediate, with an"
            " empty space marked above and below. Panel 2, step two: a nucleophile Nu with a lone pair approaches"
            " the flat carbon, and because the carbon is flat it can be reached from either face, shown by a"
            " curved arrow from the Nu lone pair above and a dashed grey arrow from a second Nu below. Below, a"
            " caption reads step one makes the carbocation; step two adds the nucleophile to either face.")
def two_step(c):
    inch(c)
    card(c, 0, -0.95, 2.75, 1.15)
    card(c, 2.83, -0.95, 5.2, 1.15)
    c.text((0.08, 1.0), "step one: slow", pos="right", gap=0)
    c.text((2.91, 1.0), "step two: fast", pos="right", gap=0)
    b = 0.36
    m = Mol(c, (0.45, 0.1), "C:C 0,0; X:L C 0; C1 C 106; C2 C 222 >; C3 C 262 /", b=b, width=1.2)
    push(c, m.mid("C", "X", 0.5) + (0, 0.04), m["X"] + (-0.01, 0.1), bend=0.11)
    c.arrow((1.05, 0.1), (1.35, 0.1), width=1.0)
    cation(c, (1.92, 0.1))
    c.label((2.52, 0.1), r"+\;\mathrm{L^{-}}", pos="center")
    c.text((1.92, -0.45), "carbocation", pos="center", color="accent")
    c.text((1.92, -0.63), "the reactive intermediate", pos="center", color="accent")
    cation(c, (4.1, 0.1))
    m = Mol(c, (3.35, 0.72), "N:Nu- 0,0")
    p = m.lone("N", 0, color="accent")
    push(c, p + (0.07, 0.0), (4.09, 0.2), bend=0.18)
    m = Mol(c, (3.35, -0.6), "N:Nu- 0,0", base="muted")
    p = m.lone("N", 0, color="muted")
    push(c, p + (0.07, 0.0), (4.09, 0.0), bend=-0.18, color="muted", dash="dashed")
    lines(c, (4.72, 0.7), "either|face", pos="center")
    c.text((2.6, -1.13), "step one makes the carbocation; step two adds the nucleophile to either face", pos="center", color="muted")
