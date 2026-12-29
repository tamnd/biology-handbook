"""P1, Chapter 6, fig:p1-06-ringed-branch (section 3). A branch cut open along its length: whole, ringed, and some months later."""

import numpy as np

from _p1_06 import PHLOEM, WOOD, lead, leaf, say, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.35
LOW, TOP = 0.42, 2.58
Y0, Y1 = 1.28, 1.58
R, B = 0.16, 0.13


def bark(c, x, s, y0, y1, lip=0.0, thin=0.0):
    """A strip of bark on the side s of the wood, from y0 to y1. lip is the swelling at its lower end."""
    n = 40
    y = np.linspace(y0, y1, n)
    d = B + lip * np.exp(-((y - y0 - 0.09) / 0.13) ** 2) - thin
    inner = np.stack([np.full(n, x + s * R), y], axis=1)
    outer = np.stack([x + s * (R + d), y], axis=1)
    c.polygon(np.vstack([inner, outer[::-1]]), fill=PHLOEM, color="ink", width=0.9)


def branch(c, x, state):
    c.polygon([(x - R, LOW), (x + R, LOW), (x + R, TOP), (x - R, TOP)], fill=WOOD, color="ink", width=0.9)
    if state == "whole":
        for s in (-1, 1):
            bark(c, x, s, LOW, TOP)
            c.arrow((x + s * (R + B / 2), 2.42), (x + s * (R + B / 2), 0.62), color="ink", width=2.6)
    else:
        for s in (-1, 1):
            bark(c, x, s, LOW, Y0, thin=0.03 if state == "later" else 0)
            bark(c, x, s, Y1, TOP, lip=0.15 if state == "later" else 0)
            c.arrow((x + s * (R + B / 2), 2.42), (x + s * (R + B / 2), Y1 + 0.08), color="ink", width=2.6)
    c.arrow((x, 0.56), (x, 2.46), color="water", width=1.1)
    for y, s, a in ((TOP, 0.62, 90), (TOP - 0.03, 0.56, 32), (TOP - 0.03, 0.56, 148)):
        leaf(c, x + (0.10 if a < 90 else -0.10 if a > 90 else 0), y, s, a)


@figure("p1-06-ringed-branch", size=(W, H), aspect="equal",
        alt="Three upright branches with leaves at the top, cut open along their length: wood inside, bark outside. Panel a, whole: a thin arrow goes up in the wood, thick arrows go down in the bark. Panel b, the day after a ring of bark was "
            "taken away: the thin arrow still goes up, and the thick arrows end above the gap. Panel c, some months later: the bark above the gap is swollen into a lip.")
def ringed(c):
    c.view(0, W, 0, H)
    xs = (0.98, 2.62, 4.20)
    for x, state in zip(xs, ("whole", "next", "later"), strict=True):
        branch(c, x, state)
    x = xs[0]
    say(c, x - 0.52, 1.95, "sugar", pos="left")
    say(c, x + 0.44, 1.95, "bark", pos="right")
    say(c, x + 0.44, 1.05, "wood", pos="right")
    lead(c, (x + 0.42, 1.05), (x + 0.10, 1.05))
    say(c, x - 0.52, 1.05, "water", pos="left")
    lead(c, (x - 0.50, 1.05), (x - 0.02, 1.05))
    lead(c, (x + 0.42, 1.95), (x + R + B - 0.03, 1.95))
    lead(c, (x - 0.50, 1.95), (x - R - B / 2 - 0.03, 1.95))
    x = xs[1]
    say(c, x + 0.42, (Y0 + Y1) / 2, "gap", pos="right")
    x = xs[2]
    say(c, x + 0.52, 1.72, "lip", pos="right")
    for x, k, name in zip(xs, "abc", ("whole", "the next day", "months later"), strict=True):
        say(c, x, 0.17, f"({k})~{name}")
