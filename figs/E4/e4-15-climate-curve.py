"""E4, Chapter 15, fig:e4-15-climate-curve (02-a-forest-in-the-arctic-night.md). The oxygen of deep-sea shells for 66 million years and for
the last 800,000 years, drawn from data/E4/deep-sea-thermometer (Westerhold and others, 2020, CC BY 4.0). Warm is at the top."""

import numpy as np

from _e4_15 import climate, lead, line, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.6
X0, X1 = 0.62, 5.12


@figure("e4-15-climate-curve", size=(W, H), aspect="equal",
        alt="Two charts with warm at the top. The upper one runs from 67 million years ago to today. The line rises to a broad top near 50 with a thin spike at 56, falls slowly, drops in a step near"
            " 34, stays level to about 15, and then falls ever faster. The lower one shows the last 800 thousand years: a saw-tooth line with nine cold dips about 100 thousand years apart, the last"
            " near 16 thousand years ago.")
def climate_curve(c):
    c.view(0, W, 0, H)
    # the upper chart
    rows = climate("sixty-six-million-years")
    x = lambda a: X1 - a * (X1 - X0) / 67  # noqa: E731
    low, high = 1.78, 3.42
    y = lambda d: high - (d + 1.0) * (high - low) / 6.0  # noqa: E731
    base = low - 0.02
    for a, b, tone in ((66, 23.04, 0.93), (23.04, 2.58, 0.87), (2.58, 0, 0.93)):
        c.polygon([(x(a), base), (x(b), base), (x(b), high + 0.08), (x(a), high + 0.08)], fill=tint("rna", tone), color=None)
    pts = [(x(r["age_ma"]), y(r["d18o_mean"])) for r in rows if "d18o_mean" in r]
    c.path(pts, color="accent", width=0.9)
    line(c, (X0, base), (X1 + 0.04, base), width=0.7)
    line(c, (X0, base), (X0, high + 0.08), width=0.7)
    for d in (0, 2, 4):
        line(c, (X0 - 0.05, y(d)), (X0, y(d)), width=0.7)
        say(c, X0 - 0.08, y(d), str(d), pos="left")
    for a in (60, 50, 40, 30, 20, 10, 0):
        line(c, (x(a), base), (x(a), base - 0.05), width=0.7)
        say(c, x(a), base - 0.14, "today" if a == 0 else str(a))
    say(c, x(33.5), base - 0.31, "million years ago")
    say(c, 0.02, high + 0.0, "warm", pos="right")
    say(c, 0.02, low + 0.08, "cold", pos="right")
    say(c, x(48), y(1.9), "spike")
    lead(c, (x(51), y(1.55)), (x(55.6), y(0.35)))
    say(c, x(20.5), y(-0.35), "ice on Antarctica")
    lead(c, (x(28.5), y(0.0)), (x(33.2), y(1.45)))
    say(c, x(17.5), y(4.35), "ice in the north")
    lead(c, (x(9.4), y(4.2)), (x(2.6), y(3.75)))
    # the lower chart
    rows = climate("last-million-years")
    low, high = 0.50, 1.12
    x2 = lambda a: X1 - a * (X1 - X0) / 810  # noqa: E731
    y2 = lambda d: high - (d - 3.0) * (high - low) / 2.5  # noqa: E731
    base = low - 0.02
    pts = [(x2(r["age_ka"]), y2(r["d18o_smooth"])) for r in rows if r["age_ka"] <= 810]
    c.path(pts, color="accent", width=0.9)
    line(c, (X0, base), (X1 + 0.04, base), width=0.7)
    line(c, (X0, base), (X0, high + 0.08), width=0.7)
    for d in (3, 4, 5):
        line(c, (X0 - 0.05, y2(d)), (X0, y2(d)), width=0.7)
        say(c, X0 - 0.08, y2(d), str(d), pos="left")
    for a in (800, 600, 400, 200, 0):
        line(c, (x2(a), base), (x2(a), base - 0.05), width=0.7)
        say(c, x2(a), base - 0.14, "today" if a == 0 else str(a))
    say(c, x2(405), 0.13, "thousand years ago")
    np.testing.assert_equal(len(pts) > 300, True)
