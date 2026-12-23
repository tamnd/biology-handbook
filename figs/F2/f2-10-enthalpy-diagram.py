"""F2, Chapter 10, fig:enthalpy-diagram. An exothermic reaction: products below reactants."""

from _f2_10 import CODE, level, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-10-enthalpy-diagram", size=(w(0.8), 2.9), aspect="auto",
        alt="An enthalpy diagram with energy running up the page. A high level on the left is marked reactants. A low"
            " level on the right is marked products. A downward arrow joins the two and is labelled enthalpy change"
            " delta H, negative, heat given out. A note says because the products sit lower, the reaction is"
            " exothermic. A faint dashed level even higher is marked reactants for an endothermic reaction, with a"
            " small upward arrow, to show the other case.")
def enthalpy_diagram(c):
    c.arrow((0.6, 0.4), (0.6, 3.4), color="ink", width=0.8)
    c.text((0.5, 3.4), "energy", pos="left", size="footnotesize", color="ink")
    # reactants high, products low
    level(c, 1.1, 2.6, 2.5, color="ink", width=1.0)
    level(c, 3.4, 4.9, 1.1, color="ink", width=1.0)
    c.text((1.85, 2.75), "reactants", pos="center", size="footnotesize", color="ink")
    c.text((4.15, 0.9), "products", pos="center", size="footnotesize", color="ink")
    # the drop, delta H negative
    c.arrow((3.0, 2.5), (3.0, 1.1), color="accent", width=1.0)
    c.label((3.15, 1.8), r"\Delta H", pos="right", size="footnotesize", color="accent")
    c.text((3.9, 1.95), "negative,", pos="right", size="footnotesize", color="accent")
    c.text((3.9, 1.7), "heat out", pos="right", size="footnotesize", color="accent")
    c.text((2.9, 0.4), "products lower: exothermic", pos="center", size="footnotesize", color="mutedtext")
    # the faint endothermic case
    c.path([(1.1, 3.1), (2.6, 3.1)], color="muted", width=0.6, dash="dashed")
    c.arrow((1.85, 2.5), (1.85, 3.05), color="muted", width=0.7)
    c.text((1.85, 3.3), "endothermic case", pos="center", size="footnotesize", color="mutedtext")
