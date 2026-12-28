"""Helpers shared by the figures of F4, Chapter 13, "Many groups"."""

import math

CODE = "F4"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


JITTER = (-0.08, 0.14, -0.14, 0.08, -0.02)     # sideways places of the five plants of a group: equal values stay apart


def groups(f, data, r=1.9):
    """The plants of each group, one dot for each, and a line at the mean of the group, in the frame f. The groups
    stand at x = 1, 2, 3, ... and the heights go to the frame as they are."""
    for x, values in enumerate(data, start=1):
        mean = sum(values) / len(values)
        f.c.segment(f(x - 0.3, mean), f(x + 0.3, mean), color="accent", width=1.4)
        for dx, v in zip(JITTER, values, strict=True):
            f.c.point(f(x + dx, v), r=r)


def f_pdf(d1, d2):
    """The density of the F distribution with d1 and d2 degrees of freedom, as a function of x > 0."""
    def beta(a, b):
        return math.gamma(a) * math.gamma(b) / math.gamma(a + b)

    const = (d1 / d2) ** (d1 / 2) / beta(d1 / 2, d2 / 2)

    def f(x):
        if x <= 0:
            return 0.0
        return const * x ** (d1 / 2 - 1) * (1 + d1 / d2 * x) ** (-(d1 + d2) / 2)

    return f
