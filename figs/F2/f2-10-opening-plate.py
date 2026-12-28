"""F2, Chapter 10, fig:opening-plate. Lavoisier's ice calorimeter: a guinea pig and a fire melt the same ice."""

import numpy as np

from _f2_10 import CODE, NUT, flame, w
from _f2_kit import lines
from bhb.figlib import figure, tint


def pail(c, x):
    """A double-walled pail packed with ice, cut open, with a spout and a jar for the melted water under it."""
    shell = [(-0.88, 2.35), (-0.78, 1.15), (-0.14, 0.95), (-0.05, 0.8), (0.05, 0.8), (0.14, 0.95), (0.78, 1.15), (0.88, 2.35)]
    c.polygon([(x + a, b) for a, b in shell], fill=tint("water", 0.85), width=1.1)
    rng, done = np.random.default_rng(4), []
    for _ in range(5000):
        p = np.array([rng.uniform(-0.8, 0.8), rng.uniform(1.12, 2.26)])
        near = min((np.hypot(*(p - q)) for q in done), default=1.0)
        if near > 0.115 and not (abs(p[0]) < 0.63 and p[1] > 1.3) and abs(p[0]) < 0.72 + 0.09 * (p[1] - 1.15):
            done.append(p)
            t = rng.uniform(0, 1.5)
            c.polygon([(x + p[0] + 0.055 * np.cos(t + a), p[1] + 0.055 * np.sin(t + a)) for a in (0, 1.4, 3.2, 4.8)],
                      fill="white", color="water", width=0.6)
    c.polygon([(x - 0.55, 2.35), (x - 0.55, 1.38), (x + 0.55, 1.38), (x + 0.55, 2.35)], fill="white", width=1.0)
    c.rounded_rect(x - 0.93, 2.35, x - 0.12, 2.42, 0.02, fill="light", width=0.8)
    c.rounded_rect(x + 0.12, 2.35, x + 0.93, 2.42, 0.02, fill="light", width=0.8)
    for y in (0.7, 0.58):
        c.circle((x, y), 0.022, fill="water", color=None)
    c.polygon([(x - 0.33, 0.01), (x + 0.33, 0.01), (x + 0.33, 0.36), (x - 0.33, 0.36)], fill=tint("water", 0.5), color=None)
    c.path([(x - 0.33, 0.5), (x - 0.33, 0), (x + 0.33, 0), (x + 0.33, 0.5)], width=1.0)
    for y in (0.12, 0.24, 0.36):
        c.segment((x + 0.23, y), (x + 0.33, y), width=0.6)
    for a, b, r in ((-0.1, 2.62, 0.09), (0.04, 2.7, 0.11), (0.16, 2.6, 0.08), (0.02, 2.56, 0.07)):
        c.circle((x + a, b), r, fill=tint("ink", 0.88), color=None)
    c.label((x, 2.82), r"\mathrm{CO_2}", pos="above")


def guinea_pig(c, x, y):
    """A guinea pig, seen from the side, with its feet at the height y."""
    at = lambda pts: [(x + a, y + b) for a, b in pts]
    for a in (-0.22, 0.17):
        c.polygon(at([(a, 0.06), (a - 0.05, 0), (a + 0.05, 0), (a + 0.07, 0.06)]), fill=NUT, width=0.8)
    c.spline(at([(-0.42, 0.17), (-0.36, 0.27), (-0.27, 0.34), (-0.1, 0.38), (0.15, 0.4), (0.33, 0.3), (0.36, 0.16),
                 (0.28, 0.05), (0, 0.03), (-0.2, 0.05), (-0.36, 0.1)]), closed=True, fill=NUT, width=1.0)
    c.spline(at([(-0.2, 0.34), (-0.13, 0.38), (-0.09, 0.3), (-0.14, 0.24)]), closed=True, fill="white", width=0.8)
    c.point((x - 0.29, y + 0.24), color="ink", r=1.4)


@figure("f2-10-opening-plate", size=(w(1), 3.5),
        alt="Two drawings side by side, joined to one row of melted water below. On the left, a guinea pig sits in a"
            " basket inside a double-walled metal pail packed with ice. On the right, a small heap of charcoal burns"
            " in the same kind of ice pail. Both pails drip melted water into a measuring jar below, and both give"
            " off a puff of carbon dioxide at the top. The two jars hold about the same amount of water, showing that"
            " the animal and the fire gave out about the same heat for the same carbon dioxide.")
def opening_plate(c):
    left, right = -1.65, 1.65
    pail(c, left)
    pail(c, right)
    c.polygon([(left - 0.5, 1.62), (left - 0.44, 1.42), (left + 0.44, 1.42), (left + 0.5, 1.62)], fill="#e8d3ad", width=0.9)
    for a in np.linspace(-0.4, 0.4, 7):
        c.segment((left + a, 1.43), (left + a * 1.08, 1.61), color="muted", width=0.6)
    guinea_pig(c, left, 1.6)
    for a, b in ((-0.22, 0), (-0.02, 0), (0.18, 0), (-0.12, 0.12), (0.08, 0.12)):
        c.polygon([(right + a - 0.09, 1.42 + b), (right + a + 0.1, 1.41 + b), (right + a + 0.08, 1.53 + b), (right + a - 0.05, 1.55 + b)],
                  fill=tint("ink", 0.25), width=0.7)
    flame(c, right - 0.02, 1.62, 0.55)
    flame(c, right - 0.2, 1.5, 0.3)
    flame(c, right + 0.17, 1.5, 0.32)
    lines(c, (0, 2.68), r"the same\\carbon dioxide")
    c.text((0, 1.85), "ice")
    for s in (-1, 1):
        c.segment((s * 0.32, 1.85), (s * 0.94, 1.85), color="muted", width=0.6)
    lines(c, (0, 0.22), r"about the same\\amount of melted water,\\so about the same heat", color="accent")
    c.text((left, -0.05), "a living body", pos="below")
    c.text((right, -0.05), "a fire", pos="below")
