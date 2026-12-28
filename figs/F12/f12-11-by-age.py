"""F12, Chapter 11, fig:f12-11-by-age (section 4). Average hours of sleep by age: Galland and others 2012 (babies), Kocevska and others 2021 (from 3 years, Netherlands,
mean and standard deviation)."""

from _f12_11 import FAINT, say, w
from bhb.figlib import figure

W, H = w(1), 3.30
BABY = [("0 to 2", "months", 14.6), ("6", "months", 12.9), ("1 to 2", "years", 12.6)]
REST = [("3 to 5", 11.6, 0.6), ("6 to 13", 10.6, 1.0), ("14 to 17", 7.7, 1.1), ("18 to 25", 7.5, 1.1), ("26 to 40", 7.2, 0.9), ("41 to 65", 7.0, 1.1), ("over 65", 7.0, 1.3)]
X0, X1, Y0 = 0.42, W - 0.04, 0.62
STEP = (X1 - X0) / 10
K = (H - 0.26 - Y0) / 16


def y_of(v):
    return Y0 + K * v


@figure("f12-11-by-age", size=(W, H), aspect="equal",
        alt="A chart of hours of sleep in a day and night for ten ages. Open circles for babies: 14.6 hours up to 2 months, 12.9 at about 6 months, 12.6 from 1 to 2 years. "
            "Filled circles with upright bars: 11.6 from 3 to 5 years, 10.6 from 6 to 13, 7.7 from 14 to 17, 7.5 from 18 to 25, 7.2 from 26 to 40, 7.0 from 41 to 65, and "
            "7.0 above 65. The bars reach about one hour up and down.")
def by_age(c):
    c.view(0, W, 0, H)
    for v in (4, 8, 12, 16):
        c.segment((X0, y_of(v)), (X1, y_of(v)), color="light", width=0.6)
    for v in (0, 4, 8, 12, 16):
        c.segment((X0, y_of(v)), (X0 - 0.05, y_of(v)), color="ink", width=0.9)
        say(c, X0 - 0.09, y_of(v), str(v), pos="left")
    c.segment((X0, Y0), (X1, Y0), color="ink", width=0.9)
    c.segment((X0, Y0), (X0, y_of(16)), color="ink", width=0.9)
    say(c, 0.02, H - 0.10, "hours of sleep", pos="right")
    for i, (a, unit, v) in enumerate(BABY):
        x = X0 + STEP * (i + 0.5)
        c.circle((x, y_of(v)), 0.055, fill="white", color="ink", width=1.3)
        say(c, x, y_of(v) - 0.19, str(v))
        say(c, x, Y0 - 0.15, a)
    for i, (a, v, s) in enumerate(REST):
        x = X0 + STEP * (i + 3.5)
        c.segment((x, y_of(v - s)), (x, y_of(v + s)), color="accent", width=1.4)
        for e in (-s, s):
            c.segment((x - 0.045, y_of(v + e)), (x + 0.045, y_of(v + e)), color="accent", width=1.4)
        c.circle((x, y_of(v)), 0.055, fill="accent", color="accent", width=1.0)
        say(c, x, y_of(v + s) + 0.13, f"{v:.1f}")
        say(c, x, Y0 - 0.15, a)
    for a, b, words in ((0, 2, "months"), (2, 10, "years")):
        c.segment((X0 + STEP * a + 0.06, Y0 - 0.31), (X0 + STEP * b - 0.06, Y0 - 0.31), color="muted", width=0.9)
        say(c, X0 + STEP * (a + b) / 2, Y0 - 0.45, words)
