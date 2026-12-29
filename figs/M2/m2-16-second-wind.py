"""M2, Chapter 16, fig:m2-16-second-wind. Lactate that does not rise, and the fuels that enter after the block."""

import numpy as np
from _m2_16 import bar, bend, inch, lines
from bhb.figlib import figure

U = 0.135  # inches for 1 mmol/L
REST, MAX = 0.62, 1.55  # the places of the two columns


def chart(c):
    c.path([(0.3, 2.5), (0.3, 0.45), (1.95, 0.45)], color="ink", width=0.8)
    for v in (0, 5, 10, 15):
        c.segment((0.25, 0.45 + U * v), (0.3, 0.45 + U * v), width=0.8)
        c.label((0.2, 0.45 + U * v), f"{v}", pos="left")

    def y(v):
        return 0.45 + U * v

    c.path([(REST, y(1.3)), (MAX, y(11.7))], color="ink", width=1.3)
    for x, m, s in ((REST, 1.3, 0.45), (MAX, 11.7, 3.3)):
        c.segment((x, y(m - s)), (x, y(m + s)), width=0.9)
        for v in (m - s, m + s):
            c.segment((x - 0.04, y(v)), (x + 0.04, y(v)), width=0.9)
        c.circle((x, y(m)), 0.045, n=24, fill="ink", width=0.8, layer=5)
    for a, b in ((0.8, 0.9), (1.1, 1.0)):
        c.path([(REST + 0.08, y(a)), (MAX + 0.08, y(b))], color="accent", width=1.2)
        for x, v in ((REST + 0.08, a), (MAX + 0.08, b)):
            c.circle((x, y(v)), 0.038, n=24, fill="accent", color="accent", width=0.8, layer=5)
    lines(c, (0.72, y(9.6)), "eight people|without it")
    lines(c, (1.32, y(3.0)), "two with it", color="accent")
    c.text((REST, 0.3), "at rest")
    c.text((MAX, 0.3), "at most")
    lines(c, (1.05, 2.74), "(a)~lactate in blood,|mmol/L")


def stage(c, y, name, open_ways):
    """One row: glycogen, glucose phosphate, acetyl-CoA, carbon dioxide."""
    x = (2.62, 3.58, 4.44, 5.06)
    q = np.array([x[0], y])
    for a in range(0, 360, 45):
        d = np.array([np.cos(np.radians(a + 20)), np.sin(np.radians(a + 20))])
        e = np.array([-d[1], d[0]])
        c.path([q, q + 0.1 * d, q + 0.17 * d + 0.035 * e], color="wall", width=1.0)
        c.segment(q + 0.1 * d, q + 0.17 * d - 0.035 * e, color="wall", width=1.0)
    for p in x[1:3]:
        c.circle((p, y), 0.06, n=24, fill="ink", width=0.8)
    c.arrow((x[0] + 0.22, y), (x[1] - 0.1, y), width=1.0, color="muted")
    bar(c, ((x[0] + x[1]) / 2 + 0.02, y))
    for p, r in zip(x[1:3], x[2:4], strict=True):
        c.arrow((p + 0.1, y), (r - 0.12, y), width=1.8 if open_ways else 0.7)
    chem = r"\mathrm{CO_2}"
    c.label((x[3] + 0.04, y), chem, pos="center")
    for p in x[1:3]:
        bend(c, (p - 0.28, y + 0.42), (p - 0.02, y + 0.11), -0.05, color="accent", width=1.8 if open_ways else 0.7)
    lines(c, (2.3, y + 0.86), name, pos="right")


def strip(c):
    stage(c, 1.95, "(b)~the first minutes", False)
    stage(c, 0.5, "(c)~after 8 to 12 minutes", True)
    for y in (1.95, 0.5):
        c.text((3.22, y + 0.53), "blood glucose", color="accent")
        c.text((4.36, y + 0.53), "fatty acids", color="accent")
        c.text((2.62, y - 0.32), "glycogen")
        c.text((4.52, y - 0.22), "acetyl-CoA")


@figure(
    "m2-16-second-wind",
    size=(5.35, 3.0),
    alt=(
        "(a) Lactate in the blood at rest and at the hardest work, in mmol/L. The mean of eight people without McArdle disease goes"
        " from 1.3 to 11.7; two people with it go from 0.8 to 0.9 and from 1.1 to 1.0. (b) and (c) The way of the fuel in a muscle"
        " with a bar after glycogen. Blood glucose enters after the bar, fatty acids enter at acetyl-CoA, and carbon dioxide leaves."
        " In the first minutes these two ways are thin; after 8 to 12 minutes they are wide."
    ))
def wind(c):
    inch(c)
    chart(c)
    strip(c)
