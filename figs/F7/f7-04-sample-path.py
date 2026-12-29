"""F7, Chapter 4, fig:f7-04-sample-path. Where a sample comes from and what travels with it."""

import math

import numpy as np
from _f7_04 import CODE, SHADE, WOOD, box, card, flask, inch, lines, person, say, sheet, tube  # noqa: F401
from bhb.figlib import figure, tint

GREEN = "#9CCB8E"


def mouse(c, x, y):
    c.spline([(x + 0.28, y + 0.05), (x + 0.42, y + 0.02), (x + 0.48, y + 0.12), (x + 0.58, y + 0.1)], color="ink", width=1.2)
    body = [(-0.32, 0.06), (-0.2, 0.18), (-0.02, 0.29), (0.18, 0.27), (0.3, 0.13), (0.26, 0.0), (0.0, -0.02), (-0.2, 0.0)]
    c.spline([(x + u, y + v) for u, v in body], closed=True, fill=SHADE, color="ink", width=1.1)
    c.circle((x - 0.12, y + 0.24), 0.075, fill="white", color="ink", width=1.0)
    c.circle((x - 0.22, y + 0.11), 0.014, fill="ink", color="ink", width=0.4)


def globe(c, x, y, r=0.2):
    c.circle((x, y), r, fill="#CFE2F0", color="ink", width=1.0)
    t = np.linspace(-math.pi / 2, math.pi / 2, 15)
    for k in (-0.5, 0.5):
        c.spline([(x + k * r * math.cos(a), y + r * math.sin(a)) for a in t], color="ink", width=0.6)
    for v in (-0.5, 0, 0.5):
        h = math.sqrt(1 - v * v) * r
        c.segment((x - h, y + v * r), (x + h, y + v * r), color="ink", width=0.6)


def leaf(c, x, y):
    out = [(0, 0), (0.12, 0.1), (0.14, 0.24), (0.06, 0.38), (0, 0.46), (-0.06, 0.38), (-0.14, 0.24), (-0.12, 0.1)]
    c.spline([(x + u, y + v) for u, v in out], closed=True, fill=GREEN, color="ink", width=1.0)
    c.segment((x, y - 0.1), (x, y + 0.4), color="ink", width=0.9)
    for v in (0.1, 0.21):
        for s in (-1, 1):
            c.segment((x, y + v), (x + 0.085 * s, y + v + 0.08), color="ink", width=0.6)


def gate(c, x, y):
    for u in (-0.3, 0.3):
        c.segment((x + u, y - 0.36), (x + u, y + 0.36), color="ink", width=3.0)
    c.segment((x - 0.38, y + 0.36), (x + 0.38, y + 0.36), color="ink", width=3.0)
    sheet(c, x, y + 0.02, 1.05)


@figure(
    "f7-04-sample-path",
    size=(5.29, 3.5),
    alt=(
        "A path from left to right. On the left stand three sources one above the other: a person, a mouse and a leaf "
        "beside a globe. From each an arrow leads through a gate with a sheet of paper to a tube with a label in the "
        "middle. From the tube one arrow leads to a laboratory bench, and a second leads to a second tube in another "
        "laboratory. The same sheet of paper hangs on both tubes."
    ))
def sample_path(c):
    inch(c)
    rows = (2.42, 1.22, 0.02)
    person(c, (0.4, rows[0] - 0.4), 0.86, arm=-60)
    mouse(c, 0.36, rows[1] - 0.12)
    leaf(c, 0.2, rows[2] - 0.2)
    globe(c, 0.62, rows[2] + 0.02)
    for y, words in zip(rows, ("a person", "an animal", "a country"), strict=True):
        say(c, 0.4, y - 0.55, words)
        gate(c, 1.56, y)
        c.arrow((0.98, y), (1.18, y), color="accent", width=1.4)
        c.arrow((1.94, y), (2.42, 1.22 + (y - 1.22) * 0.42), color="accent", width=1.4)
    tube(c, 2.74, 0.68, 1.15)
    c.path([(2.88, 1.6), (3.02, 1.52)], color="ink", width=0.8)
    sheet(c, 3.12, 1.32, 0.9)
    # the bench here, and the other laboratory
    card(c, 3.86, 1.62, 5.24, 2.98)
    box(c, 3.98, 2.1, 5.12, 2.2, fill=WOOD)
    for u in (4.06, 4.98):
        box(c, u, 1.74, u + 0.07, 2.1, fill=WOOD)
    flask(c, 4.55, 2.2, 1.15)
    say(c, 4.55, 1.42, "this laboratory")
    card(c, 3.86, -0.18, 5.24, 1.18)
    tube(c, 4.32, 0.02, 1.0)
    c.path([(4.44, 0.82), (4.62, 0.74)], color="ink", width=0.8)
    sheet(c, 4.76, 0.54, 0.95)
    say(c, 4.55, -0.38, "another laboratory")
    c.arrow((3.38, 1.6), (3.8, 2.0), color="accent", width=1.4)
    c.arrow((3.38, 1.04), (3.8, 0.7), color="accent", width=1.4)
