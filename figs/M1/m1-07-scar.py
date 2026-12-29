"""M1, Chapter 7, fig:m1-07-scar (section 5). The load that broke a scar of seven days, by the daily amount of vitamin C. Data from Bourne [@bourne1946]."""

from _m1_07 import inch, say, w
from bhb.figlib import figure

W, H = w(1), 2.75
POINTS = [(0, 25.3, 7.4), (0.25, 79.3, 10.4), (0.5, 118.5, 19.0), (1, 137.7, 13.9), (2, 338.6, 26.8)]     # mg a day, load in g, the ± of the paper


@figure("m1-07-scar", size=(W, H), aspect="equal",
        alt="A graph with the daily amount of vitamin C from 0 to 2 milligrams along the bottom and the load that broke the scar from 0 to 400 grams up the side. Five "
            "points with error bars: 25 grams at 0, 79 at 0.25, 119 at 0.5, 138 at 1 and 339 at 2 milligrams.")
def scar(c):
    inch(c, W, H)
    x0, y0, wide, high = 0.75, 0.52, 4.2, 1.9

    def at(m, g):
        return x0 + wide * m / 2, y0 + high * g / 400

    for g in range(0, 401, 100):
        c.path([at(0, g), at(2.05, g)], color="light", width=0.5)
        say(c, x0 - 0.09, at(0, g)[1], str(g), pos="left")
    c.path([at(0, 0), at(2.05, 0)], color="ink", width=0.7)
    c.path([at(0, 0), at(0, 410)], color="ink", width=0.7)
    for m, words in ((0, "0"), (0.5, "0.5"), (1, "1"), (1.5, "1.5"), (2, "2")):
        c.path([at(m, 0), (at(m, 0)[0], y0 - 0.05)], color="ink", width=0.7)
        say(c, at(m, 0)[0], y0 - 0.15, words)
    say(c, x0 - 0.35, y0 + high + 0.22, "load that broke the scar, in grams", pos="right")
    say(c, x0 + wide / 2, y0 - 0.38, "vitamin C a day, in milligrams")
    c.path([at(m, g) for m, g, _ in POINTS], color="muted", width=0.9, dash="densely dashed")
    for m, g, d in POINTS:
        (x, a), (_, b) = at(m, g - d), at(m, g + d)
        c.path([(x, a), (x, b)], color="ink", width=1.1)
        for y in (a, b):
            c.path([(x - 0.06, y), (x + 0.06, y)], color="ink", width=1.1)
        c.circle(at(m, g), 0.040, fill="accent", color="white", width=0.7)
