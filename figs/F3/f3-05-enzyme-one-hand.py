"""F3, Chapter 5, fig:f3-05-enzyme-one-hand. The right enantiomer sets three groups on three sites; its mirror form
sets two.

Exchange of two groups on a stereocentre gives the mirror form, so the right picture has the square and the hydrogen
exchanged.
"""

import math

import numpy as np
from _f3_kit import CODE, Part, f, inch, lines  # noqa: F401
from bhb.figlib import figure, tint


@figure("f3-05-enzyme-one-hand",
    size=(5.29, 2.6),
    alt="Two scenes. In each a block at the bottom is the enzyme surface, with three binding sites shaped as"
    " a circle, a triangle and a square. Above sits a molecule with three matching groups on one carbon."
    " On the left all three groups rest on their matching sites and the molecule binds. On the right the"
    " molecule is the mirror image, turned so that two groups match; the third group, the square, points"
    " up and cannot reach its site, so it does not bind.")
def enzyme_one_hand(c):
    inch(c)

    def group(p, q, kind, color):
        x, y = q
        if kind == "circle":
            p.circle(q, 0.12, fill=tint(color, 0.45), color="ink", width=1.0)
        elif kind == "triangle":
            p.polygon(
                [(x - 0.14, y + 0.1), (x + 0.14, y + 0.1), (x, y - 0.14)],
                fill=tint(color, 0.45),
                color="ink",
                width=1.0,
            )
        else:
            p.polygon(
                [(x - 0.11, y - 0.11), (x + 0.11, y - 0.11), (x + 0.11, y + 0.11), (x - 0.11, y + 0.11)],
                fill=tint(color, 0.45),
                color="ink",
                width=1.0,
            )

    for x, good in ((1.2, True), (4.0, False)):
        p = Part(c, (x, 0))
        top = -0.38
        p.path(
            [
                (-0.95, top),
                (-0.7, top),
                *[
                    (-0.55 + 0.15 * math.cos(t), top + 0.02 + 0.15 * math.sin(t))
                    for t in np.linspace(math.pi, 2 * math.pi, 14)
                ],
                (-0.4, top),
                (-0.19, top),
                (0, top - 0.2),
                (0.19, top),
                (0.41, top),
                (0.41, top - 0.14),
                (0.69, top - 0.14),
                (0.69, top),
                (0.95, top),
                (0.95, top - 0.48),
                (-0.95, top - 0.48),
            ],
            closed=True,
            fill=tint("protein", 0.72),
            color="ink",
            width=1.0,
        )
        y = -0.36 if good else -0.24
        square, h = ((0.55, y), (0, 0.72)) if good else ((0, 0.72), (0.55, y))
        for q in ((-0.55, y), (0, y), (0.55, y), (0, 0.72)):
            p.segment((0, 0.22), q, width=1.3)
        group(p, (-0.55, y), "circle", "dna")
        group(p, (0, y), "triangle", "energy")
        group(p, square, "square", "signal")
        p.circle(h, 0.1, fill="white", color=None)
        p.label(h, f("H"), pos="center")
        p.point((0, 0.22), color="accent", r=3.0)
        c.text(
            (x, -0.93),
            "one hand fits: binds" if good else "the mirror form: does not bind",
            pos="below",
            color="accent" if good else "ink",
        )
        c.text((x, top - 0.38), "enzyme", pos="center")
    lines(c, (4.35, 0.62), "this group|cannot reach its site", pos="right", align="left", gap=0, color="muted")
