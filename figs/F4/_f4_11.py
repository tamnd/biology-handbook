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


def frame(c, xr, yr, xname="", yname="", xticks=(), yticks=(), xticklabels=None, xgap=16.0, over=(0.04, 0.07)):
    """The axes of a plot in the units of the data: the x axis at the bottom of the range yr and the y axis at the
    left of xr. The names are math labels; xgap is how far (points) the name of the x axis is under the axis, and over
    is how far the arrows go past the range, as a share of it."""
    from bhb.figlib import physics as ph
    (x0, x1), (y0, y1) = xr, yr
    ox, oy = over[0] * (x1 - x0), over[1] * (y1 - y0)
    ph.Frame(c, xr, yr).axes("", "", xticks=xticks, yticks=yticks, xticklabels=xticklabels, grid=False, over=(ox, oy))
    if xname:
        c.label(((x0 + x1) / 2, y0), xname, pos="below", gap=xgap)
    if yname:
        c.label((x0, y1 + oy), yname, pos="above", gap=2)


def gap_arrow(c, x, lo, hi):
    """A double arrow at x between the levels lo and hi."""
    c.path([(x, lo), (x, hi)], color="accent", width=1.0, arrow="<->")


def column(c, x, values, jitter, color="ink", r=1.8):
    """Draw a column of points at the horizontal position x, one for each value in the units of the data, spread
    sideways by a fixed jitter pattern."""
    for k, v in enumerate(values):
        c.point((x + jitter[k % len(jitter)], v), color=color, r=r)


def welch_t(a, b):
    """The t statistic of the chapter (Welch's form): the gap between the means of b and a over its standard error."""
    ma, mb = sum(a) / len(a), sum(b) / len(b)
    va = sum((v - ma) ** 2 for v in a) / (len(a) - 1)
    vb = sum((v - mb) ** 2 for v in b) / (len(b) - 1)
    return (mb - ma) / math.sqrt(va / len(a) + vb / len(b))


# The two columns of a comparison of groups: the control at XC, the treated at XT, the arrow of the gap at XG.
XC, XT, XG = 0.5, 2.75, 1.1


def two_groups(c, ctrl, treat, jitter):
    """Two columns of points on a scale from 0 to 20. The line of each mean reaches the arrow of the gap between the
    columns. Return the two means."""
    frame(c, (0, 3.3), (0, 20), yname=r"\text{measurement}", yticks=(0, 10, 20))
    mc, mt = sum(ctrl) / len(ctrl), sum(treat) / len(treat)
    c.segment((XC - 0.3, mc), (XG + 0.12, mc), color="muted", width=1.4)
    c.segment((XG - 0.12, mt), (XT + 0.3, mt), color="ink", width=1.4)
    gap_arrow(c, XG, mc, mt)
    column(c, XC, ctrl, jitter, color="muted")
    column(c, XT, treat, jitter, color="ink")
    c.text((XC, 0), "control", pos="below", gap=4, color="mutedtext")
    c.text((XT, 0), "treated", pos="below", gap=4, color="mutedtext")
    return mc, mt
