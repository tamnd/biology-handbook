"""P1, Chapter 14, fig:p1-14-pea-pots (section 4). The nine pots of peas without nitrogen of Hellriegel and Wilfarth, 1887 (report of 1888)."""

from _p1_14 import say, w
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(0.95), 2.65
POTS = [("nothing added", (0.779, 0.744, 0.928), "mean 0.82 g"), ("fresh soil water", (16.617, 12.613, 20.096), "mean 16.4 g"), ("boiled soil water", (0.898, 0.842, 0.922), "mean 0.89 g")]


@figure("p1-14-pea-pots", size=(W, H), aspect="equal",
        alt="A plot with three groups on the horizontal axis: nothing added, fresh soil water, boiled soil water. The vertical axis is the dry mass of the shoots of one pot in grams, "
            "from 0 to 22. The three points of nothing added lie at 0.78, 0.74 and 0.93. The three points of fresh soil water lie at 16.6, 12.6 and 20.1. The three points of boiled "
            "soil water lie at 0.90, 0.84 and 0.92. A short bar marks the mean of each group.")
def pots(c):
    c.view(0, W, 0, H)
    f = ph.Frame(c, (0, 3), (0, 22), box=(0.42, 0.40, W - 0.14, H - 0.36))
    f.axes("", "", xticks=(), yticks=(0, 5, 10, 15, 20), xticklabels=(), yticklabels=("0", "5", "10", "15", "20"), grid=False, over=(0.08, 0.06))
    for k, (name, y, mean) in enumerate(POTS):
        x = k + 0.5
        m = sum(y) / 3
        c.path([f(x - 0.25, m), f(x + 0.25, m)], color="ink", width=1.6)
        for d, v in zip((-0.14, 0.0, 0.14), y):
            c.point(f(x + d, v), color="accent", r=2.4)
        say(c, f(x, 0)[0], 0.20, name)
        if m > 5:
            say(c, f(x + 0.30, m)[0], f(x, m)[1], mean, pos="right")
        else:
            say(c, f(x, 0)[0], f(x, 3.2)[1], mean)
    say(c, 0.02, H - 0.12, "dry shoots of one pot, in grams", pos="right")
