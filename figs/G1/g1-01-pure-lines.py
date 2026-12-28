"""G1, Chapter 1, fig:pure-lines. Johannsen turned a commercial mixture of beans into separate pure lines by letting

single self-fertilising beans found each line. Within a line the beans share one heredity and breed true.
"""

import math

from _g1_01 import CODE, bean, plant, w  # noqa: F401
from bhb.figlib import figure, tint


def sack(c, x, y):
    c.rounded_rect(x - 1.0, y - 1.1, x + 1.0, y + 0.9, 0.3, color="ink", width=1.2)
    c.segment((x - 0.5, y + 0.9), (x - 0.7, y + 1.25), color="ink", width=1.2)
    c.segment((x + 0.5, y + 0.9), (x + 0.7, y + 1.25), color="ink", width=1.2)
    c.segment((x - 0.7, y + 1.25), (x + 0.7, y + 1.25), color="ink", width=1.0)
    mix = [(-0.45, 0.3, 0.5, 0.2), (0.4, 0.4, 0.34, 0.4), (-0.1, -0.2, 0.6, 0.25),
           (0.45, -0.4, 0.4, 0.6), (-0.5, -0.5, 0.3, 0.7), (0.1, 0.55, 0.42, 0.5)]
    for dx, dy, length, shade in mix:
        bean(c, x + dx, y + dy, length=length, height=length * 0.5, fill=tint("ink", shade))


def self_loop(c, x, y):
    pts = [(x + 0.42 * math.cos(math.radians(a)), y + 0.42 * math.sin(math.radians(a)))
           for a in range(300, 10, -6)]
    c.path(pts, color="muted", width=0.9, arrow="->", smooth=True)
    c.text((x, y), "self", pos="center", size="footnotesize", color="mutedtext")


LINES = [(5.5, "line 1", 0.6, 0.25), (8.0, "line 2", 0.44, 0.5), (10.5, "line 3", 0.3, 0.72)]


@figure("g1-01-pure-lines", size=(w(0.92), 2.8), aspect="equal",
        alt="On the left, a sack labelled commercial mixture, holding beans of several sizes in different shades."
            " Arrows lead from it to three separate plants, each grown from one bean and each self-fertilising,"
            " labelled line 1, line 2, line 3. Under each plant is a small group of beans, all the same shade as its"
            " founder: line 1 all large, line 2 all middling, line 3 all small. A looping arrow on each plant is"
            " marked self, to show that each line keeps to itself generation after generation.")
def pure_lines(c):
    sack(c, 1.9, 3.3)
    c.text((1.9, 1.7), "commercial mixture", pos="below", size="footnotesize", color="mutedtext")
    c.path([(1.9, 4.65), (1.9, 5.45), (LINES[-1][0], 5.45)], color="muted", width=0.9)
    for x, name, length, shade in LINES:
        c.arrow((x, 5.45), (x, 4.97), color="muted", width=0.9)
        plant(c, x, 3.3, colour="ink", filled=True, h=0.9)
        self_loop(c, x + 0.95, 4.35)
        for k, dx in enumerate((-0.42, 0.0, 0.42)):
            bean(c, x + dx, 2.3, length=length, height=length * 0.5, fill=tint("ink", shade))
        c.text((x, 1.7), name, pos="below", size="footnotesize")
