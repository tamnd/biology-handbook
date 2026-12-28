"""F2, Chapter 8, fig:atoms-conserved. Methane burning, drawn as atoms across an arrow. Count each kind of atom under
the two sides: one carbon, four hydrogen and four oxygen on both sides."""

import numpy as np

from _f2_08 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

COLOR = {"C": tint("ink", 0.5), "O": tint("energy", 0.32), "H": "white"}
RAD = {"C": 0.34, "O": 0.34, "H": 0.22}


def atom(c, p, el):
    c.circle(p, RAD[el], color="ink", width=0.9, fill=COLOR[el])
    c.text(p, el, pos="center", size="scriptsize")


def bond(c, p, q):
    p, q = np.asarray(p, float), np.asarray(q, float)
    c.segment(p, q, color="ink", width=0.8, layer=0)


def methane(c, at):
    x, y = at
    offs = [(-0.75, 0.55), (0.75, 0.55), (-0.75, -0.55), (0.75, -0.55)]
    for dx, dy in offs:
        bond(c, (x, y), (x + dx, y + dy))
        atom(c, (x + dx, y + dy), "H")
    atom(c, (x, y), "C")


def diatomic(c, at, el):
    x, y = at
    bond(c, (x - 0.32, y), (x + 0.32, y))
    atom(c, (x - 0.32, y), el)
    atom(c, (x + 0.32, y), el)


def co2(c, at):
    x, y = at
    bond(c, (x - 0.7, y), (x + 0.7, y))
    atom(c, (x - 0.7, y), "O")
    atom(c, (x + 0.7, y), "O")
    atom(c, (x, y), "C")


def water(c, at):
    x, y = at
    for dx in (-0.6, 0.6):
        bond(c, (x, y), (x + dx, y - 0.45))
        atom(c, (x + dx, y - 0.45), "H")
    atom(c, (x, y), "O")


@figure("f2-08-atoms-conserved", size=(w(0.9), 2.7),
        alt="A reaction drawn as atoms, left to right across an arrow. On the left, one methane molecule, a carbon"
            " with four hydrogens, beside two oxygen molecules, each a pair of oxygen atoms. On the right, one carbon"
            " dioxide molecule, a carbon with two oxygens, beside two water molecules, each an oxygen with two"
            " hydrogens. A tally under each side counts the atoms: one carbon, four hydrogen and four oxygen on both"
            " sides. The counts match.")
def atoms_conserved(c):
    methane(c, (1.0, 3.4))
    diatomic(c, (2.9, 4.05), "O")
    diatomic(c, (2.9, 2.75), "O")
    c.arrow((4.0, 3.4), (5.1, 3.4), width=1.2)
    co2(c, (6.4, 3.4))
    water(c, (8.3, 4.35))
    water(c, (8.3, 2.95))
    # the tally under each side
    c.segment((0.1, 1.75), (3.9, 1.75), color="muted", width=0.5)
    c.segment((5.3, 1.75), (9.2, 1.75), color="muted", width=0.5)
    c.text((2.0, 1.35), "1 C, 4 H, 4 O", pos="center", size="footnotesize")
    c.text((7.2, 1.35), "1 C, 4 H, 4 O", pos="center", size="footnotesize")
    c.label((4.6, 1.35), "=", pos="center", size="normalsize")
