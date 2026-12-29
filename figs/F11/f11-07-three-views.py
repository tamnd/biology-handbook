"""F11, Chapter 7, fig:three-views. Three views on how much people owe, from fertilisation to birth and after."""

import math

from _f11_07 import CODE, mid, tint, w, words  # noqa: F401
from bhb.figlib import figure

BASE, FULL, WIDE, BIRTH = 0.55, 1.75, 1.45, 1.1


def grows(x):
    """From a fifth at fertilisation to the full height at birth."""
    t = min(x / BIRTH, 1.0)
    return 0.2 + 0.8 * (3 * t * t - 2 * t ** 3)


def later(x):
    """Near the bottom until shortly before birth, then up."""
    return 0.05 + 0.95 / (1 + math.exp(-(x - 1.1) / 0.07))


PANELS = [(("(a)~full from", "the start"), lambda x: 1.0), (("(b)~it grows",), grows), (("(c)~little", "until later"), later)]


@figure("f11-07-three-views", size=(w(1), 2.7), aspect="equal",
        alt="Three small graphs. In each, time runs from fertilisation to birth and after, and the height shows how much "
            "people owe. Full from the start: the line is high from the first point. It grows: the line begins above "
            "zero and rises to the full height at birth. Little until later: the line stays near the bottom for a long "
            "time and then rises.")
def three_views(c):
    high = FULL - BASE
    words(c, 0.05, 2.55, "how much people owe")
    for k, (title, rule) in enumerate(PANELS):
        x0 = 0.2 + 1.75 * k
        words(c, x0 + 0.08, 2.27, title)
        c.segment((x0, FULL), (x0 + WIDE, FULL), color="muted", width=0.7, dash="dashed")
        c.segment((x0 + BIRTH, BASE), (x0 + BIRTH, FULL), color="muted", width=0.7, dash="dashed")
        c.path([(x0 + WIDE * i / 60, BASE + rule(WIDE * i / 60) * high) for i in range(61)], color="series1", width=2.4)
        c.segment((x0, BASE), (x0 + WIDE + 0.1, BASE), color="ink", width=1.1, arrow="->")
        c.segment((x0, BASE), (x0, FULL + 0.2), color="ink", width=1.1, arrow="->")
        c.segment((x0 + BIRTH, BASE), (x0 + BIRTH, BASE - 0.06), color="ink", width=1.0)
        mid(c, x0 + BIRTH + 0.1, BASE - 0.16, "birth")
        words(c, x0 - 0.12, BASE - 0.16, "fertilisation")
