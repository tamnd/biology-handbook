"""L1, Chapter 7, fig:l1-07-logistic (03-a-first-model-of-a-limit.md). The pond of the text in three views: b = 1.5,
d = 0.5 and 0.01 more deaths for each snail, so r = 1 per year and K = 100."""

import math

from _l1_07 import CODE, frame, w  # noqa: F401
from bhb.figlib import figure

R, K, START = 1.0, 100.0, 5.0


def number(t):
    return K / (1 + (K - START) / START * math.exp(-R * t))


@figure("l1-07-logistic", size=(w(1), 2.45), panels=3, cols=3, aspect="auto",
        alt="Three graphs. Panel a, per snail, against the number of snails from 0 to 120: births are a level line at 1.5 and deaths a"
            " rising line from 0.5; they cross at 100 snails. Panel b, whole pond: the growth is a hump with its top of 25 snails per"
            " year at 50 snails, and it is 0 at 100 snails. Panel c, in time: the number climbs from 5 in a curve like an S, passes 50"
            " after about 3 years and bends towards a dashed line at 100.")
def logistic(p1, p2, p3):
    frame(p1, (0, 120), (0, 2), "snails", "per snail and year", xticks=(0, 50, 100), yticks=(0, 0.5, 1, 1.5, 2),
          xticklabels=("0", "50", "100"), yticklabels=("0", "0.5", "1", "1.5", "2"))
    p1.segment((100, 0), (100, 1.5), color="muted", width=0.6, dash="dashed")
    p1.path([(0, 1.5), (120, 1.5)], color="ink", width=1.3)
    p1.path([(0, 0.5), (120, 1.7)], color="accent", width=1.5)
    p1.point((100, 1.5), color="ink", r=2.2)
    p1.text((34, 1.5), "births", pos="above", gap=3, size="footnotesize")
    p1.text((58, 0.90), "deaths", pos="below right", gap=2, size="footnotesize", color="accent")
    p1.caption = "per snail"
    frame(p2, (0, 120), (0, 30), "snails", "snails per year", xticks=(0, 50, 100), yticks=(0, 10, 20, 30),
          xticklabels=("0", "50", "100"), yticklabels=("0", "10", "20", "30"))
    p2.segment((50, 0), (50, 25), color="muted", width=0.6, dash="dashed")
    p2.path([(n, R * n * (1 - n / K)) for n in range(0, 101, 2)], color="accent", width=1.5)
    p2.point((50, 25), color="ink", r=2.2)
    p2.caption = "whole pond"
    frame(p3, (0, 8), (0, 120), "years", "snails", xticks=(0, 4, 8), yticks=(0, 50, 100), xticklabels=("0", "4", "8"),
          yticklabels=("0", "50", "100"))
    p3.segment((0, 100), (8, 100), color="ink", width=0.8, dash="dashed")
    p3.path([(0.1 * k, number(0.1 * k)) for k in range(81)], color="accent", width=1.5)
    p3.point((math.log(19), 50), color="ink", r=2.2)
    p3.caption = "in time"
