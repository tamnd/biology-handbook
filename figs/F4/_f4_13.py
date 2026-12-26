"""Helpers shared by the figures of F4, Chapter 13, "Many groups"."""

import math

CODE = "F4"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def strip(c, x, values, y0, y1, vlo, vhi, jitter, color="ink", r=1.6, hollow=False):
    """Draw a column of points at horizontal position x, one for each value, spread sideways by a fixed jitter
    pattern so that equal values do not land on top of each other. The value maps up the page from vlo at y0 to
    vhi at y1."""
    span = y1 - y0
    for k, v in enumerate(values):
        yk = y0 + span * (v - vlo) / (vhi - vlo)
        dx = jitter[k % len(jitter)]
        c.point((x + dx, yk), color=color, r=r, hollow=hollow)


def mean_line(c, x, mean, y0, y1, vlo, vhi, half=0.32, color="accent", width=1.4):
    """Draw a short horizontal line at the group mean, in the column at x."""
    span = y1 - y0
    ym = y0 + span * (mean - vlo) / (vhi - vlo)
    c.segment((x - half, ym), (x + half, ym), color=color, width=width)


def groups(c, xs, data, y0, y1, vlo, vhi, jitter, r=1.5):
    """Draw a strip of points and a mean line for each group. xs is a list of column positions, data a list of
    lists of values."""
    for x, values in zip(xs, data):
        strip(c, x, values, y0, y1, vlo, vhi, jitter, r=r)
        mean_line(c, x, sum(values) / len(values), y0, y1, vlo, vhi)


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
