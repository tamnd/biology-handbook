"""F7, Chapter 12, fig:f7-12-turned-down. What is left of a protein after a knockdown, and the work that it still does."""

import numpy as np
from _f7_12 import CODE, inch, say  # noqa: F401
from bhb.figlib import figure


NONE, HIT = (104, 91, 105), (20, 27, 19)
assert sum(NONE) / 3 == 100 and sum(HIT) / 3 == 22


def work(a, k):
    return a * (1 + k) / (a + k)


assert round(work(0.22, 0.05), 2) == 0.86 and round(work(0.22, 2), 2) == 0.30
HIGH = 1.95


def axes(c, left, wide, ticks, top, title, fmt):
    c.arrow((left, 0), (left, HIGH + 0.18), width=0.7)
    c.segment((left, 0), (left + wide, 0), width=0.7)
    for t in ticks:
        c.tick((left, HIGH * t / top), (1, 0))
        c.label((left, HIGH * t / top), fmt(t), pos="left", gap=3, size="footnotesize", tick=True)
    say(c, left - 0.3, HIGH + 0.36, title, pos="right", gap=0)


@figure(
    "f7-12-turned-down",
    size=(5.29, 3.2),
    alt=(
        "Panel a: two groups of three dots, about 100 with an RNA that fits nothing and about 22 with an RNA that "
        "fits Y. Panel b: work done against amount left. The curve of a protein in plenty rises steeply and is at "
        "0.86 when 0.22 is left. The curve of a scarce protein is almost straight and is at 0.30 there."
    ))
def turned_down(c):
    inch(c)
    axes(c, 0.32, 1.85, (0, 50, 100), 110, "protein Y that is left", str)
    for g, (vals, name) in enumerate(((NONE, "fits nothing"), (HIT, "fits Y"))):
        x = 0.82 + 0.92 * g
        m = sum(vals) / 3
        c.segment((x - 0.34, HIGH * m / 110), (x + 0.34, HIGH * m / 110), color="muted", width=1.0)
        for k, v in enumerate(vals):
            c.circle((x - 0.2 + 0.2 * k, HIGH * v / 110), 0.05, fill="series1", color="white", width=0.5)
        say(c, x, -0.16, name)
    say(c, 1.28, -0.38, "small RNA")
    say(c, 0.02, -0.7, "(a)", pos="right", gap=0)
    left, wide, top = 2.9, 2.15, 1.08
    axes(c, left, wide, (0, 0.5, 1), top, "work that gets done", lambda t: f"{t:g}")

    def at(a, w):
        return left + 0.98 * wide * a, HIGH * w / top

    for t in (0.5, 1):
        c.tick((at(t, 0)[0], 0), (0, 1))
        c.label((at(t, 0)[0], 0), f"{t:g}", pos="below", gap=3, size="footnotesize", tick=True)
    grid = np.linspace(0, 1, 80)
    for k, color in ((0.05, "series1"), (2, "series2")):
        c.polyline([at(a, work(a, k)) for a in grid], color=color, width=1.8)
        c.circle(at(0.22, work(0.22, k)), 0.05, fill=color, color="white", width=0.5)
    c.segment(at(0.22, 0), at(0.22, 1.04), color="muted", width=0.9, dash="dashed")
    say(c, at(0.27, 0)[0], HIGH * 0.79 / top, "0.86", pos="right", gap=0, color="series1")
    say(c, at(0.27, 0)[0], HIGH * 0.23 / top, "0.30", pos="right", gap=0, color="series2")
    say(c, at(0.52, 0)[0], HIGH * 0.84 / top, "plenty", color="series1")
    say(c, at(0.99, 0)[0], HIGH * 0.5 / top, "scarce", pos="left", gap=0, color="series2")
    say(c, left + wide / 2, -0.38, "amount left")
    say(c, left - 0.3, -0.7, "(b)", pos="right", gap=0)
