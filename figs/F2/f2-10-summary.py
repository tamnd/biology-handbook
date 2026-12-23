"""F2, Chapter 10, fig:summary. The chapter in one picture: enthalpy change, calorimetry, Hess's law."""

from _f2_10 import CODE, level, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-10-summary", size=(w(0.95), 2.7), aspect="auto",
        alt="Three panels. The left panel, enthalpy change, shows an energy diagram with reactants high and products"
            " low and a downward arrow marked delta H negative, heat out. The middle panel, calorimetry, shows a"
            " thermometer in a cup of water with the equation q equals m times c sub p times delta T. The right"
            " panel, Hess's law, shows two routes from a high level to a low level, one a single drop and one a"
            " staircase of small steps, both reaching the same bottom, marked same delta H by any route.")
def summary(c):
    # panel 1: enthalpy change
    c.text((0.9, 2.55), "enthalpy change", pos="center", size="footnotesize", color="ink")
    level(c, 0.25, 1.0, 1.9, color="ink", width=0.9)
    level(c, 1.1, 1.85, 0.7, color="ink", width=0.9)
    c.text((0.6, 2.05), "reactants", pos="center", size="scriptsize", color="mutedtext")
    c.text((1.45, 0.5), "products", pos="center", size="scriptsize", color="mutedtext")
    c.arrow((1.05, 1.9), (1.05, 0.7), color="accent", width=0.9)
    c.label((1.2, 1.3), r"\Delta H", pos="right", size="scriptsize", color="accent")
    c.text((1.05, 0.2), "heat out", pos="center", size="scriptsize", color="accent")

    # panel 2: calorimetry
    c.text((2.85, 2.55), "calorimetry", pos="center", size="footnotesize", color="ink")
    c.rounded_rect(2.35, 0.6, 3.35, 1.7, 0.05, color="ink", width=0.9)
    c.region([(2.35, 0.6), (3.35, 0.6), (3.35, 1.4), (2.35, 1.4)], color="muted", k=0.3)
    c.segment((2.95, 1.0), (2.95, 2.1), color="ink", width=1.2)
    c.circle((2.95, 1.0), 0.07, fill="accent", color="accent")
    c.label((2.85, 0.1), r"q = m\,c_p\,\Delta T", pos="center", size="scriptsize", color="ink")

    # panel 3: Hess's law
    c.text((4.5, 2.55), "Hess's law", pos="center", size="footnotesize", color="ink")
    level(c, 3.85, 4.45, 1.9, color="ink", width=0.9)
    level(c, 4.6, 5.2, 0.7, color="ink", width=0.9)
    c.arrow((4.3, 1.9), (4.3, 0.7), color="accent", width=0.9)
    n = 4
    x0, x1 = 4.55, 5.0
    pts = [(x0, 1.9)]
    for i in range(1, n + 1):
        x = x0 + (x1 - x0) * i / n
        y = 1.9 - (1.9 - 0.7) * i / n
        pts.append((pts[-1][0], y))
        pts.append((x, y))
    c.path(pts, color="ink", width=0.8)
    c.text((4.5, 0.25), "same by any route", pos="center", size="scriptsize", color="mutedtext")
