"""M2, Chapter 1, fig:m2-01-heavy-fat. The mice of Schoenheimer and Rittenberg (1936), experiment B."""

import numpy as np
from _m2_01 import inch, lines
from bhb.figlib import bio, figure

EACH, MEAN = [0.97, 1.06, 0.72, 1.00, 1.05], 0.96
LATER = [(2, 0.63), (4, 0.35), (6, 0.13)]


X, Y = 0.38, 1.9  # inches for a day and for one atom percent


def plan(c):
    bio.mouse(c, at=(-0.55, 2.3), long=0.95)
    lines(c, (0.0, 1.85), "24 mice, 5 days|on heavy fat")
    c.arrow((-0.25, 1.6), (-0.5, 1.28), width=1.2)
    c.arrow((0.25, 1.6), (0.5, 1.28), width=1.2)
    lines(c, (-0.6, 0.95), "15 mice:|measured|at once")
    lines(c, (0.6, 0.95), "9 mice:|bread|only")
    c.arrow((0.6, 0.63), (0.6, 0.4), width=1.2)
    lines(c, (0.45, 0.17), "3 measured after|2, 4 and 6 days")


def curve(c, x0):
    def at(t, y):
        return x0 + X * t, Y * y

    c.arrow(at(0, 0), at(6.9, 0), width=1.0)
    c.arrow(at(0, 0), at(0, 1.25), width=1.0)
    for t in (0, 2, 4, 6):
        c.segment(at(t, 0), at(t, -0.025), width=1.0)
        c.label((x0 + X * t, -0.16), f"{t}", pos="center")
    for y in (0.5, 1.0):
        c.segment(at(0, y), at(-0.12, y), width=1.0)
        c.label((x0 - 0.1, Y * y), f"{y}", pos="left")
    k = 0.26  # a day: the best curve through the mean at day 0 and the three later points (least squares)
    t = np.linspace(0, 6.3, 60)
    c.segment(at(0, MEAN), at(6.5, MEAN), color="muted", width=1.2, dash="densely dashed")
    c.path(np.stack([x0 + X * t, Y * MEAN * np.exp(-k * t)], axis=1), color="accent", width=1.4)
    for y in EACH:
        c.circle(at(0, y), 0.035, n=20, fill="white", color="ink", width=0.9, layer=5)
    for x, y in [(0, MEAN), *LATER]:
        c.circle(at(x, y), 0.045, n=20, fill="accent", color="accent", width=0.9, layer=6)
    c.text(at(3.9, 1.06), "if the store were at rest", color="muted")
    c.text((x0 + X * 3, -0.42), "days on bread")
    c.text((x0 + X * 3, 2.45), "heavy hydrogen, atom percent")


@figure(
    "m2-01-heavy-fat",
    size=(5.29, 3.1),
    alt=(
        "Left: a mouse, and the plan of the experiment. 24 mice ate heavy fat for 5 days; 15 were measured at once; 9 went on"
        " with bread, and 3 of them were measured after 2, after 4 and after 6 days. Right: heavy hydrogen in the fatty acids,"
        " in atom percent, against the days on bread. Five open points between 0.72 and 1.06 at day 0, their mean 0.96, then"
        " 0.63, 0.35 and 0.13. A curve falls through the points. A dashed level line shows a store at rest."
    ))
def heavy(c):
    inch(c)
    plan(c)
    curve(c, 1.75)
