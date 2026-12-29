"""F5, Chapter 4, fig:f5-04-lab-fit (07-duckweed-in-a-dish.md). Simulated data for the lab: fronds that bud at random in
five crowded and five thinned cups, with a small error in each count. The numbers were drawn once and are fixed here."""

import math

from _f5_04 import CODE, axes, line, logistic, marks, sheet, w, words  # noqa: F401
from bhb.figlib import figure

SIZE = (w(1), 2.75)
R, K, N0 = 0.31, 132, 5
MEAN = (5.0, 8.8, 15.6, 26.6, 43.0, 63.0, 83.0, 101.6, 114.8, 121.6, 127.2, 128.8, 127.4)
THIN = ((6.5, 0.231), (10.8, 0.259), (19.2, 0.292), (10.9, 0.321), (13.5, 0.215), (12.7, 0.276), (10.4, 0.212),
        (17.2, 0.267), (10.6, 0.151), (11.3, 0.239), (14.3, 0.231), (12.9, 0.302))


@figure("f5-04-lab-fit", size=SIZE,
        alt="Two graphs of simulated data. Panel a: mean fronds in a crowded cup against days, 13 dots from 5 at day 0 to"
            " about 128 from day 20 on. An S-shaped line levels off at 132, and a dashed line without a limit leaves the"
            " graph before day 12. Panel b: growth for each frond per day against the mean number of fronds. Twelve"
            " filled dots fall from 0.28 at the left to about zero at 128, along a straight line from 0.31 to zero at"
            " 132. Twelve hollow dots, the thinned cups, stay at the left between 0.15 and 0.32.")
def lab(c):
    sheet(c, *SIZE)
    f = axes(c, (0, 24), (0, 150), (0.42, 0.5, 2.3, 2.15), marks(0, 6, 12, 18, 24), marks(0, 50, 100, 150), "days",
             "fronds in a cup")
    line(c, f, lambda t: N0 * math.exp(R * t), 0, 12, top=150, n=600, width=0.9, dash="dashed")
    line(c, f, lambda t: logistic(t, R, K, N0), 0, 24, color="accent", width=1.3)
    for k, n in enumerate(MEAN):
        c.point(f(2 * k, n), r=1.6)
    words(c, *f(11.6, 143), "no limit", pos="right")
    g = axes(c, (0, 140), (-0.05, 0.35), (3.05, 0.5, 4.95, 2.15), marks(0, 50, 100), [(v / 10, f"{v / 10:g}")
             for v in (0, 1, 2, 3)], "fronds in a cup", "new per frond, per day")
    c.segment(g(0, 0), g(140, 0), color="muted", width=0.6)
    c.segment(g(0, R), g(K, 0), color="accent", width=1.3)
    for a, b in zip(MEAN, MEAN[1:]):
        c.point(g((a + b) / 2, (b - a) / (a + b)), r=1.6)
    for p in THIN:
        c.point(g(*p), r=1.6, hollow=True)
    words(c, *g(5, 0.105), "thinned", pos="right")
    words(c, *g(62, 0.215), "crowded", pos="right")
    words(c, 0.0, 2.5, "(a)", pos="right")
    words(c, 2.62, 2.5, "(b)", pos="right")
