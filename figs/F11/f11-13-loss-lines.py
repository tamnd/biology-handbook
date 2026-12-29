"""F11, Chapter 13, fig:loss-lines. Chance against harm with invented numbers and lines of equal expected loss."""

import math

from _f11_13 import CODE, mid, w, words  # noqa: F401
from bhb.figlib import figure

X0, Y0, DX, DY = 0.86, 0.62, 0.68, 0.56          # inches: the corner of the plane and one factor of ten
CHANCE = ["10 million", "1 million", "100,000", "10,000", "1,000", "100"]        # one in so many tries
HARM = ["1,000", "10,000", "100,000", "1 million", "10 million"]


def at(chance, harm):
    """The place of a chance and a harm in the plane, in inches."""
    return (X0 + DX * (math.log10(chance) + 7), Y0 + DY * (math.log10(harm) - 3))


@figure("f11-13-loss-lines", size=(w(0.85), 3.2), aspect="equal",
        alt="A plane with two axes in steps of a factor of ten. The horizontal axis is the chance of an accident, from "
            "1 in 10 million to 1 in 100. The vertical axis is the harm in invented units, from 1,000 to 10 million. "
            "Sloping lines join points with the same expected loss: 0.01, 10 and 1,000. Lan stands on the line 0.01, "
            "at 1 in a million and 10,000 units. Omar stands on the line 1,000, at 1 in 1,000 and a million units. The "
            "line 10 is thicker and reads: the good of the plan. Below it stands: go on. Above it stands: stop.")
def loss_lines(c):
    x1, y1 = X0 + 5 * DX, Y0 + 4 * DY
    for k in range(6):
        c.segment((X0 + k * DX, Y0), (X0 + k * DX, y1), color="light", width=0.5)
        mid(c, X0 + k * DX, Y0 - 0.14, CHANCE[k])
    for k in range(5):
        c.segment((X0, Y0 + k * DY), (x1, Y0 + k * DY), color="light", width=0.5)
        words(c, X0 - 0.05, Y0 + k * DY, HARM[k], pos="left")
    c.path([(X0, y1), (X0, Y0), (x1, Y0)], color="ink", width=1.0)
    mid(c, (X0 + x1) / 2, 0.14, "chance of an accident: one in so many tries")
    words(c, 0.0, y1 + 0.2, "harm in invented units")
    c.segment(at(1e-7, 1e5), at(1e-5, 1e3), color="muted", width=1.0)
    c.segment(at(1e-6, 1e7), at(1e-2, 1e3), color="ink", width=2.4)
    c.segment(at(1e-4, 1e7), at(1e-2, 1e5), color="muted", width=1.0)
    for p, name, d in ((at(1e-6, 1e4), "Lan", 1), (at(1e-3, 1e6), "Omar", 1)):
        c.circle(p, 0.05, color="ink", width=1.0, fill="muted")
        words(c, p[0] + 0.05, p[1] + 0.09, name)
    p = at(10 ** -3.09, 10 ** 4.68)
    words(c, p[0], p[1], ("the good of", "the plan: 10"))
    p = at(10 ** -6.68, 10 ** 4.68)
    words(c, p[0] + 0.03, p[1] + 0.1, "0.01")
    p = at(10 ** -3.65, 10 ** 6.65)
    words(c, p[0] + 0.03, p[1] + 0.1, "1,000")
    q = at(10 ** -4.5, 10 ** 3.7)
    mid(c, q[0], q[1], "go on")
    q = at(10 ** -4.35, 10 ** 6.3)
    mid(c, q[0], q[1], "stop")
