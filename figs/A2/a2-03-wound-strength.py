"""A2, Chapter 3, fig:a2-03-wound-strength (06-how-a-cut-closes.md). How strong a closed cut is against whole skin.

The three values are those of the review of Almadani and co-workers (ref almadani2021): 3 percent after one week, 20 after three, 80 at three months."""

from _a2_03 import say, w

from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(0.8), 2.55
PTS = [(1, 3), (3, 20), (13, 80)]


@figure("a2-03-wound-strength", size=(W, H), aspect="equal",
        alt="A plot. Across: weeks after the cut, from 0 to 16. Up: strength in percent of whole skin, from 0 to 100. Three points: 3 percent at 1 week, 20 at 3 weeks and 80 at 13 weeks, joined by dashed lines. "
            "A solid level line at 100 is marked whole skin. The points stay below it.")
def strength(c):
    c.view(0, W, 0, H)
    f = ph.Frame(c, (0, 16), (0, 110), box=(0.55, 0.55, W - 0.12, H - 0.30))
    for v in (0, 20, 40, 60, 80, 100):
        if v < 100:
            c.segment(f(0, v), f(16, v), color="light", width=0.6)
        c.text(tuple(f(0, v) - (0.07, 0)), str(v), pos="left", gap=0)
    for v in range(0, 17, 2):
        c.segment(f(v, 0), f(v, 0) - (0, 0.05), color="ink", width=0.8)
        c.text(tuple(f(v, 0) - (0, 0.17)), str(v), pos="center")
    c.path([f(0, 110), f(0, 0), f(16, 0)], color="ink", width=1.0)
    c.segment(f(0, 100), f(16, 100), color="ink", width=1.4)
    c.path([tuple(f(*p)) for p in PTS], color="accent", width=1.4, dash="dashed")
    for p in PTS:
        c.circle(tuple(f(*p)), 0.055, fill="accent", color=None)
    p = f(4.6, 90)
    say(c, p[0], p[1], "whole skin")
    say(c, 0.10, H - 0.12, "strength (percent of whole skin)", pos="right", gap=0)
    say(c, (0.55 + W - 0.12) / 2, 0.12, "weeks after the cut")
