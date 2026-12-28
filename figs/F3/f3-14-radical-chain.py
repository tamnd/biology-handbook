"""F3, Chapter 14, fig:f3-14-radical-chain. Initiation feeds a round of propagation, and termination ends it."""

import math

import numpy as np
from _f3_14 import rad
from _f3_kit import CODE, chem, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-14-radical-chain", size=(4.75, 3.6),
        alt="A loop of three stages drawn as a cycle. At the top, initiation: a whole molecule splits into two"
            " radicals, each with a dot, with a note by heat, light or another radical, and an arrow feeding into"
            " the loop. The loop itself is propagation: a radical with a dot meets a whole molecule and gives a"
            " product plus a new radical with a dot, and an arrow curves back to repeat, labelled runs many times,"
            " the count of radicals stays at one. Leaving the loop at the bottom, termination: two radicals meet"
            " and their two dots join into a bond, giving one molecule, labelled two radicals removed, chain ends."
            " A caption reads one initiation feeds a loop of propagation that turns many times, until termination"
            " removes two radicals and stops it.")
def radical_chain(c):
    inch(c)
    o, r = np.array([2.35, 0.0]), 0.62
    chem(c, (1.05, 1.28), "X-X")
    c.arrow((1.3, 1.28), (1.85, 1.28), width=1.2)
    rad(c, (2.05, 1.28), "X")
    c.label((2.35, 1.28), "+", pos="center", color="muted")
    rad(c, (2.66, 1.28), "X", side="left")
    lines(c, (3.05, 1.28), "initiation: by heat, light|or another radical", pos="right", align="left", gap=0)
    c.arrow((2.1, 1.13), (2.3, 0.86), color="accent", width=1.3)
    rad(c, (2.33, 0.68), "R")
    for a0, a1 in ((62, -62), (-118, -242)):
        t = np.radians(np.linspace(a0, a1, 18))
        c.spline([o + r * np.array([math.cos(u), math.sin(u)]) for u in t], color="accent", width=1.5, arrow="->")
    rad(c, (2.33, -0.65), "R")
    lines(c, (2.35, 0.0), "propagation|runs many|times", pos="center", color="accent")
    c.spline([(3.62, 0.36), (3.25, 0.22), (3.03, 0.0)], color="ink", width=1.1)
    c.text((3.67, 0.38), "a whole molecule in", pos="right", gap=0)
    c.spline([(3.0, -0.12), (3.2, -0.3), (3.58, -0.36)], color="ink", width=1.1, arrow="->")
    c.text((3.63, -0.36), "a product out", pos="right", gap=0)
    lines(c, (1.55, 0.0), "the count of|radicals stays|at one", pos="left", align="right", gap=0, color="muted")
    c.arrow((2.33, -0.8), (2.33, -1.1), color="ink", width=1.2)
    rad(c, (1.35, -1.27), "R")
    c.label((1.62, -1.27), "+", pos="center", color="muted")
    rad(c, (1.92, -1.27), "R", side="left")
    c.arrow((2.1, -1.27), (2.55, -1.27), width=1.2)
    chem(c, (2.82, -1.27), "R-R")
    lines(c, (3.2, -1.27), "termination: two radicals|removed, the chain ends", pos="right", align="left", gap=0)
