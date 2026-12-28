"""Helpers shared by the figures of F4, Chapter 6, "Look first"."""

CODE = "F4"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def quartiles(xs):
    """The five-number summary of a list: smallest, lower quartile, median, upper quartile, largest.

    The quartiles use the simple method of the median of each half, with the median left out of both halves when
    the count is odd. This matches the way the chapter draws a box plot by hand.
    """
    s = sorted(xs)
    n = len(s)

    def med(a):
        m = len(a)
        return a[m // 2] if m % 2 else (a[m // 2 - 1] + a[m // 2]) / 2

    lo = s[: n // 2]
    hi = s[(n + 1) // 2:]
    return s[0], med(lo), med(s), med(hi), s[-1]


def strip(c, x, values, jitter, color="ink", r=1.8, hollow=False):
    """Draw a column of points at horizontal position x, one for each value at its height on the axis, spread sideways
    by a fixed jitter pattern so that equal values do not land on top of each other."""
    for k, v in enumerate(values):
        c.point((x + jitter[k % len(jitter)], v), color=color, r=r, hollow=hollow)


def rect(c, x0, y0, x1, y1, color="ink", width=1.1):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, width=width)


def box(c, x, five, half=0.42, color="ink"):
    """Draw a box plot in the column at x from a five-number summary (smallest, Q1, median, Q3, largest), in the units
    of the axis."""
    lo, q1, med, q3, hi = five
    rect(c, x - half, q1, x + half, q3, color=color)                               # the box, Q1 to Q3
    c.segment((x - half, med), (x + half, med), color=color, width=1.8)            # the median line
    for quartile, end in ((q3, hi), (q1, lo)):                                     # the whiskers and their caps
        c.segment((x, quartile), (x, end), color=color, width=1.0)
        c.segment((x - half * 0.5, end), (x + half * 0.5, end), color=color, width=1.0)


def errorbar(c, x, mean, sd, half=0.5, color="ink"):
    """Draw a bar from zero to the mean with a plus-or-minus error bar on top, in the column at x, in the units of the
    axis."""
    rect(c, x - half, 0, x + half, mean, color=color)
    c.segment((x, mean - sd), (x, mean + sd), color=color, width=1.0)
    for y in (mean - sd, mean + sd):
        c.segment((x - half * 0.35, y), (x + half * 0.35, y), color=color, width=1.0)
