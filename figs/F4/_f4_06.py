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


def strip(c, x, values, y0, y1, vlo, vhi, jitter, color="ink", r=1.6, hollow=False):
    """Draw a column of points at horizontal position x, one for each value, spread sideways by a fixed jitter
    pattern so that equal values do not land on top of each other. The value maps up the page from vlo at y0 to
    vhi at y1.
    """
    span = y1 - y0
    for k, v in enumerate(values):
        yk = y0 + span * (v - vlo) / (vhi - vlo)
        dx = jitter[k % len(jitter)]
        c.point((x + dx, yk), color=color, r=r, hollow=hollow)


def box(c, x, five, y0, y1, vlo, vhi, half=0.42, color="ink"):
    """Draw a box plot in the column at x from a five-number summary (smallest, Q1, median, Q3, largest). The value
    maps up the page from vlo at y0 to vhi at y1."""
    span = y1 - y0

    def Y(v):
        return y0 + span * (v - vlo) / (vhi - vlo)

    lo, q1, med, q3, hi = (Y(v) for v in five)
    c.rounded_rect(x - half, q1, x + half, q3, 0.04, color=color, width=1.1)       # the box, Q1 to Q3
    c.segment((x - half, med), (x + half, med), color=color, width=1.4)            # the median line
    c.segment((x, q3), (x, hi), color=color, width=1.0)                           # the upper whisker
    c.segment((x, q1), (x, lo), color=color, width=1.0)                           # the lower whisker
    c.segment((x - half * 0.5, hi), (x + half * 0.5, hi), color=color, width=1.0)  # the upper cap
    c.segment((x - half * 0.5, lo), (x + half * 0.5, lo), color=color, width=1.0)  # the lower cap


def errorbar(c, x, mean, sd, y0, y1, vlo, vhi, half=0.5, color="ink"):
    """Draw a bar from the baseline to the mean with a plus-or-minus error bar on top, in the column at x. The value
    maps up the page from vlo at y0 to vhi at y1."""
    span = y1 - y0

    def Y(v):
        return y0 + span * (v - vlo) / (vhi - vlo)

    top = Y(mean)
    c.rounded_rect(x - half, y0, x + half, top, 0.04, color=color, width=1.1)
    c.segment((x, top - span * sd / (vhi - vlo)), (x, top + span * sd / (vhi - vlo)), color=color, width=1.0)
    for yy in (top - span * sd / (vhi - vlo), top + span * sd / (vhi - vlo)):
        c.segment((x - half * 0.4, yy), (x + half * 0.4, yy), color=color, width=1.0)
