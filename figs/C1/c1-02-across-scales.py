"""C1, Chapter 2, fig:across-scales. The same lesson at six sizes of life: diffusion works close up, a flow carries
things far. Not to scale."""

import numpy as np

from bhb.figlib import FULL, figure, tint
from bhb.figlib import bio

from _c1_02 import CODE, LIVING, MEMBRANE, STORE, KEY, FLOW, crooked, flow  # noqa: F401


def bacterium(c, x, y):
    c.rounded_rect(x - 2.2, y - 0.9, x + 2.2, y + 0.9, 0.9, color="ink", width=0.7, fill=tint(LIVING, 0.6))
    c.point((x, y), color=KEY, r=1.4)


def body_cell(c, x, y):
    c.circle((x, y), 1.8, color="ink", width=0.7, fill=tint(LIVING, 0.6))
    c.path([(x - 3.5, y - 2.4), (x + 3.5, y - 2.4)], color=tint("energy", 0.4), width=2.2)       # a capillary


def flat_animal(c, x, y):
    c.spline([(x - 3.5, y), (x - 1.5, y + 1.0), (x + 1.5, y + 1.0), (x + 3.5, y),
              (x + 1.5, y - 1.0), (x - 1.5, y - 1.0)], color="ink", width=0.7, closed=True, fill=tint(STORE, 0.75))


def mammal(c, x, y):
    c.spline([(x - 3, y), (x - 2, y + 1.6), (x + 1.5, y + 1.7), (x + 3, y + 0.6), (x + 3, y - 0.5),
              (x - 3, y - 0.5)], color="ink", width=0.7, closed=True, fill=tint(MEMBRANE, 0.6))
    for lx in (-2, 0, 2):
        c.path([(x + lx, y - 0.5), (x + lx, y - 1.8)], color="ink", width=0.8)


def leaf(c, x, y):
    c.spline([(x - 3.5, y), (x, y + 1.6), (x + 3.5, y), (x, y - 1.6)], color="ink", width=0.7,
             closed=True, fill=tint(LIVING, 0.5))
    c.path([(x - 3.5, y), (x + 3.5, y)], color=LIVING, width=0.6)


def sea(c, x, y):
    t = np.linspace(0, 2 * np.pi, 40)
    c.path([(x - 3.5 + 7 * s / (2 * np.pi), y + 0.8 * np.sin(s)) for s in t], color=tint("water", 0.3), width=1.0)


STOPS = [("protein, bacterium", bacterium, False), ("cell, capillary", body_cell, True),
         ("flat animal", flat_animal, False), ("mammal", mammal, True),
         ("leaf", leaf, True), ("sea current", sea, True)]


@figure("c1-02-across-scales", size=(FULL, 2.6), aspect="equal",
        alt="Six stops on a line of lengths, from left to right: a protein in a bacterium, a body cell beside a "
            "capillary, a small flat animal, a mammal with lungs and heart, a leaf, and a sea with a current. At "
            "each stop a short crooked arrow marks diffusion and a long smooth arrow marks a flow.")
def across_scales(c):
    dx = 15.0
    c.path([(-5, -6), (len(STOPS) * dx - 9, -6)], color="ink", width=0.9, arrow="->")
    c.text((len(STOPS) * dx - 7, -6), "bigger", pos="below", color="muted", size="footnotesize")
    for i, (name, draw, has_flow) in enumerate(STOPS):
        x = i * dx
        draw(c, x, 3)
        crooked(c, (x - 1.4, 0), (x + 1.4, 0), color=KEY, width=0.9, steps=6, wobble=0.14, seed=i)
        if has_flow:
            flow(c, (x - 3, -2.4), (x + 3, -2.4), width=1.1)
        c.text((x, -4.3 if i % 2 == 0 else -5.5), name, pos="center", size="scriptsize")
    bio.not_to_scale(c, (len(STOPS) * dx / 2 - 5.5, -7.6))
