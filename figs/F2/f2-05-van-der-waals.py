"""F2, Chapter 5, fig:van-der-waals. Left: two atoms whose drifting electrons line up, giving a faint contact. Right:
two surfaces whose shapes match, held by many contacts, beside a shape that fits poorly and makes few."""

import math

from _f2_05 import CODE, w
from bhb.figlib import figure, tint

import numpy as np


def atom(c, x):
    """An atom at x, in inches; its electrons have drifted to the right, away from the nucleus."""
    c.circle((x, 0), 0.42, width=0.9, fill=tint("ink", 0.93))
    c.circle((x + 0.13, 0), 0.27, color=None, fill=tint("ink", 0.75))
    c.point((x, 0), r=1.5)
    c.label((x - 0.27, 0), r"\delta^{+}", pos="center")
    c.label((x + 0.24, 0), r"\delta^{-}", pos="center")


def bumps(x):
    return 0.09 * math.sin(7.0 * x) + 0.03 * math.sin(15.0 * x)


@figure("f2-05-van-der-waals", size=(w(0.9), 2.4),
        alt="On the left, two atoms drawn as round clouds of electrons, close together. In each, the electron cloud"
            " has drifted to one side, giving the atom a small plus end and a small minus end, and the two atoms line"
            " up plus to minus, joined by a faint dotted line. On the right, two molecular surfaces: one with bumps"
            " and hollows, the other with matching hollows and bumps, fitting closely together with many short dotted"
            " contacts along the join. A third shape nearby does not match and makes only one contact.")
def van_der_waals(c):
    # left: two atoms, the electrons of both drifted the same way
    atom(c, 0)
    atom(c, 0.98)
    c.segment((0.42, 0), (0.56, 0), color="accent", width=1.6, dash="dotted")
    c.text((0.49, -0.5), "electrons in step", pos="below")
    # right: two surfaces that match above, two that do not match below
    xs = np.linspace(2.1, 4.1, 70)
    for y, top, words, col in ((0.55, lambda x: bumps(x) + 0.09, "close fit: many contacts", "accent"),
                               (-0.55, lambda x: 0.21 - 0.09 * math.sin(4.2 * x + 0.35), "poor fit: few contacts",
                                "ink")):
        low = [(x, y + bumps(x)) for x in xs]
        up = [(x, y + top(x)) for x in xs]
        for edge, end in ((low, y - 0.25), (up, y + 0.42)):
            c.polygon(edge + [(4.1, end), (2.1, end)], color=None, fill=tint("protein", 0.7))
            c.curve(edge, color="ink", width=1.1)
        gaps = [q[1] - p[1] for p, q in zip(low, up)]
        touch = range(3, 70, 7) if y > 0 else [int(np.argmin(gaps))]
        for k in touch:
            c.segment(low[k], up[k], color="accent", width=1.5, dash="dotted")
        c.text((3.1, y + 0.42 if y > 0 else y - 0.25), words, pos="above" if y > 0 else "below", color=col)
