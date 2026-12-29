"""F5, Chapter 6, fig:f5-06-settling. How fast the cups of yeast come to their level, and the line of the rates."""

import math

from _f5_06 import CODE, K_D, K_OFF, K_ON, Plot, w  # noqa: F401
from bhb.figlib import figure

ALT = ("a: share of full receptors against time, 0 to 40 minutes. Three curves go flat at 0.09, 0.50 and 0.91. An "
       "open circle marks half of each level, at 9.5, 5.3 and 1.0 minutes. b: the rate of settling against the "
       "ligand, a straight line from 1.1 to 6.0 thousandths per second at 100 nanomoles in a litre.")


def rate(ligand):
    return K_ON * ligand + K_OFF


@figure("f5-06-settling", size=(w(1), 2.75), panels=2, ratios=(1.25, 1), alt=ALT)
def settling(a, b):
    a.view(0, 2.85, 0, 2.42)
    p = Plot(a, (0.34, 2.62, 0.47, 2.02), (0, 40), (0, 1))
    p.frame((0, 10, 20, 30, 40), (0, 0.5, 1), "minutes", "share of receptors that are full")
    for ligand, level, half, name in ((2.24, 0.09, 9.5, "2.24 nmol/L"), (22.4, 0.5, 5.3, "22.4 nmol/L"),
                                      (224, 0.91, 1.0, "224 nmol/L")):
        rest, r = ligand / (K_D + ligand), 60 * rate(ligand)
        t = math.log(2) / r
        assert abs(rest - level) < 0.006 and abs(t - half) < 0.06
        p.level(rest)
        p.draw(lambda x, rest=rest, r=r: rest * (1 - math.exp(-r * x)), 0, 40, color="accent", width=1.4)
        a.point(p.at(t, rest / 2), hollow=True, r=2.4)
        a.text(p.at(40, rest + (0.075 if rest < 0.9 else -0.085)), "\\strut " + name, pos="left", gap=0)
    a.caption = "the wait, for three strengths"

    b.view(0, 2.28, 0, 2.42)
    p = Plot(b, (0.34, 2.02, 0.47, 2.02), (0, 100), (0, 7))
    p.frame((0, 50, 100), (0, 2, 4, 6), "ligand in nmol/L", "rate, in 0.001 per second")
    p.draw(lambda x: 1000 * rate(x), 0, 100, color="accent", width=1.4)
    assert abs(1000 * rate(0) - 1.1) < 1e-9 and abs(1000 * rate(100) - 6.0) < 1e-9
    b.point(p.at(0, 1.1), r=2.2)
    b.label(p.at(5, 1.0), "k_\\mathrm{off}", pos="right", gap=1)
    x0, x1 = 50, 80
    b.path([p.at(x0, 1000 * rate(x0)), p.at(x1, 1000 * rate(x0)), p.at(x1, 1000 * rate(x1))], color="muted", width=0.7)
    b.text(p.at(68, 2.85), "\\strut slope $k_\\mathrm{on}$")
    b.caption = "the rate of settling"
