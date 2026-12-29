"""F5, Chapter 15, fig:f5-15-timer-and-sizer (02-residuals-with-a-pattern.md). Residuals of the timer and of the sizer
against the length at birth, for the cells at 37 degrees Celsius of the data set dividing-rods."""

from _f5_15 import CODE, FACTOR, RULER, half, residuals, w  # noqa: F401
from bhb.figlib import figure

HIGH = 2.75


@figure("f5-15-timer-and-sizer", size=(w(1), HIGH), panels=2, cols=2,
        alt="Two residual plots against length at birth, a cloud of small pale dots and ten large ones. Timer: the large"
            " dots fall from plus 0.6 to minus 1.0. Sizer: they climb from minus 0.3 to plus 0.7.")
def two(cs):
    for c, rule, name in zip(cs, (lambda x: FACTOR * x, lambda x: RULER), ("timer", "sizer")):
        half(c, HIGH)
        residuals(c, (0.35, 0.45, 2.28, 2.0), rule)
        c.caption = name
