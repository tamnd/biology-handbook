"""F2, Chapter 11, fig:two-spontaneous. Two spontaneous changes: one gives heat out, one takes heat in."""

import numpy as np

from _f2_11 import CODE, heat_wave, w
from _f2_kit import lines
from bhb.figlib import figure, tint


def pouch(c, x, fill, grain, out):
    """A pouch with its middle at (x, 0), and heat that leaves it or enters it."""
    c.rounded_rect(x - 0.48, -0.32, x + 0.48, 0.32, 0.1, width=1.1, fill=fill)
    for s in (-1, 1):
        c.path([(x + s * 0.41, -0.26), (x + s * 0.41, 0.26)], color="muted", width=0.7, dash="dashed")
    rng, done = np.random.default_rng(3), []
    while len(done) < 32:
        p = np.array([rng.uniform(-0.34, 0.34), rng.uniform(-0.25, 0.25)])
        if min((np.hypot(*(p - q)) for q in done), default=1.0) > 0.07:
            done.append(p)
            c.circle((x + p[0], p[1]), 0.024, fill=grain, color="ink", width=0.4)
    for p, q in (((0, 0.38), (0, 0.78)), ((-0.45, 0.36), (-0.75, 0.68)), ((0.45, 0.36), (0.75, 0.68)),
                 ((-0.54, 0), (-0.98, 0)), ((0.54, 0), (0.98, 0))):
        a, b = (x + p[0], p[1]), (x + q[0], q[1])
        heat_wave(c, *((a, b) if out else (b, a)), amp=0.04)


@figure("f2-11-two-spontaneous", size=(w(0.9), 2.7),
        alt="Two panels side by side. The left panel shows a hand warmer, a small pouch of iron powder, with wavy"
            " heat arrows leaving it into the surroundings and a plus sign for heat out, marked iron rusts,"
            " exothermic, and below it the words goes by itself. The right panel shows an instant cold pack, a pouch"
            " of salt and water, with wavy heat arrows entering it from the surroundings and a minus sign for heat"
            " taken in, marked salt dissolves, endothermic, and below it the words goes by itself. A line between"
            " the panels asks: both run by themselves, so heat out cannot be the whole reason.")
def two_spontaneous(c):
    pouch(c, 0, tint("ink", 0.85), tint("energy", 0.3), True)
    pouch(c, 2.4, tint("water", 0.65), "white", False)
    c.path([(1.2, -1.0), (1.2, 1.05)], color="muted", width=0.7)
    for x, top, words in ((0, "heat out", r"a hand warmer:\\iron rusts, exothermic"),
                          (2.4, "heat in", r"a cold pack:\\salt dissolves, endothermic")):
        c.text((x, 0.83), top, pos="above", color="energy")
        lines(c, (x, -0.4), words, pos="below")
        c.text((x, -0.8), "it goes by itself", pos="below", color="accent")
    c.text((1.2, -1.16), "both go by themselves, so heat out is not the whole reason", pos="below")
