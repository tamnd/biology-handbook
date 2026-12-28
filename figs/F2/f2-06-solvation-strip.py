"""F2, Chapter 6, fig:solvation-strip. Five panels that follow mech:f2-06-dissolve: a dry salt crystal, water facing
its charges, water loosening one ion, a freed ion in its shell, and the ions spread through the liquid."""

import math

from _f2_06 import CODE, facing, ion_ball, shell, w
from _f2_kit import lines
from bhb.figlib import figure

PANELS = 5                 # one for each step of mech:f2-06-dissolve
RNA, RCL = 0.075, 0.125    # inches; the sodium ion is the smaller one
G = 0.205                  # the lattice spacing


def ion(c, p, sign):
    ion_ball(c, p, RNA if sign == "+" else RCL, sign)


def lattice(c, x, without=False):
    """A block of three by three ions with sodium at its corners; the corner at the top right may be free."""
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            if not (without and i == j == 1):
                ion(c, (x + j * G, i * G), "+" if (i + j) % 2 == 0 else "-")


CAPTIONS = [r"dry\\crystal", r"water faces\\the charges", r"one ion\\loosened", r"a freed ion\\in its shell",
            r"all ions\\spread"]


@figure("f2-06-solvation-strip", size=(w(1), 1.8),
        alt="A strip of five panels, left to right, numbered one to five. Panel one: a square block of salt, a lattice"
            " of small positive sodium ions and larger negative chloride ions, dry. Panel two: water molecules crowd"
            " up to one corner of the block, each turned so its oxygen faces a positive ion or its hydrogen atoms face"
            " a negative ion. Panel three: several water molecules pull together on one surface ion, loosening it from"
            " the lattice. Panel four: a single freed ion drifts into the water, wrapped in a close ring of water"
            " molecules all turned toward it, its shell of water. Panel five: the block is gone and many separate ions,"
            " each in its own water shell, are spread through the liquid.")
def solvation_strip(c):
    for k, words in enumerate(CAPTIONS):
        c.text((1.06 * k, 0.72), str(k + 1))
        lines(c, (1.06 * k, -0.62), words, pos="below")
    lattice(c, 0)
    # panel 2: water crowds the corner at the top right, each molecule turned to the ion it touches
    x = 1.0
    lattice(c, x)
    for q, s, a, far in (((G, G), "+", 0, 0.16), ((G, G), "+", 90, 0.16), ((G, 0), "-", -10, 0.24),
                         ((0, G), "-", 105, 0.24)):
        b = math.radians(a)
        facing(c, (x + q[0] + far * math.cos(b), q[1] + far * math.sin(b)), (x + q[0], q[1]), s, 0.05)
    # panel 3: several waters pull the sodium of the corner out of the block
    x = 2.02
    lattice(c, x, without=True)
    p = (x + G + 0.14, G + 0.14)
    ion(c, p, "+")
    for a in (-60, -5, 45, 95, 150):
        b = math.radians(a)
        facing(c, (p[0] + 0.17 * math.cos(b), p[1] + 0.17 * math.sin(b)), p, "+", 0.05)
    # panel 4: one freed ion in a full shell
    ion(c, (3.18, 0), "+")
    shell(c, (3.18, 0), "+", n=6, far=0.24, r=0.06)
    # panel 5: many ions, each in a shell of its own
    for dx, dy, s in ((-0.27, 0.27, "+"), (0.24, 0.24, "-"), (-0.24, -0.27, "-"), (0.28, -0.28, "+")):
        q = (4.24 + dx, dy)
        ion(c, q, s)
        shell(c, q, s, n=6 if s == "+" else 7, far=0.15 if s == "+" else 0.215, r=0.035)
