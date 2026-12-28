"""A1, Chapter 15, fig:a1-15-three-hosts (section 3). The life of Euhaplorchis californiensis in a snail, a fish and a bird."""

import numpy as np

from _a1_06 import fluke
from _a1_15 import CODE, GUEST, MUD, SEA, heron, hornsnail, killifish, oval, say, swimmer, w  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 4
W, H = w(1), 2.2


def ground(c, y=-0.42, water=None):
    if water is not None:
        c.polygon([(-0.63, y), (0.63, y), (0.63, water), (-0.63, water)], fill=SEA, color=None)
        c.segment((-0.63, water), (0.63, water), color="muted", width=0.9)
    c.polygon([(-0.63, -0.75), (0.63, -0.75), (0.63, y), (-0.63, y)], fill=MUD, color=None)


@figure("a1-15-three-hosts", size=(W, H), aspect="equal", panels=PANELS, cols=4,
        alt="Four pictures: a tall snail creeps on mud towards droppings with dark eggs; the snail cut open with many tailed swimmers inside and some outside; a small fish with dark dots"
            " on its brain and two swimmers; a long-legged bird with a fish in its beak and a dark fluke in its gut.")
def strip(a, b, c, d):
    for k in (a, b, c, d):
        k.view(-0.63, 0.63, -0.75, 0.98)
    # eggs on the mud
    ground(a)
    hornsnail(a, -0.18, -0.42, 0.62)
    a.spline([(0.36, -0.42), (0.40, -0.33), (0.48, -0.31), (0.56, -0.35), (0.59, -0.42)], closed=True, fill="white", color="ink", width=0.7)
    for p in ((0.43, -0.385), (0.49, -0.36), (0.53, -0.39)):
        a.circle(p, 0.018, fill=GUEST, color=None, n=12)
    say(a, 0.36, 0.05, "eggs")
    a.path([(0.40, -0.04), (0.47, -0.32)], color="ink", width=0.6)
    a.caption = "bird to snail"
    # inside the snail
    ground(b, -0.42, 0.66)
    place = hornsnail(b, -0.06, -0.42, 0.88, fill="white")
    for t, v, g in ((0.90, 0.35, 20), (0.90, -0.45, -20), (0.72, 0.4, -30), (0.70, -0.4, -10), (0.55, 0.0, -20), (0.42, 0.0, -20), (0.80, -0.02, -25)):
        swimmer(b, *place(t, v), 0.105, angle=g)
    for x, y, g in ((0.40, 0.14, 40), (0.22, 0.36, 60), (0.50, 0.42, 20)):
        swimmer(b, x, y, 0.13, angle=g)
    say(b, 0, 0.84, "swimmers")
    b.caption = "in the snail"
    # the fish
    ground(c, -0.55, 0.66)
    killifish(c, 0.0, 0.05, 1.10)
    swimmer(c, -0.30, 0.46, 0.13, angle=-30)
    swimmer(c, 0.12, 0.50, 0.13, angle=-60)
    say(c, 0.24, 0.84, "cysts")
    c.path([(0.34, 0.75), (0.33, 0.135)], color="ink", width=0.6)
    c.caption = "snail to fish"
    # the bird
    ground(d, -0.55, -0.30)
    heron(d, -0.06, 0.10, 1.05, fish=True)
    fluke(d, -0.10, 0.075, 0.24, color=GUEST, edge="ink", width=0.5)
    say(d, 0.0, 0.84, "grown fluke")
    d.path([(-0.34, 0.75), (-0.17, 0.12)], color="ink", width=0.6)
    d.caption = "fish to bird"
