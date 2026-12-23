"""F2, Chapter 11, fig:ice-melting. The free energy change of melting ice against temperature."""

from _f2_11 import CODE, w  # noqa: F401
from bhb.figlib import figure

# delta G = 6010 - 22.0 * T (J/mol). Zero at T = 273 K.
TMIN, TMAX = 243.0, 303.0


def gx(T):
    return 1.4 + (T - TMIN) / (TMAX - TMIN) * 4.2


def gy(dG):
    # dG in kJ/mol, map -0.7..0.7 to the plot height
    return 1.85 + dG / 0.7 * 1.1


@figure("f2-11-ice-melting", size=(w(0.8), 3.0), aspect="auto",
        alt="A graph with temperature in kelvin along the bottom and the free energy change of melting, delta G, up"
            " the side, with a horizontal line at delta G equals zero. A straight line slopes downward from upper"
            " left to lower right, crossing the zero line at 273 kelvin. To the left of 273, where delta G is"
            " positive, the region is marked ice is stable, melting does not run. To the right, where delta G is"
            " negative, the region is marked water is stable, ice melts. The crossing point at 273 kelvin is marked"
            " the melting point, delta G equals zero.")
def ice_melting(c):
    # axes
    c.arrow((gx(TMIN) - 0.25, gy(0)), (gx(TMAX) + 0.3, gy(0)), color="ink", width=0.8)
    c.arrow((gx(TMIN) - 0.25, gy(-0.6)), (gx(TMIN) - 0.25, gy(0.65)), color="ink", width=0.8)
    c.text((gx(TMAX) + 0.35, gy(0)), "T (K)", pos="right", size="footnotesize", color="ink")
    c.label((gx(TMIN) - 0.35, gy(0.65)), r"\Delta G", pos="left", size="footnotesize", color="ink")
    c.text((gx(TMIN) - 0.35, gy(0)), "0", pos="left", size="footnotesize", color="ink")
    # the line delta G = 6010 - 22 T, in kJ/mol
    p0 = (gx(TMIN), gy((6010 - 22.0 * TMIN) / 1000))
    p1 = (gx(TMAX), gy((6010 - 22.0 * TMAX) / 1000))
    c.path([p0, p1], color="accent", width=1.1)
    # melting point marker
    c.point((gx(273), gy(0)), color="ink", r=2.2)
    c.segment((gx(273), gy(0)), (gx(273), gy(-0.55)), color="muted", width=0.6, dash="dashed")
    c.text((gx(273), gy(-0.72)), "273 K", pos="center", size="footnotesize", color="ink")
    c.text((gx(273), gy(-0.95)), "melting point", pos="center", size="footnotesize", color="mutedtext")
    # regions
    c.text((gx(255), gy(0.5)), "ice stable:", pos="center", size="footnotesize", color="ink")
    c.text((gx(255), gy(0.28)), "no melting", pos="center", size="footnotesize", color="ink")
    c.text((gx(291), gy(-0.25)), "water stable:", pos="center", size="footnotesize", color="ink")
    c.text((gx(291), gy(-0.47)), "ice melts", pos="center", size="footnotesize", color="ink")
