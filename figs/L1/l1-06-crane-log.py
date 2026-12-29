"""L1, Chapter 6, fig:l1-06-crane-log. The crane flock from 1938 on an ordinary axis and on an axis in steps of times ten.
Dots are the counts to 2005, rings the survey estimates from 2015 with their 95 percent intervals. The line is a straight
line fitted to the logarithms of the counts to 2005. Data: data/L1/crane-counts."""

import math

from _l1_06 import CODE, CRANES, frame, rows, w  # noqa: F401
from bhb.figlib import figure


def fit(data):
    """The line through the natural logarithms of the counts, by least squares: the slope and the value in 1938."""
    xs, ys = [r["winter"] for r in data], [math.log(r["total"]) for r in data]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    s = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    return s, my + s * (1938 - mx)


@figure("l1-06-crane-log", size=(w(1), 2.8), panels=2, cols=2, aspect="auto", share=False,
        alt="Two graphs of the number of cranes against the winter from 1938 to 2024. Panel a, an ordinary axis from 0 to"
            " 800: the dots lie near the bottom until about 1970 and then climb to 220 in 2005; eight rings with upright"
            " bars from 2015 to 2024 lie between 460 and 560. Panel b, an axis with equal steps for 10, 100 and 1,000:"
            " the same dots scatter around a straight line that rises from about 16 to above 200 in 2005, and its dashed"
            " part goes on to about 450 in 2024. The rings lie on or above the dashed part.")
def crane_log(a, b):
    counts, surveys = rows(CRANES, "counts.csv"), rows(CRANES, "surveys.csv")
    slope, start = fit(counts)
    frame(a, (1935, 2027), (0, 800), "winter that begins in", "cranes", xticks=(1940, 1960, 1980, 2000, 2020),
          yticks=(0, 200, 400, 600, 800))
    frame(b, (1935, 2027), (1, 3), "winter that begins in", "cranes", xticks=(1940, 1960, 1980, 2000, 2020),
          yticks=(1, math.log10(20), math.log10(50), 2, math.log10(200), math.log10(500), 3),
          yticklabels=["10", "20", "50", "100", "200", "500", "1{,}000"])
    for p, f in ((a, lambda n: n), (b, math.log10)):
        for r in counts:
            p.point((r["winter"], f(r["total"])), color="ink", r=1.1)
        for r in surveys:
            p.segment((r["winter"], f(r["low"])), (r["winter"], f(r["high"])), color="muted", width=0.6)
            p.point((r["winter"], f(r["estimate"])), color="ink", hollow=True, r=1.6)
    line = [(y, (start + slope * (y - 1938)) / math.log(10)) for y in (1938, 2005, 2024)]
    b.segment(line[0], line[1], color="accent", width=1.3)
    b.segment(line[1], line[2], color="accent", width=1.3, dash="dashed")
    a.caption = "equal steps add"
    b.caption = "equal steps multiply"
