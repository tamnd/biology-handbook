"""E1, Chapter 10, fig:e1-10-moving-target (06-a-moving-target.md). Two clones of a host and the parasites that fit
them. The panels match the steps of mech:e1-10-moving-target. Our own drawing."""

from _e1_10 import CODE, PALE, bar, sheet, w, words  # noqa: F401
from bhb.figlib import figure

PANELS = 4           # one panel for each step of mech:e1-10-moving-target
BASE = 0.95
PLACES = [(0.45, "A", "accent"), (1.05, "B", PALE), (2.15, "A", "accent"), (2.75, "B", PALE)]
STAGES = [("A is common", (2.1, 0.6, 0.45, 0.45)), ("the worms follow", (2.0, 0.7, 1.8, 0.4)),
          ("A falls", (0.6, 2.1, 1.7, 0.6)), ("B is next", (0.7, 2.0, 0.4, 1.8))]


@figure("e1-10-moving-target", size=(w(1), 1.85), panels=4, cols=4,
        alt="Four panels, each with two pairs of bars. The left pair shows the hosts, clone A and clone B; the "
            "right pair shows the worms that fit A and the worms that fit B. Panel a, A is common: host bar A is "
            "tall and B is short, and both worm bars are low and alike. Panel b, the worms follow: the worm bar "
            "for A has become tall. Panel c, A falls: host bar A is short and host bar B is tall, while the worm "
            "bar for A is still tall. Panel d, B is next: host bar B is tall and the worm bar for B is now tall "
            "as well.")
def moving_target(*panels):
    for p, (cap, heights) in zip(panels, STAGES):
        sheet(p, 3.2, 3.5)
        p.segment((0.08, BASE), (1.42, BASE), color="ink", width=0.9)
        p.segment((1.78, BASE), (3.12, BASE), color="ink", width=0.9)
        for (x, name, fill), h in zip(PLACES, heights):
            bar(p, x, BASE, BASE + h, 0.44, fill=fill)
            words(p, x, BASE - 0.28, name)
        words(p, 0.75, 0.22, "snails", color="mutedtext")
        words(p, 2.45, 0.22, "worms", color="mutedtext")
        p.caption = cap
