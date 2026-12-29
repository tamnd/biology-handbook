"""F7, Chapter 4, fig:f7-04-two-pages. A poor page and a good page about the same evening (made-up numbers)."""

import numpy as np
from _f7_04 import CODE, PAPER, box, head, inch, say  # noqa: F401
from bhb.figlib import figure, tint

RULE = "#D3E2EE"


@figure(
    "f7-04-two-pages",
    size=(5.29, 3.6),
    alt=(
        "Two notebook pages side by side. The left page is headed 'poor' and has three short lines of writing: 'warm one "
        "better again', 'same yeast as last time' and 'one thrown out', and a smear where something was rubbed out. The "
        "right page is headed 'good'. It has a date and a page number, a question, a line on what was used, a small "
        "table with two temperatures and three heights each, one number crossed out with a single line and the right one "
        "beside it, and a last line with a name."
    ))
def two_pages(c):
    inch(c)
    top, d = 3.12, 0.285
    for x0, x1, name in ((0, 2.2, "poor"), (2.38, 5.24, "good")):
        box(c, x0, 0, x1, top, fill=PAPER, width=1.0)
        for k in range(1, 11):
            c.segment((x0 + 0.05, top - k * d + 0.02), (x1 - 0.05, top - k * d + 0.02), color=RULE, width=0.5)
        head(c, (x0 + x1) / 2, top + 0.17, name)

    def at(k):
        return top - k * d + 0.115

    for k, words in ((2, "warm one better again"), (4, "same yeast as last time"), (8, "one thrown out")):
        say(c, 0.14, at(k), words, pos="right", gap=0)
    rng = np.random.default_rng(3)
    for k in range(9):
        y = at(6) - 0.12 + 0.03 * k
        c.spline([(0.2 + rng.uniform(0, 0.1), y), (0.6, y + rng.uniform(-0.03, 0.03)), (1.0, y + rng.uniform(-0.03, 0.03)), (1.3 + rng.uniform(0, 0.15), y)],
                 color=tint("muted", 0.45), width=2.4)
    x = 2.5
    say(c, x, at(1), "12 May", pos="right", gap=0)
    say(c, 5.12, at(1), "page 37", pos="left", gap=0)
    say(c, x, at(2), "Does dough rise higher when warm?", pos="right", gap=0)
    say(c, x, at(3), "Used: 100 g flour, 2 g dry yeast,", pos="right", gap=0)
    say(c, x, at(4), "bag 3, 60 g water, for each cup", pos="right", gap=0)
    say(c, x, at(5), "Plan: 60 min. Done: 70 min.", pos="right", gap=0)
    say(c, x, at(6), "height (cm)", pos="right", gap=0)
    xs = (3.42, 3.86, 4.3)
    for k, name, row in ((7, r"22~°C", ("4.1", "4.3", "4.0")), (8, r"30~°C", ("6.2", "9.6", "6.5"))):
        say(c, x + 0.1, at(k), name, pos="right", gap=0)
        for u, v in zip(xs, row, strict=True):
            c.label((u, at(k)), v, pos="center")
    c.segment((3.72, at(8)), (4.0, at(8)), color="accent", width=0.9)
    c.label((3.86, at(9)), "6.9", pos="center", color="accent")
    say(c, 4.06, at(9), "read wrong", pos="right", gap=0, color="accent")
    say(c, 5.12, at(10), "Mai", pos="left", gap=0)
