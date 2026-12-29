"""F7, Chapter 15, fig:f7-15-summary. The chapter on one page: count, gate, correct, look."""

from _f7_15 import CELL, CODE, DEAD, GFP, GLOW, axes, card, cell, head, hill, inch, lines, say  # noqa: F401
from bhb.figlib import figure, tint

W, H = 2.56, 1.66


def count(c, x, y):
    a = axes(c, x - 1.0, y - 0.35, 2.0, 0.8, (1, 10000), (0, 1.1), xlog=True)
    for m, f in ((10, CELL), (1000, GLOW)):
        c.path(hill(a, m, 0.17, 1.0, m / 5, m * 5), closed=True, fill=f, width=0.9)
    c.segment(a(200, 0), a(200, 1.1), color="accent", width=1.2, dash="dashed")
    say(c, x, y - 0.56, "a mean that no cell has")


def gate(c, x, y):
    for k, (n, w) in enumerate((("whole", 1.7), ("single", 1.5), ("living", 1.36), ("green", 0.54))):
        v = y + 0.36 - 0.21 * k
        c.polygon([(x - 0.45, v - 0.075), (x - 0.45 + w * 0.84, v - 0.075), (x - 0.45 + w * 0.84, v + 0.075), (x - 0.45, v + 0.075)], fill=tint("accent", 0.6) if k < 3 else GLOW, color="ink", width=0.7)
        say(c, x - 0.52, v, n, pos="left", gap=0)
    say(c, x, y - 0.56, "a count after each gate")


def correct(c, x, y):
    for j, row in enumerate((("", "green dye", "yellow dye"), ("green window", "80", "10"), ("yellow window", "20", "90"))):
        for i, t in enumerate(row):
            if t:
                say(c, x + (-0.68, 0.22, 0.88)[i], y + 0.3 - 0.24 * j, t)
    c.segment((x - 1.15, y + 0.18), (x + 1.2, y + 0.18), color="muted", width=0.7)
    say(c, x, y - 0.56, "one tube for each colour")


def look(c, x, y):
    for dx, words in ((-0.6, "how much?"), (0.6, "where?")):
        cell(c, x + dx, y + 0.08, 0.3, fill="#A9D9B5" if dx < 0 else CELL)
        if dx > 0:
            for u, v in ((-0.12, 0.1), (0.12, 0.08), (0.0, -0.12), (0.17, -0.07), (-0.16, -0.06)):
                c.circle((x + dx + u, y + 0.08 + v), 0.035, fill=GFP, color=None)
        say(c, x + dx, y - 0.56, words)


@figure(
    "f7-15-summary",
    size=(5.33, 3.5),
    alt=(
        "Four panels. Count each cell: two peaks with a dashed line between them. Gate in order: four bars, whole, single, living and "
        "green, each shorter. Correct the colours: a table with 80, 10, 20 and 90. Look: an evenly green cell under the "
        "question how much, and a cell with spots under the question where."
    ))
def summary(c):
    inch(c)
    for k, (title, draw) in enumerate((("Count each cell", count), ("Gate in order", gate), ("Correct the colours", correct), ("Count or look", look))):
        x = W / 2 + (W + 0.12) * (k % 2)
        y = -(H + 0.12) * (k // 2)
        card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
        head(c, x - W / 2 + 0.12, y + H / 2 - 0.15, title, pos="right", gap=0)
        draw(c, x, y)
