"""F2, Chapter 13, fig:summary. The chapter in one picture: two equal rates, Q against K, the reply to a push."""

import math

from _f2_13 import CODE, balance, hand, w
from _f2_kit import panels
from bhb.figlib import figure


def rates(c):
    c.path([(-0.65, 0.55), (-0.65, -0.5), (0.68, -0.5)], width=1.0)
    end = math.exp(-3)
    left = [(math.exp(-3 * i / 40) - end) / (1 - end) for i in range(41)]
    c.path([(-0.65 + 0.75 * i / 40, 0.0 + 0.48 * p) for i, p in enumerate(left)] + [(0.62, 0)], color="accent", width=1.5)
    c.path([(-0.65 + 0.75 * i / 40, 0.0 - 0.5 * p) for i, p in enumerate(left)], width=1.5)
    c.point((0.1, 0), color="ink", r=2.2)
    c.text((0.0, 0.36), "forward", pos="center", color="accent")
    c.text((0.05, -0.36), "reverse", pos="center")


def quotient(c):
    c.segment((-0.68, 0), (0.68, 0), width=1.1)
    c.segment((0, -0.18), (0, 0.18), color="accent", width=2.0)
    c.label((0, 0.2), r"K", pos="above", color="accent")
    for k in (-1, 1):
        c.point((0.6 * k, 0), color="ink", r=2.4)
        c.label((0.6 * k, -0.05), r"Q", pos="below")
        c.arrow((0.52 * k, 0.1), (0.08 * k, 0.1), width=1.3)


def push(c):
    left, right = balance(c, 0.08, 0.2, 0.42, 0.1, hang=0.28, foot=0.62, plate=0.18)
    hand(c, left[0] + 0.02, left[1] + 0.03, 0.62)
    c.arrow((-0.2, -0.6), (0.36, -0.6), color="accent", width=1.8)


@figure("f2-13-summary", size=(w(0.95), 2.6),
        alt="Three panels. The left panel, two equal rates, shows a forward rate falling and a reverse rate rising to"
            " meet at a flat line, marked equilibrium. The middle panel, Q and K, shows a number line with a fixed"
            " mark K and a point Q sliding towards it from both sides. The right panel, the reply to a push, shows a"
            " balance beam with a hand pressing one pan and an arrow showing the beam shifting to reduce the push.")
def summary(c):
    panels(c, [("two equal rates", rates, r"at equilibrium the\\rates are equal"), (r"$Q$ and $K$", quotient, r"$Q$ moves\\towards $K$"),
               ("the reply to a push", push, r"shifts to\\reduce the push")], pitch=1.67, high=2.2)
