"""F7, Chapter 12, fig:f7-12-four-bars. A rescue in four bars, with made-up numbers."""

from _f7_12 import BLUE, CODE, SHADE, cell, inch, say  # noqa: F401
from bhb.figlib import figure


BARS = [
    ("with|the gene", (52, 47, 55), True, None),
    ("without|the gene", (1, 0, 2), False, None),
    ("gene|put back", (44, 50, 41), False, "full"),
    ("empty|carrier", (1, 2, 0), False, "empty"),
]
HIGH, TOP = 1.7, 60


@figure(
    "f7-12-four-bars",
    size=(5.29, 3.5),
    alt=(
        "A chart with four bars and three dots on each: with the gene about 51 colonies, without it 1, gene put "
        "back 45, empty carrier 1. Under each bar a cell is drawn: with a blue stretch in its chromosome, with a "
        "gap, with a gap and a ring that carries blue, and with a gap and an empty ring."
    ))
def four_bars(c):
    inch(c)
    c.arrow((0.42, 0), (0.42, HIGH + 0.12), width=0.7)
    c.segment((0.42, 0), (5.15, 0), width=0.7)
    for t in (0, 20, 40, 60):
        c.tick((0.42, HIGH * t / TOP), (1, 0))
        c.label((0.42, HIGH * t / TOP), str(t), pos="left", gap=3, size="footnotesize", tick=True)
    say(c, 0.12, HIGH + 0.3, "colonies from 100 cells", pos="right", gap=0)
    for k, (words, vals, chromosome, ring) in enumerate(BARS):
        x = 1.05 + 1.17 * k
        m = sum(vals) / 3
        c.rounded_rect(x - 0.3, 0, x + 0.3, HIGH * m / TOP, 0.005, fill=BLUE if m > 5 else SHADE, color="ink", width=0.8)
        for j, v in enumerate(vals):
            c.circle((x - 0.18 + 0.18 * j, HIGH * v / TOP), 0.045, fill="series1", color="white", width=0.5)
        cell(c, x, -0.42, chromosome, ring)
        for j, row in enumerate(words.split("|")):
            say(c, x, -0.89 - 0.17 * j, row)
