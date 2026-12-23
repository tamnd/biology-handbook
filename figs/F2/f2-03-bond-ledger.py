"""F2, Chapter 3, fig:bond-ledger. Breaking a bond costs energy; making it gives the same back."""

from _f2_03 import CODE, w  # noqa: F401
from bhb.figlib import figure

LOW, HIGH = 0.0, 1.5


def joined(c, x, y):
    c.circle((x - 0.12, y), 0.14, color="ink", width=0.8)
    c.circle((x + 0.12, y), 0.14, color="ink", width=0.8)


def apart(c, x, y):
    c.circle((x - 0.32, y), 0.14, color="ink", width=0.8)
    c.circle((x + 0.32, y), 0.14, color="ink", width=0.8)


@figure("f2-03-bond-ledger", size=(w(0.85), 2.6), aspect="auto",
        alt="An energy diagram with two levels. The lower level is two bonded atoms, drawn joined. The higher level is"
            " the same two atoms pulled apart. An upward arrow from low to high is labelled breaking the bond, costs"
            " energy, bond energy E sub b. A downward arrow from high to low is labelled making the bond, gives the"
            " same energy back. The two arrows are the same length, showing the cost up equals the gain down.")
def bond_ledger(c):
    # the two energy levels
    c.path([(0.2, LOW), (2.0, LOW)], color="muted", width=0.6)
    c.path([(0.2, HIGH), (2.0, HIGH)], color="muted", width=0.6)
    joined(c, 1.1, LOW)
    apart(c, 1.1, HIGH)
    c.text((1.1, LOW - 0.3), "bonded: low energy", pos="center", size="footnotesize", color="mutedtext")
    c.text((1.1, HIGH + 0.28), "apart: high energy", pos="center", size="footnotesize", color="mutedtext")
    # breaking: up
    c.arrow((2.7, LOW), (2.7, HIGH), color="accent", width=1.0)
    c.text((2.85, 0.75), "breaking", pos="right", size="footnotesize", color="accent")
    c.text((2.85, 0.5), "costs energy", pos="right", size="footnotesize", color="accent")
    c.label((2.85, 1.0), r"E_\mathrm{b}", pos="right", size="footnotesize", color="accent")
    # making: down
    c.arrow((4.6, HIGH), (4.6, LOW), color="ink", width=1.0)
    c.text((4.75, 0.75), "making", pos="right", size="footnotesize", color="mutedtext")
    c.text((4.75, 0.5), "gives it back", pos="right", size="footnotesize", color="mutedtext")
