"""F2, Chapter 12, fig:catalyst-path. The same reaction with and without a catalyst: a lower barrier, same ends."""

from _f2_12 import CODE, barrier, level, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-12-catalyst-path", size=(w(0.9), 2.9), aspect="auto",
        alt="An energy path diagram with two routes from the same reactants on the left to the same products on the"
            " right. The upper route is a single tall hill, marked without a catalyst, with a tall upward arrow for"
            " its large activation energy. The lower route is a smaller hill, marked with a catalyst, with a short"
            " upward arrow for its small activation energy; it is drawn as a gentle double bump to suggest the"
            " catalyst holds the reactants partway. Both routes start at the same reactants level and end at the same"
            " products level, and a note marks that the start and end, and so the enthalpy change, are the same for"
            " both.")
def catalyst_path(c):
    yr, yp = 2.1, 1.3
    c.arrow((0.55, 0.7), (0.55, 3.6), color="ink", width=0.6)
    c.text((0.45, 3.6), "energy", pos="left", size="footnotesize", color="ink")
    # the shared reactant and product flats
    level(c, 0.9, 1.6, yr)
    level(c, 4.4, 5.3, yp)
    c.text((1.25, yr + 0.18), "reactants", pos="center", size="footnotesize", color="ink")
    c.text((4.85, yp - 0.2), "products", pos="center", size="footnotesize", color="ink")
    # upper route: one tall hill, no catalyst
    barrier(c, 1.6, 4.4, yr, yp, 3.3, xpeak=3.0, color="ink", width=1.2)
    c.text((3.0, 3.5), "without a catalyst", pos="above", size="footnotesize", color="ink")
    c.arrow((1.45, yr), (1.45, 3.3), color="ink", width=0.8, both=True)
    c.label((1.35, 0.5 * (yr + 3.3)), r"E_\mathrm{a}", pos="left", size="scriptsize", color="ink")
    # lower route: a gentle double bump, with a catalyst
    pts = [(1.6, yr), (2.0, 2.45), (2.5, 2.2), (3.0, 2.5), (3.6, 2.15), (4.0, yp + 0.15), (4.4, yp)]
    c.spline(pts, color="accent", width=1.3)
    c.text((2.9, 2.0), "with a catalyst", pos="below", size="footnotesize", color="accent")
    c.arrow((1.75, yr), (1.75, 2.5), color="accent", width=0.8, both=True)
    c.label((1.9, 0.5 * (yr + 2.5)), r"E_\mathrm{a}'", pos="right", size="scriptsize", color="accent")
    c.text((3.1, 0.95), "same start and end, so the same enthalpy change", pos="center", size="footnotesize",
           color="mutedtext")
