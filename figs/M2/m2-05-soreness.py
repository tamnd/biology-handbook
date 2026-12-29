"""M2, Chapter 5, fig:m2-05-soreness. Lactate falls within an hour or so; sore muscles come a day later."""

import math

from _m2_05 import Graph, inch, lines, tint
from bhb.figlib import figure

REST, PEAK, T, K = 1.35, 11.07, 5.73, 0.0528  # Messonnier 2021: mmol/L, minutes and 1/minute


@figure("m2-05-soreness", size=(5.30, 2.45),
        alt="(a) A graph with minutes after two minutes of hard cycling across, from 0 to 80, and lactate in the blood"
            " up, from 0 to 12 millimoles per litre. The curve starts at the peak of 11 and falls to 3.3 at 30 minutes,"
            " to 1.8 at 60 and to 1.5 at 80; a dashed line marks the value at rest, 1.35. (b) A line of days from 0 to 7."
            " Lactate is a thin mark at the left end. A hill for soreness begins on the first day, is highest between"
            " day 1 and day 3, and is gone by day 7.")
def draw(c):
    inch(c)
    g = Graph(c, 2.05, 1.45, (0, 80), (0, 12), xticks=(0, 20, 40, 60, 80), yticks=(0, 4, 8, 12), xlabel="minutes after the peak",
              ylabel="lactate (mmol/L)", at=(0.30, 0.0))
    c.path([g(0, REST), g(80, REST)], color="muted", width=1.0, dash="dashed")
    c.path([g(t, REST + (PEAK - REST) * math.exp(-K * t)) for t in [80 * k / 60 for k in range(61)]], color="series2", width=1.6)
    lines(c, g(3, 0.62), "at rest", pos="right", gap=0, color="muted")
    lines(c, (1.32, -0.52), "(a)~minutes", pos="below", gap=0)
    h = Graph(c, 2.15, 1.45, (0, 7), (0, 1), xticks=range(8), xlabel="days after the work", at=(3.00, 0.0))
    hill = [(0.5, 0), (0.8, 0.22), (1.2, 0.60), (1.8, 0.80), (2.5, 0.76), (3.3, 0.50), (4.5, 0.20), (5.8, 0.04), (7, 0)]
    c.spline([tuple(h(*p)) for p in hill], color="series1", width=1.6, fill=tint("series1", 0.80))
    c.path([h(0, 0), h(0, 0.92), h(0.055, 0)], closed=True, fill="series2", color="series2", width=0.8)
    lines(c, h(0.18, 0.95), "lactate", pos="right", color="series2", gap=0)
    lines(c, h(2.35, 0.30), "sore muscles", pos="center", color="series1")
    lines(c, (4.07, -0.52), "(b)~days", pos="below", gap=0)
