"""P1, Chapter 9, fig:p1-09-old-and-young (03-the-list-of-mineral-elements.md). Where the pale leaves are: old leaves without nitrogen, young leaves without iron."""

from _p1_09 import GREEN, MIDDLE, SICK, bean, lead, line, roots, say, w
from bhb.figlib import figure

W, H = w(1), 3.2
Y = 0.86


@figure("p1-09-old-and-young", size=(W, H), aspect="equal",
        alt="Two bean plants side by side, each with a pair of single leaves at the bottom and three leaves of three leaflets above. In the left plant, short of nitrogen, the "
            "lowest leaves are pale, the next is a little pale, and the top leaves are dark green. An arrow beside the stem points up. In the right plant, short of iron, the "
            "lower leaves are dark green and the top leaf is pale with dark veins.")
def old_and_young(c):
    c.view(0, W, 0, H)
    c.path([(0.10, Y), (W - 0.10, Y)], color="muted", width=1.2)
    P, D = (SICK, "white"), (GREEN, "white")
    plants = [(1.32, [(0.42, -1, 1.0, MIDDLE, "white"), (0.66, 1, 1.0, *D), (0.88, -1, 0.80, *D)], SICK, "short of nitrogen"),
              (3.92, [(0.42, -1, 1.0, *D), (0.66, 1, 1.0, *D), (0.88, -1, 0.80, SICK, "plastid")], GREEN, "short of iron")]
    for x, leaves, low, name in plants:
        roots(c, x, Y, 0.50, 1.0, n=8, seed=4)
        bean(c, x, Y, 2.02, leaves, first=(low, 0.42), first_at=0.17, tip=False)
        say(c, x, 0.14, name)
    line(c, (1.98, 1.14), (2.12, 1.55), (2.12, 2.05), color="accent", width=1.8, arrow="->")
    say(c, 2.20, 1.62, "N moves", pos="right")
    say(c, 2.20, 1.44, "up", pos="right")
    say(c, 0.42, 1.52, "old leaves")
    say(c, 0.42, 1.34, "pale")
    say(c, 4.80, 2.86, "young leaf", pos="center")
    say(c, 4.80, 2.68, "pale", pos="center")
    lead(c, (4.42, 2.90), (3.85, 3.06))
    lead(c, (0.72, 1.38), (0.94, 1.22))
    lead(c, (0.72, 1.56), (0.95, 1.72))
