"""F3, Chapter 7, fig:f3-07-two-step-strip. Step 1 breaks a bond and makes a carbocation; step 2 adds water to it."""

from _f3_kit import CODE, Mol, card, inch, lines, push  # noqa: F401
from bhb.figlib import figure


@figure("f3-07-two-step-strip",
    size=(5.29, 2.5),
    alt="Two panels. Panel 1: a carbon joined to three groups and to a leaving group X, with a curved arrow"
    " from the carbon-X bond to X; an arrow leads to a flat, three-bonded carbon carrying a plus charge,"
    " labelled carbocation, the reactive intermediate. Panel 2: a water molecule with a lone pair"
    " approaches the positive carbon, with a curved arrow from the oxygen lone pair to the carbon; an"
    " arrow leads to the carbon now joined to the oxygen. Below, a caption reads step 1 makes the"
    " carbocation and is slow; step 2 uses it up and is fast.")
def two_step_strip(c):
    inch(c)
    card(c, 0, -0.62, 2.42, 0.95)
    card(c, 2.5, -0.62, 5.2, 0.95)
    c.text((0.08, 0.8), "step 1", pos="right", gap=0)
    c.text((2.58, 0.8), "step 2", pos="right", gap=0)
    b = 0.34
    arms = "C1 C 106; C2 C 222 >; C3 C 262 /"
    m = Mol(c, (0.45, 0.15), "C:C 0,0; X C 0; " + arms, b=b, width=1.2)
    push(c, m.mid("C", "X", 0.5) + (0, 0.04), m["X"] + (-0.01, 0.1), bend=0.11)
    c.arrow((0.97, 0.15), (1.29, 0.15), width=1.0)
    c.label((2.18, 0.15), r"+\;\mathrm{X^{-}}", pos="center")
    Mol(c, (1.74, 0.15), "C:C+ 0,0; C1 C 90; C2 C 210; C3 C 330", b=b, width=1.2, hi="C")
    c.text((1.74, -0.35), "carbocation", pos="center", color="accent")
    m = Mol(c, (2.76, 0.15), "O:H2O 0,0; C:C+ O 0 0 2.3; C1 C 80; C2 C 228 >; C3 C 282 /", b=b, width=1.2)
    q = m.lone("O", 90, color="accent")
    push(c, q + (0.03, 0.045), m["C"] + (-0.08, 0.08), bend=0.13)
    c.arrow((3.76, 0.15), (4.06, 0.15), width=1.0)
    Mol(c, (4.5, 0.15), "O:+H2O 0,0; C:C O 0; C1 C 74; C2 C -42 >; C3 C -82 /", b=b, width=1.2, hi="O O-C")
    c.text((2.8, -0.35), "water", pos="center")
    lines(
        c,
        (2.6, -0.72),
        "step 1 makes the carbocation, the reactive intermediate, and is slow;|step 2 uses it up and is fast",
        pos="below",
        gap=0,
        color="muted",
    )
