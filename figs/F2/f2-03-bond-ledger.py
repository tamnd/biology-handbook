"""F2, Chapter 3, fig:bond-ledger. Breaking a bond costs energy; making it gives the same back."""

from _f2_03 import w
from bhb.figlib import figure

LOW, HIGH = 0.0, 1.5


def atoms(c, x, y, half):
    for s in (-1, 1):
        c.circle((x + s * half, y), 0.15, color="ink", width=0.9)


@figure("f2-03-bond-ledger", size=(w(0.85), 2.3),
        alt="An energy diagram with two levels. The lower level is two bonded atoms, drawn joined. The higher level is"
            " the same two atoms pulled apart. An upward arrow from low to high is labelled breaking the bond, costs"
            " energy, bond energy E sub b. A downward arrow from high to low is labelled making the bond, gives the"
            " same energy back. The two arrows are the same length, showing the cost up equals the gain down.")
def bond_ledger(c):
    # the two energy levels, under the atoms that stand on them
    for y, half, words in ((LOW, 0.12, "bonded: low energy"), (HIGH, 0.38, "apart: high energy")):
        c.segment((0.0, y), (1.7, y), color="muted", width=0.8)
        atoms(c, 0.85, y + 0.17, half)
        c.text((0.85, y - 0.04), words, pos="below", color="muted")
    # breaking: up
    c.arrow((2.15, LOW), (2.15, HIGH), color="accent", width=1.1)
    c.label((2.22, 1.0), r"E_\mathrm{b}", pos="right", color="accent")
    c.text((2.22, 0.76), "breaking", pos="right", color="accent")
    c.text((2.22, 0.56), "costs energy", pos="right", color="accent")
    # making: down
    c.arrow((3.45, HIGH), (3.45, LOW), color="ink", width=1.1)
    c.label((3.52, 1.0), r"E_\mathrm{b}", pos="right")
    c.text((3.52, 0.76), "making", pos="right")
    c.text((3.52, 0.56), "gives it back", pos="right")
