"""Helpers shared by the figures of F4, Chapter 11, "Two groups"."""

import math

CODE = "F4"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def normal_pdf(x: float) -> float:
    """The standard normal density, mean zero and spread one."""
    return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


def t_pdf(x: float, df: float) -> float:
    """The density of the t distribution with `df` degrees of freedom, centred on zero."""
    c = math.gamma((df + 1) / 2) / (math.sqrt(df * math.pi) * math.gamma(df / 2))
    return c * (1 + x * x / df) ** (-(df + 1) / 2)


def column(c, x, values, y0, y1, vlo, vhi, jitter, color="ink", r=1.6, hollow=False):
    """Draw a column of points at horizontal position x, one for each value, spread sideways by a fixed jitter
    pattern. The value maps up the page from vlo at y0 to vhi at y1. Returns the list of plotted y positions."""
    span = y1 - y0
    ys = []
    for k, v in enumerate(values):
        yk = y0 + span * (v - vlo) / (vhi - vlo)
        dx = jitter[k % len(jitter)]
        c.point((x + dx, yk), color=color, r=r, hollow=hollow)
        ys.append(yk)
    return ys


def mean_line(c, x, mean, y0, y1, vlo, vhi, half=0.45, color="ink", width=1.4):
    """Draw a short horizontal line at the group mean, in the column at x. Returns its y position."""
    span = y1 - y0
    ym = y0 + span * (mean - vlo) / (vhi - vlo)
    c.segment((x - half, ym), (x + half, ym), color=color, width=width)
    return ym
