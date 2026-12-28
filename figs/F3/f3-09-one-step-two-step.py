"""F3, Chapter 9, fig:f3-09-one-step-two-step. One pass without an intermediate, or two steps with a stop at a
carbocation."""

from _f3_09 import alkene, gone, leave
from _f3_kit import CODE, Mol, card, dots, go, inch, lines, push  # noqa: F401
from bhb.figlib import figure


@figure("f3-09-one-step-two-step",
    size=(5.29, 3.5),
    alt="Two panels. The top panel, one step: a base, a hydrogen on one carbon and a leaving group X on the"
    " next, with three curved arrows drawn together; an arrow leads to the alkene with the base-hydrogen"
    " bond made and X minus gone, labelled one pass, nothing stops here. The bottom panel, two steps:"
    " first the carbon-to-leaving-group bond breaks on its own to give a flat carbon with a plus charge,"
    " labelled carbocation; then a base takes a hydrogen from the neighbouring carbon and the freed pair"
    " becomes the double bond. A caption reads the one-step path has no intermediate; the two-step path"
    " stops once at a carbocation.")
def one_step_two_step(c):
    inch(c)
    card(c, 0, 0.12, 5.2, 1.75)
    card(c, 0, -1.6, 5.2, 0.02)
    c.text((0.1, 1.6), "one step", pos="right", gap=0)
    c.text((0.1, -0.13), "two steps", pos="right", gap=0)
    leave(c, (1.45, 0.82))
    go(c, 2.5, 3.0, 0.82)
    alkene(c, (3.4, 0.82))
    gone(c, 4.5, 0.82)
    c.text((3.65, 0.28), "one pass, nothing stops here", pos="center", color="accent")
    y = -0.8
    leave(c, (0.45, y), b=0.33, base=False, arrows="3")
    go(c, 1.25, 1.55, y)
    m = Mol(
        c,
        (2.25, y),
        "C1:C 0,0; C2:C+ C1 0 - 1.25; H:H C1 90; C3 C1 170 /; C4 C1 215 >; C5 C2 -30 >; C6 C2 30 /",
        b=0.33,
        width=1.2,
        hi="C2",
    )
    p = m["H"] + (-0.42, 0.1)
    c.text(p, "B", pos="center", color="dna")
    dots(c, p + (0.12, 0.0), 0, "dna")
    push(c, p + (0.18, 0.02), m["H"] + (-0.05, 0.1), bend=0.05)
    push(c, m.mid("C1", "H", 0.5) + (0.04, 0), m.mid("C1", "C2", 0.5) + (0, 0.05), bend=0.11)
    c.text((2.35, -1.24), "carbocation", pos="center", color="accent")
    c.label((3.12, y), r"+\;\mathrm{X^{-}}", pos="center")
    go(c, 3.35, 3.65, y)
    alkene(c, (3.95, y), b=0.33)
    Mol(c, (4.78, y), "N:B+ 0,0; H:H N 0", b=0.3, width=1.2)
    lines(
        c,
        (2.6, -1.68),
        "the one-step path has no intermediate;|the two-step path stops once, at a carbocation",
        pos="below",
        gap=0,
        color="muted",
    )
