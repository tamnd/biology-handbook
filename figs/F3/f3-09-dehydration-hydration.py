"""F3, Chapter 9, fig:f3-09-dehydration-hydration. Water leaves an alcohol and returns to the alkene."""

from _f3_09 import alcohol, propene
from _f3_kit import CODE, f, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-09-dehydration-hydration", size=(5.29, 2.4),
        alt="A cycle drawn as two molecules joined by two curved reaction arrows. On the left an alcohol: a short"
            " carbon chain with an O H on one carbon and a hydrogen on the next. On the right an alkene: the same"
            " chain with a carbon-to-carbon double bond. The top arrow runs left to right and is labelled"
            " dehydration, loses water; a small water molecule, H two O, is drawn leaving above it. The bottom"
            " arrow runs right to left and is labelled hydration, gains water; the same water molecule is drawn"
            " returning below it. A note reads the same water leaves in a dehydration and returns in a hydration.")
def dehydration_hydration(c):
    inch(c)
    alcohol(c, (0.3, 0), b=0.5)
    propene(c, (3.75, 0), b=0.5)
    c.text((0.85, -0.3), "alcohol", pos="center")
    c.text((4.3, -0.3), "alkene", pos="center")
    c.spline([(1.75, 0.2), (2.55, 0.42), (3.35, 0.2)], width=1.2, arrow="->")
    c.spline([(3.35, -0.2), (2.55, -0.42), (1.75, -0.2)], width=1.2, arrow="->")
    c.spline([(2.62, 0.43), (2.95, 0.55), (3.05, 0.78)], width=1.0, arrow="->", color="accent")
    c.label((3.07, 0.9), f("H2O"), pos="center", color="accent")
    c.spline([(3.05, -0.78), (2.95, -0.55), (2.62, -0.43)], width=1.0, color="accent")
    c.label((3.07, -0.9), f("H2O"), pos="center", color="accent")
    lines(c, (2.35, 0.55), "dehydration,|loses water", pos="above", gap=0)
    lines(c, (2.35, -0.55), "hydration,|gains water", pos="below", gap=0)
    c.text((2.5, -1.2), "the same water leaves in a dehydration and returns in a hydration", pos="center", color="muted")
