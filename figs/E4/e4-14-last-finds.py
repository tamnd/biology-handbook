"""E4, Chapter 14, fig:e4-14-last-finds (06-why-the-last-finds-stop-too-early.md). Ten made-up species in 20 m of rock that all live until the line; their
finds were thrown evenly at random (random.Random(14))."""

from _e4_14 import FINDS, OLD, box, made_up_finds, say, w
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(1), 3.55


@figure("e4-14-last-finds", size=(W, H), aspect="equal",
        alt="Ten columns of dots, one for each made-up species, in a wall of 20 metres below a level line. The columns have 40, 24, 19, 15, 11, 9, 7, 4, 3 and 1 finds. The highest dot of the "
            "first column lies 0.2 metres below the line; in the last three columns it lies 6.2, 9.1 and 12.4 metres below.")
def last_finds(c):
    c.view(0, W, 0, H)
    f = ph.Frame(c, (0, 10), (20, 0), box=(0.55, 0.62, W - 0.12, H - 0.42))
    a, b = f(0, 20), f(10, 0)
    box(c, a[0], a[1], b[0], b[1], OLD, color=None)
    c.segment((a[0], a[1]), (a[0], b[1]), color="ink", width=0.9)
    for m in (0, 5, 10, 15, 20):
        y = f(0, m)[1]
        c.segment((a[0] - 0.05, y), (a[0], y), color="ink", width=0.9)
        say(c, a[0] - 0.08, y, str(m), pos="left")
    c.segment((a[0], b[1]), (b[0], b[1]), color="ink", width=2.0)
    say(c, b[0], b[1] + 0.13, "the day on which all ten end", pos="left")
    say(c, 0.02, H - 0.1, "metres below", pos="right")
    for k, depths in enumerate(made_up_finds()):
        for j, d in enumerate(sorted(depths)):
            if j:
                c.point(f(k + 0.5, d), r=1.6, color="muted")
        c.point(f(k + 0.5, min(depths)), r=3.0, color="accent")
        say(c, f(k + 0.5, 0)[0], a[1] - 0.15, str(FINDS[k]))
    say(c, (a[0] + b[0]) / 2, 0.17, "finds of each species")
