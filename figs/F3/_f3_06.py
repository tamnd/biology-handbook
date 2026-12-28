"""Helpers of the figures of F3, Chapter 6, "Acids and bases, again"."""

import numpy as np
from _f3_kit import Mol

PKA = r"p$K_\mathrm{a}$"


def part(c, m, p, q, side=1, color="accent"):
    """A bond of one and a half: a line, and a dashed line beside it at the left of the way from p to q (side=1)."""
    t = (m[q] - m[p]) / np.linalg.norm(m[q] - m[p])
    n = side * 0.045 * np.array([-t[1], t[0]])
    c.path([m[p] + 0.03 * t + n, m[q] - 0.1 * t + n], color=color, width=1.1, dash="dashed")


def acetate(c, at, b=0.36, letters=True, **kw):
    """The real acetate ion: two equal bonds to the oxygens, each with half of the charge."""
    m = Mol(
        c,
        at,
        "C1:H3C 0,0; C2 C1 0; O1:O C2 60; O2:O C2 -60" if letters else "C1 0,0; C2 C1 0; O1:O C2 60; O2:O C2 -60",
        b=b,
        width=1.2,
        **kw,
    )
    part(c, m, "C2", "O1", 1)
    part(c, m, "C2", "O2", -1)
    for o, s in (("O1", 1), ("O2", -1)):
        c.label(m[o] + (0.07, 0.03 * s), r"\delta^{-}", pos="right", color="accent", gap=0)
    return m
