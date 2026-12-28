"""F2, Chapter 10, fig:summary. The chapter in one picture: enthalpy change, calorimetry, Hess's law."""

from _f2_10 import CODE, cup, level, stairs_down, thermometer, w
from _f2_kit import panels
from bhb.figlib import figure


def change(c):
    level(c, -0.65, 0.0, 0.5)
    c.text((-0.33, 0.5), "reactants", pos="above")
    level(c, 0.0, 0.65, -0.35)
    c.text((0.33, -0.35), "products", pos="below")
    c.arrow((0, 0.5), (0, -0.33), color="accent", width=1.2)


def measure(c):
    cup(c, 0, -0.45, 0.85, 0.8)
    thermometer(c, 0.05, -0.22, 0.9)


def routes(c):
    level(c, -0.65, 0.0, 0.55)
    level(c, -0.65, 0.65, -0.45)
    c.arrow((-0.4, 0.55), (-0.4, -0.43), color="accent", width=1.2)
    c.path(stairs_down(0.0, 0.5, 0.55, -0.45, 5)[:-1], width=1.0, arrow="->")


@figure("f2-10-summary", size=(w(0.95), 2.6),
        alt="Three panels. The left panel, enthalpy change, shows an energy diagram with reactants high and products"
            " low and a downward arrow marked delta H negative, heat out. The middle panel, calorimetry, shows a"
            " thermometer in a cup of water with the equation q equals m times c sub p times delta T. The right"
            " panel, Hess's law, shows two routes from a high level to a low level, one a single drop and one a"
            " staircase of small steps, both reaching the same bottom, marked same delta H by any route.")
def summary(c):
    panels(c, [("enthalpy change", change, r"$\Delta H$ negative:\\heat out"), ("calorimetry", measure, r"$q = m\,c_p\,\Delta T$"),
               ("Hess's law", routes, r"the same $\Delta H$\\by any route")], pitch=1.67, high=2.2)
