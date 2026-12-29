"""F5, Chapter 6, fig:f5-06-receptor-flows. Binding as two flows, first as boxes and arrows, then as three lines of new
pairs and one line of lost pairs for 1,000 receptors of yeast."""

from _f5_06 import CODE, K_OFF, K_ON, Plot, w  # noqa: F401
from bhb.figlib import figure, tint

ALT = ("a: two boxes, free receptors and pairs, with solid arrows for binding and leaving, and dashed arrows with a "
       "plus from ligand and from each box. b: receptors per minute against full receptors out of 1,000. The leaving "
       "line rises from 0 to 66. Three binding lines start at 33, 66 and 132 and cross it at 333, 500 and 667.")
ALL = 1000


def gain(full, ligand):
    return 60 * K_ON * ligand * (ALL - full)


def loss(full):
    return 60 * K_OFF * full


def bow(c, p, q, by, sign, at):
    """A dashed influence from p to q that bends by the vector `by`, with its sign at the place `at`."""
    m = ((p[0] + q[0]) / 2 + by[0], (p[1] + q[1]) / 2 + by[1])
    c.path([((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * m[0] + t * t * q[0],
             (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * m[1] + t * t * q[1]) for t in (i / 40 for i in range(41))],
           color="muted", width=0.9, dash="dashed", arrow="->")
    c.label(at, sign, pos="center")


@figure("f5-06-receptor-flows", size=(w(1), 2.75), panels=2, ratios=(1, 1.12), alt=ALT)
def flows(a, b):
    a.view(0, 2.42, 0, 2.4)
    lo, hi = 0.95, 1.45
    for x, name in ((0.03, "free"), (1.61, "pairs")):
        a.rounded_rect(x, lo, x + 0.78, hi, 0.09, width=1.1, fill=tint("ink", 0.94))
        a.text((x + 0.39, (lo + hi) / 2), "\\strut " + name)
    a.path([(0.84, 1.34), (1.58, 1.34)], width=1.4, arrow="->")
    a.path([(1.58, 1.06), (0.84, 1.06)], width=1.4, arrow="->")
    a.text((1.21, 1.2), "\\strut binding", color="ink")
    a.text((1.21, 0.9), "\\strut leaving", color="ink")
    a.text((1.21, 2.2), "\\strut ligand")
    a.path([(1.21, 2.08), (1.21, 1.4)], color="muted", width=0.9, dash="dashed", arrow="->")
    a.label((1.3, 1.86), "+", pos="center")
    bow(a, (0.42, 1.49), (1.1, 1.4), (-0.06, 0.5), "+", (0.56, 1.86))
    bow(a, (2.0, 0.91), (1.5, 1.0), (0.02, -0.55), "+", (1.93, 0.6))
    a.caption = "two boxes, two flows"

    b.view(0, 2.72, 0, 2.4)
    p = Plot(b, (0.4, 2.45, 0.47, 2.0), (0, ALL), (0, 140))
    p.frame((0, 500, 1000), (0, 50, 100), "full receptors out of 1,000", "receptors per minute")
    p.draw(loss, 0, ALL, color="accent", width=1.6)
    for ligand, rest in ((11.2, 333), (22.4, 500), (44.8, 667)):
        p.draw(lambda x, ligand=ligand: gain(x, ligand), 0, ALL, width=1.1)
        x = ALL * ligand / (K_OFF / K_ON + ligand)
        assert abs(x - rest) < 2 and abs(gain(x, ligand) - loss(x)) < 1e-9
        b.point(p.at(x, loss(x)), r=2.2)
    assert round(loss(ALL)) == 66 and [round(gain(0, v)) for v in (11.2, 22.4, 44.8)] == [33, 66, 132]
    b.text(p.at(150, gain(150, 44.8)), "44.8", pos="above right", gap=1)
    b.text(p.at(110, gain(110, 22.4)), "22.4", pos="above right", gap=1)
    b.text(p.at(70, gain(70, 11.2)), "11.2", pos="above right", gap=1)
    b.text(p.at(960, 74), "\\strut leaving", pos="left", gap=0, color="accent")
    b.text(p.at(330, 122), "\\strut binding", pos="right", gap=0)
    b.caption = "new and lost pairs"
