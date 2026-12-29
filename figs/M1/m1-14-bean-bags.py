"""M1, Chapter 14, fig:m1-14-bean-bags. Two bags of beans that stand for one active site, and the curves of the same model
with no blocker and with a blocker at twice its inhibition constant."""

import math

import numpy as np
from _m1_14 import INH, SUB, Graph, inch, lines
from bhb.figlib import figure, tint

WHITE, RED, BLACK = "white", "series5", "ink"


def bean(c, x, y, angle, fill):
    t = np.linspace(0, 2 * math.pi, 28, endpoint=False)
    u, v = 0.066 * np.cos(t), 0.040 * np.sin(t) - 0.018 * np.exp(-((np.cos(t) / 0.45) ** 2)) * (np.sin(t) > 0)
    a = math.radians(angle)
    c.polygon(np.stack([x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a)], 1), fill=fill,
              color="ink", width=0.6)


def bag(c, x, y, counts, seed, wide):
    """A cloth bag, open at the top, with its beans in rows; counts is white, red, black."""
    h = 0.80
    c.spline([(x - 0.62 * wide, y + h), (x - 0.72 * wide, y + 0.5 * h), (x - 0.70 * wide, y + 0.05), (x - 0.5 * wide, y - 0.04),
              (x + 0.5 * wide, y - 0.04), (x + 0.70 * wide, y + 0.05), (x + 0.72 * wide, y + 0.5 * h), (x + 0.62 * wide, y + h)],
             color="ink", width=1.0, fill=tint("membrane", 0.88))
    rng = np.random.default_rng(seed)
    kinds = [WHITE] * counts[0] + [RED] * counts[1] + [BLACK] * counts[2]
    rng.shuffle(kinds)
    per = 8
    for i, k in enumerate(kinds):
        row, col = divmod(i, per)
        n = min(per, len(kinds) - row * per)
        bean(c, x + (col - (n - 1) / 2) * 0.155 + rng.uniform(-0.008, 0.008), y + 0.065 + row * 0.125,
             rng.uniform(-22, 22), k)


@figure("m1-14-bean-bags", size=(5.29, 2.95),
        alt="Panel a: two bags of beans. The upper one holds 10 white and 10 red beans, the lower one the same and 20 black"
            " beans. Panel b: the rate as a share of the greatest rate against the amount of substrate, from 0 to 10 times"
            " the Michaelis constant. The blue curve with no blocker passes one half at 1. The orange dashed curve with a"
            " blocker passes one quarter at 1 and one half at 3. Both rise towards the same top.")
def draw(c):
    inch(c)
    bag(c, 0.95, 1.50, (10, 10, 0), 3, 1.0)
    bag(c, 0.95, 0.20, (10, 10, 20), 5, 1.0)
    lines(c, (0.95, 1.42), "red: 10 of 20", pos="below", gap=1)
    lines(c, (0.95, 0.12), "red: 10 of 40", pos="below", gap=1)
    lines(c, (0.95, -0.42), "(a) what the bags hold", pos="center")
    g = Graph(c, 2.55, 1.85, (0, 10), (0, 1), (0, 1, 3, 5, 10), (0, 0.25, 0.5, 0.75, 1), at=(2.60, 0.32),
              xlabel="substrate, in units of $K_\\mathrm{M}$")
    s = np.linspace(0, 10, 160)
    c.path([g(v, v / (v + 1)) for v in s], color=SUB, width=1.7)
    c.path([g(v, v / (v + 3)) for v in s], color=INH, width=1.7, dash="dashed")
    c.point(g(1, 0.5), color=SUB, r=2.4)
    c.point(g(1, 0.25), color=INH, r=2.4)
    c.point(g(3, 0.5), color=INH, r=2.4)
    lines(c, g(10, 0.945), "no blocker", pos="above left", color=SUB, gap=0)
    lines(c, g(10, 0.70), "with blocker", pos="below left", color=INH, gap=0)
    c.text((2.30, 2.25), r"rate, share of $V_\mathrm{max}$", pos="above right", size="small", gap=0)
    lines(c, (3.87, -0.42), "(b) the same model as curves", pos="center")
