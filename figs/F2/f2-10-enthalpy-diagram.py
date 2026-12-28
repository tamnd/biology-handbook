"""F2, Chapter 10, fig:enthalpy-diagram. An exothermic reaction: products below reactants."""

from _f2_10 import CODE, level, w
from _f2_kit import lines
from bhb.figlib import figure

HIGH, LOW, HIGHER = 1.55, 0.35, 2.15


@figure("f2-10-enthalpy-diagram", size=(w(0.8), 2.9),
        alt="An enthalpy diagram with energy running up the page. A high level on the left is marked reactants. A low"
            " level on the right is marked products. A downward arrow joins the two and is labelled enthalpy change"
            " delta H, negative, heat given out. A note says because the products sit lower, the reaction is"
            " exothermic. A faint dashed level even higher is marked reactants for an endothermic reaction, with a"
            " small upward arrow, to show the other case.")
def enthalpy_diagram(c):
    c.arrow((0, 0), (0, 2.55), width=0.9)
    c.text((0, 2.58), "energy", pos="above")
    level(c, 0.2, 1.35, HIGH)
    c.text((0.75, HIGH), "reactants", pos="above")
    level(c, 1.35, 4.0, HIGH, color="muted", width=0.6, dash="dashed")
    level(c, 1.55, 2.7, LOW)
    c.text((2.12, LOW), "products", pos="below")
    c.arrow((1.75, HIGH), (1.75, LOW + 0.02), color="accent", width=1.3)
    lines(c, (1.84, (HIGH + LOW) / 2), r"$\Delta H$ negative:\\heat out", pos="right", align="left", color="accent")
    lines(c, (2.85, LOW), r"products lower:\\exothermic", pos="right", align="left", color="muted")
    level(c, 2.75, 4.0, HIGHER, color="muted", dash="dashed")
    lines(c, (3.37, HIGHER), r"products of an\\endothermic reaction", pos="above", color="muted")
    c.arrow((3.1, HIGH), (3.1, HIGHER - 0.02), color="muted", width=1.0)
    c.text((3.18, (HIGH + HIGHER) / 2), r"$\Delta H$ positive", pos="right", color="muted")
