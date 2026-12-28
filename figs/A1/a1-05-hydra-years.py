"""A1, Chapter 5, fig:a1-05-hydra-years (07-how-long-does-a-hydra-live.md). The share of hydras still alive if the yearly chance of
dying stays at the values of schaible2015: 0.006 and 0.0009."""

import numpy as np

from _a1_05 import CODE, w  # noqa: F401
from bhb.figlib import figure

SEEN = 8
W, H = w(1), 3.0
X0, X1, Y0, Y1 = 0.62, 5.0, 0.62, 2.55


def put(years, share):
    years, share = np.asarray(years, float), np.asarray(share, float)
    return np.stack([X0 + (X1 - X0) * years / 1000, Y0 + (Y1 - Y0) * share / 100], axis=-1)


@figure("a1-05-hydra-years", size=(W, H), aspect="equal",
        alt="Years from 0 to 1,000 across, share still alive in percent upwards. Two falling curves from 100 percent: with 0.006 a"
            " year, 50 percent at 115 years and 5 percent at 498 years; with 0.0009 a year, 41 percent after 1,000 years. A narrow"
            " grey band marks the 8 years that were watched; the curves are full lines there and dashed outside.")
def hydra_years(c):
    c.view(0, W, 0, H)
    c.polygon(put([0, SEEN, SEEN, 0], [0, 0, 104, 104]), fill="muted", color=None, opacity=0.45)
    for v in (0, 25, 50, 75, 100):
        if v:
            c.segment(put(0, v), put(1000, v), color="light", width=0.5)
        c.text(put(0, v), f"{v}", pos="left", size="footnotesize", tick=True)
    for v in range(0, 1001, 200):
        c.segment(put(v, 0), put(v, -2), color="ink", width=0.8)
        c.text(put(v, -2), f"{v:,}", pos="below", size="footnotesize", tick=True)
    c.path([put(0, 104), put(0, 0), put(1000, 0)], color="ink", width=0.8)
    c.text((X0 - 0.45, 2.86), "still alive (\\%)", pos="right", gap=0)
    c.text(((X0 + X1) / 2, 0.14), "years")
    m, n = np.linspace(0, SEEN, 6), np.linspace(SEEN, 1000, 160)
    for q, col in ((0.006, "series1"), (0.0009, "series2")):
        c.path(put(m, 100 * (1 - q) ** m), color=col, width=2.2)
        c.path(put(n, 100 * (1 - q) ** n), color=col, width=1.4, dash="dashed")
    for v in (50, 5):
        c.circle(put(np.log(v / 100) / np.log(0.994), v), 0.045, color=None, fill="series1", n=20)
    c.text(put(140, 58), "half: 115 years", pos="right", gap=0)
    c.text(put(510, 13), "one in twenty: 498 years", pos="right", gap=0)
    c.text(put(265, 33), "chance 0.006 a year", color="series1", pos="right", gap=0)
    c.text(put(560, 66), "chance 0.0009 a year", color="series2", pos="right", gap=0)
    c.text((1.75, 2.86), "grey band: 8 years watched", color="mutedtext", pos="right", gap=0)
