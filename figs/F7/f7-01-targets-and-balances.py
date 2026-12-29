"""F7, Chapter 1, fig:f7-01-targets-and-balances. Noise and lean on a target, and in the readings of two balances."""

import numpy as np
from _f7_01 import CODE, inch, mean, say  # noqa: F401
from bhb.figlib import figure

A = (10.21, 9.85, 10.02, 9.83, 10.09)
B = (10.31, 10.29, 10.30, 10.32, 10.28)
R = 0.62


def shots(seed, spread, off):
    """Twelve shots with their middle exactly at `off`, no two on top of each other."""
    rng = np.random.default_rng(seed)
    while True:
        p = rng.normal(0, spread, (12, 2))
        p = p - p.mean(axis=0) + np.asarray(off)
        d = np.linalg.norm(p[:, None] - p[None], axis=2) + 9 * np.eye(12)
        if d.min() > 0.062 and np.linalg.norm(p, axis=1).min() > 0.08 and np.linalg.norm(p, axis=1).max() < R - 0.04:
            return p


@figure(
    "f7-01-targets-and-balances",
    size=(5.33, 3.4),
    alt=(
        "Panel a: on the left target twelve shots are scattered around the middle, on the right one they sit in a tight "
        "clump to the upper right. Panel b: a line from 9.7 to 10.5 grams with five points for each balance. Balance A: "
        "from 9.83 to 10.21, with the mean on 10.00. Balance B: from 10.28 to 10.32, with the mean at 10.30. A dashed "
        "line marks the known weight of 10.00 grams."
    ))
def targets(c):
    inch(c)
    for x, seed, spread, off, words in ((1.45, 3, 0.24, (0, 0), "noise"), (3.65, 5, 0.065, (0.24, 0.24), "lean")):
        for k, r in enumerate((R, 0.47, 0.32, 0.17)):
            c.circle((x, 2.0), r, fill="white" if k % 2 == 0 else "#F1F1F1", color="muted", width=0.8)
        c.circle((x, 2.0), 0.03, fill="ink", color=None)
        for p in shots(seed, spread, off):
            c.circle((x + p[0], 2.0 + p[1]), 0.03, fill="accent", color="white", width=0.4)
        say(c, x, 2.0 - R - 0.16, words)
    say(c, 0.2, 2.0 + R - 0.1, "(a)")
    # two balances
    x0, wide = 0.95, 4.0

    def at(g):
        return x0 + wide * (g - 9.7) / 0.8

    c.segment((at(9.7), 0), (at(10.5), 0), width=0.9)
    for k in range(9):
        g = 9.7 + 0.1 * k
        c.tick((at(g), 0), (0, 1))
        c.label((at(g), 0), f"{g:.1f}", pos="below", gap=3, size="footnotesize", tick=True)
    c.segment((at(10), 0), (at(10), 0.86), width=1.1, dash="dashed")
    say(c, at(10), 0.96, "the known weight")
    for y, v, words in ((0.6, A, "balance A"), (0.25, B, "balance B")):
        say(c, x0 - 0.1, y, words, pos="left", gap=0)
        c.segment((at(9.72), y), (at(10.48), y), color="light", width=0.7)
        for g in v:
            c.circle((at(g), y), 0.033, fill="accent", color="white", width=0.4)
        c.polygon([(at(mean(v)), y + 0.05), (at(mean(v)) - 0.05, y + 0.14), (at(mean(v)) + 0.05, y + 0.14)], fill="ink", color="ink", width=0.4)
    say(c, at(10.1), -0.36, "grams")
    say(c, 0.2, 0.96, "(b)")
