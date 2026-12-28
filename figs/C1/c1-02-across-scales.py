"""C1, Chapter 2, fig:across-scales. The same lesson at six sizes of life: diffusion works close up, a flow carries
things far. Not to scale."""

import numpy as np
from _c1_kit import Part, elephant, inches, lines
from _c1_02 import CODE, DNA, LIVING, MEMBRANE, KEY, crooked, flow  # noqa: F401
from bhb.figlib import FULL, bio, figure, tint

def bacterium(c, x, y):
    c.rounded_rect(x - 2.6, y - 1.0, x + 2.6, y + 1.0, 1.0, color="ink", width=0.8, fill=tint(LIVING, 0.6))
    c.point((x, y), color=KEY, r=1.8)


def body_cell(c, x, y):
    c.circle((x, y + 0.8), 1.7, color="ink", width=0.8, fill=tint(LIVING, 0.6))
    c.circle((x + 0.2, y + 0.9), 0.65, color="ink", width=0.5, fill=tint(DNA, 0.5))
    for s in (-1.35, -2.35):                                        # a capillary, with two red cells in it
        c.path([(x - 3.6, y + s), (x + 3.6, y + s)], color="energy", width=0.9)
    for dx in (-1.8, 1.4):
        c.rounded_rect(x + dx - 0.7, y - 2.1, x + dx + 0.7, y - 1.6, 0.25, color=None, fill=tint("energy", 0.3))


def flat_animal(c, x, y):
    c.spline([(x - 3.5, y), (x - 1.5, y + 1.0), (x + 1.5, y + 1.0), (x + 3.0, y + 0.9), (x + 3.5, y),
              (x + 3.0, y - 0.9), (x + 1.5, y - 1.0), (x - 1.5, y - 1.0)], color="ink", width=0.8, closed=True,
             fill=tint(MEMBRANE, 0.75))
    for s in (-0.35, 0.35):                                         # two eye spots at the head
        c.point((x + 2.6, y + s), r=1.0)


def mammal(c, x, y):
    elephant(c, (x, y - 2.0), 6.6)


def leaf(c, x, y):
    c.spline([(x - 3.2, y), (x, y + 1.6), (x + 3.5, y), (x, y - 1.6)], color="ink", width=0.8,
             closed=True, fill=tint(LIVING, 0.5))
    c.path([(x - 4.0, y), (x + 3.4, y)], color=LIVING, width=0.9)
    for dx in (-1.6, 0, 1.5):                                       # the veins
        for s in (-1, 1):
            c.path([(x + dx, y), (x + dx + 0.8, y + s * 0.95)], color=LIVING, width=0.5)


def sea(c, x, y):
    for dy in (-1.0, 0.0, 1.0):
        c.spline([(x - 3.5 + 0.35 * k, y + dy + 0.28 * np.sin(0.35 * k * 1.8)) for k in range(21)],
                 color=tint("water", 0.2), width=1.1)


STOPS = [("protein in\\\\a bacterium", bacterium, False), ("cell beside\\\\a capillary", body_cell, True),
         ("flat\\\\animal", flat_animal, False), ("mammal", mammal, True),
         ("leaf", leaf, True), ("sea with\\\\a current", sea, True)]


@figure("c1-02-across-scales", size=(FULL, 2.0), aspect="equal",
        alt="Six stops on a line of lengths, from left to right: a protein in a bacterium, a body cell beside a "
            "capillary, a small flat animal, a mammal with lungs and heart, a leaf, and a sea with a current. At "
            "each stop a short crooked arrow marks diffusion and a long smooth arrow marks a flow.")
def across_scales(c):
    inches(c, FULL, 2.0)
    line = 0.34
    c.path([(0.05, line), (5.13, line)], color="ink", width=0.9, arrow="->")
    c.text((5.13, line - 0.03), "bigger", pos="below left", color="muted")
    for i, (name, draw, has_flow) in enumerate(STOPS):
        x = 0.43 + i * 0.862
        c.tick((x, line), (0, 1))
        draw(Part(c, (x, 1.55), 0.1), 0, 0)
        crooked(c, (x - 0.17, 1.15), (x + 0.17, 1.15), color=KEY, width=0.9, steps=7, wobble=0.13, seed=i)
        if has_flow:
            flow(c, (x - 0.32, 0.97), (x + 0.32, 0.97), width=1.2)
        lines(c, (x, 0.66), name)
    bio.not_to_scale(c, (2.4, line - 0.03))
