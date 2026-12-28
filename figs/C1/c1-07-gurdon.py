"""C1, Chapter 7, fig:gurdon (01-two-cells-one-book.md). The nuclear transfer of Gurdon 1962: the egg's own nucleus is
destroyed, a nucleus from a gut cell of a feeding tadpole is pushed in, and in a few cases the egg grows into a frog.
The frog is Xenopus laevis; at least 7 in 100 gut nuclei gave a feeding tadpole (gurdon1962). The paper's own figures
are not copied. A drawing of our own, not to scale."""

import numpy as np

from _c1_kit import Part, inches, lines
from bhb.figlib import FULL, bio, figure, tint
from _c1_07 import DNA, READ, SKIN


CODE = "C1"
PANELS = 4   # the four steps of the nuclear transfer (K011)


def tadpole(c, at, long):
    """A tadpole from the side: a round front with an eye, and a long tail with its fin."""
    x, y = at
    s = long

    def q(pts):
        return [(x + a * s, y + b * s) for a, b in pts]
    c.spline(q([(0.36, 0), (0.6, 0.12), (0.85, 0.1), (1, 0), (0.85, -0.1), (0.6, -0.1)]), color="ink", width=0.7,
             closed=True, fill=tint("ink", 0.88))
    c.spline(q([(0.4, 0.02), (0.65, 0.03), (0.97, 0)]), color="ink", width=0.7)
    c.spline(q([(0, 0), (0.08, 0.13), (0.26, 0.17), (0.42, 0.08), (0.46, 0), (0.42, -0.1), (0.24, -0.16), (0.08, -0.12)]),
             color="ink", width=0.9, closed=True, fill=tint("ink", 0.7))
    c.circle(q([(0.12, 0.05)])[0], 0.022 * s, fill="ink", color=None)


@figure("c1-07-gurdon", size=(FULL, 2.35), alt="Four steps. A frog egg has its own nucleus destroyed by ultraviolet light. A fine pipette lifts a nucleus "
            "from a gut cell of a feeding tadpole. The nucleus is pushed into the egg. The egg divides and grows into a "
            "swimming tadpole and then an adult frog.")
def gurdon(c):
    inches(c, FULL, 2.35)
    xs, y, r = (0.6, 1.86, 3.12, 4.4), 1.2, 0.36
    for k, x in enumerate(xs):
        c.text((x, 2.1), str(k + 1), pos="center", color="muted")

    def egg(x):
        c.circle((x, y), r, fill=tint(SKIN, 0.88), color=SKIN, width=1.3)
    # 1: ultraviolet light destroys the egg's own nucleus.
    egg(xs[0])
    c.circle((xs[0], y), 0.11, fill=tint(DNA, 0.6), color=DNA, width=1.0)
    for s in (-1, 1):
        c.segment((xs[0] - 0.13, y - 0.13 * s), (xs[0] + 0.13, y + 0.13 * s), color="ink", width=1.4)
    for dx in (-0.13, 0, 0.13):
        t = np.linspace(0, 1, 40)
        c.path(np.stack([xs[0] + dx + 0.025 * np.sin(2 * np.pi * 4 * t) * (t < 0.9), 1.84 - 0.38 * t], axis=1),
               color=READ, width=0.9)
    c.text((xs[0] + 0.2, 1.75), "ultraviolet", pos="right", gap=0, color=READ)
    # 2: a pipette lifts a nucleus out of a cell of the lining of the gut, with its brush border.
    x = xs[1]
    c.rounded_rect(x - 0.2, y - r, x + 0.2, y + r, 0.05, fill=tint("ink", 0.92), color="ink", width=1.0)
    for dx in np.linspace(-0.17, 0.17, 9):
        c.segment((x + dx, y + r), (x + dx, y + r + 0.09), color="ink", width=0.8)

    def pipette(tip):
        d = np.array([np.cos(np.radians(35)), np.sin(np.radians(35))])
        n = np.array([-d[1], d[0]])
        tip = np.array(tip)
        for s in (-1, 1):
            c.polyline([tip + 0.05 * s * n, tip + 0.3 * d + 0.06 * s * n, tip + 0.62 * d + 0.1 * s * n], color="ink",
                       width=1.0)

    def donor(p):
        c.circle(p, 0.1, fill=tint(READ, 0.5), color=READ, width=1.0)
    donor((x, y - 0.12))
    pipette((x + 0.1, y - 0.06))
    # 3: that nucleus goes into the egg.
    egg(xs[2])
    pipette((xs[2] + 0.1, y + 0.02))
    donor((xs[2] - 0.02, y - 0.05))
    # 4: the egg divides, and in a few cases a tadpole and then a frog grow.
    x = xs[3]
    for a, b in ((-1, 1), (1, 1), (-1, -1), (1, -1)):
        c.circle((x - 0.42 + 0.1 * a, y + 0.1 * b), 0.115, fill=tint(SKIN, 0.88), color=SKIN, width=1.0)
    c.arrow((x - 0.14, y), (x + 0.02, y), color="ink", width=0.9)
    tadpole(c, (x + 0.08, y), 0.62)
    c.arrow((x + 0.36, y - 0.13), (x + 0.36, y - 0.29), color="ink", width=0.9)
    bio.frog(Part(c, (x + 0.36, y - 0.58), 1), long=0.36, angle=90, level=1)
    for x, words in zip(xs, (r"egg nucleus\\destroyed", r"nucleus from\\a gut cell", r"nucleus\\pushed in")):
        lines(c, (x, 0.5), words)
    lines(c, (xs[3] - 0.36, 0.5), r"7 in 100:\\a tadpole", align="center")
    c.text((xs[3] + 0.36, 0.2), "frog", pos="center")
