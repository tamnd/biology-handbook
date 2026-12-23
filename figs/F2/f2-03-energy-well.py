"""F2, Chapter 3, fig:energy-well. The energy of two atoms against the distance between them: a dip is a bond."""

from _f2_03 import CODE, w  # noqa: F401
from bhb.figlib import figure

RM = 1.0


def well(x):
    return (RM / x) ** 12 - 2 * (RM / x) ** 6     # minimum of -1 at x = RM


@figure("f2-03-energy-well", size=(w(0.85), 2.7), aspect="auto",
        alt="A curve of the energy of two atoms against the distance between them. At large distance the curve is flat"
            " at zero. As the distance falls the curve dips into a well and reaches a lowest point, then climbs"
            " steeply at very short distance. The distance at the lowest point is marked the bond length. The depth of"
            " the well below zero is marked the bond energy, with an upward arrow showing the energy needed to climb"
            " back out.")
def energy_well(c):
    x0, x1 = 0.86, 3.1
    ybot = -1.3
    # axes, drawn by hand so that they carry no numbers
    c.arrow((x0 - 0.08, ybot), (x1 + 0.15, ybot), color="ink", width=0.5)
    c.arrow((x0 - 0.08, ybot), (x0 - 0.08, 0.85), color="ink", width=0.5)
    c.text((x1 + 0.1, ybot - 0.12), "distance between the atoms", pos="below left", size="footnotesize",
           color="mutedtext")
    c.text((x0 - 0.08, 0.9), "energy", pos="above", size="footnotesize", color="mutedtext")
    # the zero level: two atoms far apart
    c.path([(x0 - 0.08, 0), (x1 + 0.1, 0)], color="muted", width=0.5, dash="dashed")
    c.label((x1 + 0.08, 0), "0", pos="right", size="footnotesize", color="mutedtext")
    # the curve
    c.function(well, x0, x1, ymax=0.75, color="accent", width=1.2)
    # the minimum
    xm, ym = RM, -1.0
    c.point((xm, ym), color="ink", r=1.8)
    # bond length
    c.helper((xm, ybot), (xm, ym))
    c.label((xm, ybot), "bond length", pos="below", size="footnotesize")
    # bond energy: the depth of the well
    c.helper((xm, ym), (2.05, ym))
    c.arrow((2.0, ym), (2.0, 0), color="ink", width=0.8, both=True)
    c.label((2.05, -0.5), r"\text{bond energy } E_\mathrm{b}", pos="right", size="footnotesize")
