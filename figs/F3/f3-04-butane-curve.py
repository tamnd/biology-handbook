"""F3, Chapter 4, fig:butane-curve. The energy of butane as its central bond turns through a full circle. The
lowest valley, at 180 degrees, is the anti shape; the shallow valleys at 60 and 300 are gauche; the hills are
eclipsed, the tallest at 0 and 360 where the two methyl groups eclipse head on."""

import math

from _f3_04 import w  # noqa: F401
from bhb.figlib import figure

# A smooth Fourier model fitted to the four landmark energies (kJ/mol): anti 0 at 180 degrees, gauche 3.8 at 60 and
# 300, methyl-hydrogen eclipsed 16 at 120 and 240, methyl-methyl eclipsed 19 at 0 and 360.
A0, A1, A2, A3 = 9.767, 2.267, -0.267, 7.233


def energy(phi_deg):
    r = math.radians(phi_deg)
    return A0 + A1 * math.cos(r) + A2 * math.cos(2 * r) + A3 * math.cos(3 * r)


@figure("f3-04-butane-curve", size=(w(1), 3.0), aspect="auto",
        alt="A graph with the energy of butane up the page in kilojoules per mole and the turn angle of the central"
            " bond along the page from 0 to 360 degrees. The curve is a smooth wave. It starts at a tall peak of"
            " about 19 at 0 degrees, falls to a shallow valley of about 3.8 at 60 degrees, rises to a middle peak of"
            " about 16 at 120 degrees, falls to the lowest valley of 0 at 180 degrees, then mirrors back up to 16 at"
            " 240, down to 3.8 at 300, and up to 19 at 360. A dot marks the peak at 0, labelled eclipsed; a dot"
            " marks the valley at 60, labelled gauche; and a dot marks the lowest valley at 180, labelled anti,"
            " lowest.")
def butane_curve(c):
    c.axes(0, 360, 0, 20, xlabel=r"\text{turn angle}/{}^\circ", ylabel=r"\text{energy}/(\mathrm{kJ/mol})",
           xticks=[0, 60, 120, 180, 240, 300, 360], yticks=[0, 5, 10, 15, 20])
    c.function(energy, 0, 360, n=240, color="accent", width=1.4)

    def mark(phi, text, pos):
        c.point((phi, energy(phi)), color="ink", r=1.9)
        c.text((phi, energy(phi)), text, pos=pos, size="footnotesize", color="ink")

    mark(0, "eclipsed", "right")
    mark(60, "gauche", "above right")
    mark(120, "eclipsed", "above")
    mark(180, "anti, lowest", "above")
    mark(300, "gauche", "above left")
