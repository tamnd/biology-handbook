"""F5, Chapter 7, fig:f5-07-frog-eggs. Ten eggs with made-up thresholds, as a group and one by one. The idea is that of
Ferrell and Machleder [ferrell1998]; none of the numbers is theirs.
"""

from _f5_07 import CODE, Plot, w  # noqa: F401
from bhb.figlib import figure, tint

HORMONE = (1, 2, 3, 5, 8, 13, 20)
THRESHOLDS = (1, 2, 3, 3, 5, 5, 8, 8, 13, 20)      # the strength at which each egg goes on


@figure("f5-07-frog-eggs", size=(w(1), 2.95), aspect="equal",
        alt="Panel a, the group: seven dots of the share of eggs that are on, rising step by step from 10 to 100 percent"
            " as the hormone goes from 1 to 20. Panel b, the ten eggs one by one: ten rows of circles, with one column"
            " for each hormone strength. In each row the circles are empty up to the threshold of the egg and filled"
            " from there on.")
def frog_eggs(c):
    c.view(0, w(1), 0, 2.95)
    a = Plot(c, 0.55, 0.5, 1.95, 1.9, 0.85, 22, 0, 100, log=True)
    a.axes(HORMONE, (0, 50, 100), "hormone, made-up units", "eggs that are on, percent")
    c.text((0.05, 2.82), "\\strut (a) the group", pos="right", gap=0)
    for h in HORMONE:
        c.point(a.p(h, 10 * sum(t <= h for t in THRESHOLDS)), color="accent", r=2.6)
    b = Plot(c, 3.1, 0.5, 2.1, 1.9, 0.85, 22, 0.3, 10.6, log=True)
    b.axes(HORMONE, (), "hormone, made-up units")
    c.text((2.98, 2.82), "\\strut (b) the ten eggs one by one", pos="right", gap=0)
    for i, t in enumerate(THRESHOLDS):
        for h in HORMONE:
            on = h >= t
            c.circle(b.p(h, i + 1), 0.072, color="accent" if on else "ink", width=0.7,
                     fill=tint("accent", 0.25) if on else "white")
