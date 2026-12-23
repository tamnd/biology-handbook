"""F2, Chapter 12, fig:energy-barrier. The energy path of a reaction: a barrier to climb, then a drop to products."""

from _f2_12 import CODE, barrier, level, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-12-energy-barrier", size=(w(0.85), 2.9), aspect="auto",
        alt="An energy path with energy up the page and the course of the reaction along the page. A level on the"
            " left is the reactants. The curve rises to a rounded peak in the middle, marked the transition state,"
            " then falls to a lower level on the right, the products. The climb from the reactants up to the peak is"
            " marked with an upward arrow as the activation energy E a. The drop from the reactants level down to the"
            " products level is marked as the enthalpy change delta H. A note says the barrier sets the speed and the"
            " drop sets the direction, and the two are separate.")
def energy_barrier(c):
    yr, yp, ypeak = 2.0, 1.2, 3.1
    xpeak = 2.6
    # axes, drawn by hand so they carry no numbers
    c.arrow((0.55, 0.7), (0.55, 3.5), color="ink", width=0.6)
    c.text((0.45, 3.5), "energy", pos="left", size="footnotesize", color="ink")
    c.arrow((0.55, 0.7), (5.3, 0.7), color="ink", width=0.6)
    c.text((5.3, 0.6), "course of the reaction", pos="below left", size="footnotesize", color="mutedtext")
    # the path
    level(c, 0.9, 1.5, yr)
    barrier(c, 1.5, 3.7, yr, yp, ypeak, xpeak=xpeak)
    level(c, 3.7, 4.9, yp)
    c.text((1.2, yr + 0.18), "reactants", pos="center", size="footnotesize", color="ink")
    c.text((4.3, yp - 0.2), "products", pos="center", size="footnotesize", color="ink")
    c.point((xpeak, ypeak), color="ink", r=1.6)
    c.text((xpeak, ypeak + 0.18), "transition state", pos="above", size="footnotesize", color="mutedtext")
    # activation energy
    c.segment((1.35, ypeak), (xpeak, ypeak), color="light", width=0.6, dash="dotted")
    c.arrow((1.35, yr), (1.35, ypeak), color="accent", width=0.9, both=True)
    c.label((1.25, 0.5 * (yr + ypeak)), r"E_\mathrm{a}", pos="left", size="footnotesize", color="accent")
    # enthalpy change
    c.arrow((4.3, yr), (4.3, yp), color="ink", width=0.9)
    c.label((4.4, 0.5 * (yr + yp)), r"\Delta H", pos="right", size="footnotesize", color="ink")
    c.text((2.9, 0.95), "barrier sets the speed, drop sets the direction", pos="center", size="footnotesize",
           color="mutedtext")
