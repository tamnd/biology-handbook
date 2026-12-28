"""F2, Chapter 9, fig:summary. Four panels that trace one breath to the blood: the gas and its law, the air as a
column, the split into partial pressures, and the filling of the blood along the saturation curve."""

from _f2_09 import CODE, SEA, SUMMIT, air, column, mountain, s_curve, w
from _f2_kit import panels
from bhb.figlib import figure


def gas(c):
    c.rounded_rect(-0.4, -0.38, 0.4, 0.38, 0.04, width=1.0)
    air(c, (-0.31, -0.29, 0.31, 0.29), 14, seed=5)


def thinning(c):
    column(c, -0.48, -0.4, 0.26, 0.8, 26, r=0.022)
    mountain(c, 0.16, -0.4, 0.7, 0.8)


def shares(c):
    for x, n in ((-0.27, 15), (0.27, 5)):
        c.rounded_rect(x - 0.24, -0.38, x + 0.24, 0.38, 0.04, width=1.0)
        air(c, (x - 0.16, -0.3, x + 0.16, 0.3), n, seed=2)


def blood(c):
    at = s_curve(c, -0.45, -0.36, 0.95, 0.75, color="ink")
    for p in (SUMMIT, SEA):
        c.point(at(p), color="accent", r=2.4)


@figure("f2-09-summary", size=(w(0.95), 2.6),
        alt="Four panels in a row that trace one breath to the blood. First, a box of flying molecules, pressure as"
            " their strikes, with the ideal gas law p V equals n R T. Second, a tall column of air against a"
            " mountain, pressure falling with height, about a third at the summit. Third, two boxes of mixed gas, the"
            " oxygen share one fifth at both heights but its partial pressure far smaller at the summit. Fourth, an"
            " S-shaped saturation curve, the blood near full at the sea value and only about half full at the summit"
            " value. Below all four, a line reads: the partial pressure of oxygen decides.")
def summary(c):
    panels(c, [(r"flying\\molecules", gas, "$pV = nRT$"), (r"the thinning\\column", thinning, r"a third\\at the top"),
               (r"the share\\of oxygen", shares, r"one fifth\\at both heights"),
               (r"the blood\\fills", blood, r"98\% at the sea,\\57\% at the top")], "the partial pressure of oxygen decides")
