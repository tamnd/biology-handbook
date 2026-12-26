"""Helpers shared by the figures of F4, Chapter 9, "The shuffle"."""

CODE = "F4"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)

# The worked data set of the chapter: six seedling root lengths in millimetres, split three against three.
CONTROL = [11, 14, 17]     # plain water, mean 14
TREAT = [20, 23, 26]       # fertiliser, mean 23
POOL = sorted(CONTROL + TREAT)

# The null distribution of the difference of means (treated take away control) over all twenty deals, as
# (value in mm, number of deals). It is even about zero and runs from minus nine to plus nine in steps of two.
NULL = [(-9, 1), (-7, 1), (-5, 2), (-3, 3), (-1, 3), (1, 3), (3, 3), (5, 2), (7, 1), (9, 1)]


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def mean(xs):
    return sum(xs) / len(xs)


def ymap(v, vlo, vhi, y0, y1):
    """Map a value v on the scale vlo..vhi to a height between y0 and y1."""
    return y0 + (y1 - y0) * (v - vlo) / (vhi - vlo)


def labelled_column(c, x, control, treated, vlo, vhi, y0, y1, r=1.9, half=0.5):
    """Draw the pooled points in one column at x, control as open circles and treated as filled circles, and mark
    each group mean with a short dotted level. Return the two group means."""
    for v in control:
        c.point((x, ymap(v, vlo, vhi, y0, y1)), r=r, hollow=True)
    for v in treated:
        c.point((x, ymap(v, vlo, vhi, y0, y1)), r=r)
    mc, mt = mean(control), mean(treated)
    for m in (mc, mt):
        c.segment((x - half, ymap(m, vlo, vhi, y0, y1)), (x + half, ymap(m, vlo, vhi, y0, y1)),
                  color="mutedtext", width=1.0, dash="dotted")
    return mc, mt


def histogram(c, null, x0, dx, y0, hbar, bar_half, shade=(), color="ink"):
    """Draw the null distribution as a column of bars. null is a list of (value, count); the bar for a value sits at
    x0 + (index) * dx, rises from y0 by hbar per deal, and is bar_half wide. Values in `shade` are filled in a tint
    of the accent and given an accent outline; the others carry the plain colour."""
    from bhb.figlib import tint
    for k, (val, cnt) in enumerate(null):
        x = x0 + k * dx
        top = y0 + hbar * cnt
        if val in shade:
            c.rounded_rect(x - bar_half, y0, x + bar_half, top, 0.02, color="accent", width=1.2,
                           fill=tint("accent", 0.55))
        else:
            c.rounded_rect(x - bar_half, y0, x + bar_half, top, 0.02, color=color, width=1.1)
    return [x0 + k * dx for k in range(len(null))]
