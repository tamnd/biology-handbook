"""F12, Chapter 1, fig:f12-01-yeast-at-work (01-who-makes-the-holes.md). A yeast cell with what goes in and out, and the three bottles of the lab."""

from _f12_01 import bottle, head, say, w, yeast
from bhb.figlib import figure

W, H = w(1), 2.30
R = 0.42          # half the length of the cell on paper, for a cell of 8 micrometres
BAR = 5 / 8 * 2 * R


@figure("f12-01-yeast-at-work", size=(W, H), aspect="equal",
        alt="Two panels. Panel a: one yeast cell, much enlarged, with a smaller daughter cell that grows out of its side. An arrow from the left brings sugar in. "
            "Two arrows on the right lead out: gas and a little alcohol. A bar shows five micrometres. Panel b: three equal bottles side by side, each with a "
            "balloon on its neck. The bottle with yeast and sugar has a wide round balloon. The bottle with yeast only and the bottle with sugar only have limp balloons.")
def yeast_at_work(c):
    c.view(0, W, 0, H)
    say(c, 0.0, H - 0.12, "(a)~a yeast cell and its daughter", pos="right")
    x, y = 1.12, 1.12
    yeast(c, x, y, R, angle=108, k=1.3)
    c.arrow((0.10, y), (x - R - 0.06, y), width=1.6)
    say(c, 0.33, y + 0.16, "sugar")
    c.arrow((x + R + 0.05, y + 0.13), (x + R + 0.42, y + 0.30), width=1.6)
    c.arrow((x + R + 0.05, y - 0.13), (x + R + 0.42, y - 0.30), width=1.6)
    say(c, x + R + 0.45, y + 0.32, "gas", pos="right")
    say(c, x + R + 0.45, y - 0.24, "a little", pos="right")
    say(c, x + R + 0.45, y - 0.41, "alcohol", pos="right")
    c.path([(x - BAR / 2, 0.42), (x + BAR / 2, 0.42)], width=2.2)
    say(c, x, 0.26, "5 µm")
    say(c, 2.82, H - 0.12, "(b)~three bottles after an hour", pos="right")
    for u, b, one, two in ((3.22, 0.27, "yeast", "and sugar"), (4.04, 0, "yeast only", ""), (4.82, 0, "sugar only", "")):
        bottle(c, u, 0.46, 0.95, b)
        say(c, u, 0.29, one)
        if two:
            say(c, u, 0.12, two)
