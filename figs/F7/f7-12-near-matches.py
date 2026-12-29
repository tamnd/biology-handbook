"""F7, Chapter 12, fig:f7-12-near-matches. Near matches of words of 20 letters on chromosome I of baker's yeast, counted by data/F7/yeast-chromosome-one/count.py."""

import math
from math import comb

from _f7_12 import CODE, SHADE, inch, say  # noqa: F401
from bhb.figlib import figure


PLACES = 460398  # 2 x (230218 - 19) windows of 20 letters
DRAWN = {4: 0.13, 5: 1.22, 6: 10.89, 7: 67.4, 8: 332.8}  # count.py --lot
OWN, MIXED, WORDS = 348, 59, 2000  # count.py --own, with and without "shuffled"
HIGH = 1.95


def expected(k):
    return PLACES * comb(20, k) * 3**k / 4**20


BY_LOT = 1000 * sum(expected(k) for k in range(4))
assert round(BY_LOT) == 14 and round(expected(4), 2) == 0.16 and round(expected(8)) == 346


@figure(
    "f7-12-near-matches",
    size=(5.29, 3.3),
    alt=(
        "Panel a: places with 4 to 8 wrong letters on a logarithmic axis. The line for letters by lot rises from "
        "0.16 to 346, and the dots for 200 words drawn by lot lie on it. Panel b: words with a near match "
        "elsewhere, in 1,000. The sum gives 14, the shuffled chromosome 30, and the real chromosome 174."
    ))
def near_matches(c):
    inch(c)
    left, wide = 0.45, 2.0

    def at(k, v):
        return left + 0.2 + 0.4 * (k - 4), HIGH * (math.log10(v) + 1) / 3.75

    c.arrow((left, 0), (left, HIGH + 0.12), width=0.7)
    c.segment((left, 0), (left + wide, 0), width=0.7)
    for t in (0.1, 1, 10, 100):
        y = at(4, t)[1]
        c.tick((left, y), (1, 0))
        c.label((left, y), f"{t:g}", pos="left", gap=3, size="footnotesize", tick=True)
    c.polyline([at(k, expected(k)) for k in range(4, 9)], color="muted", width=1.5)
    for k, v in DRAWN.items():
        c.circle(at(k, v), 0.055, fill="series1", color="white", width=0.5)
        say(c, at(k, 1)[0], -0.14, str(k))
    say(c, left + wide / 2, -0.37, "wrong letters")
    say(c, 0.1, HIGH + 0.3, "places for one word", pos="right", gap=0)
    say(c, 0.1, -0.7, "(a)", pos="right", gap=0)
    x0 = 2.85
    c.segment((x0, 0), (x0 + 2.4, 0), width=0.7)
    for j, (v, words, fill) in enumerate(((BY_LOT, "by lot", "white"), (1000 * MIXED / WORDS, "shuffled", SHADE), (1000 * OWN / WORDS, "real", "series1"))):
        x = x0 + 0.4 + 0.8 * j
        h = 1.75 * v / 174
        c.rounded_rect(x - 0.24, 0, x + 0.24, h, 0.005, fill=fill, color="ink", width=0.8)
        say(c, x, h + 0.14, f"{round(v)}")
        say(c, x, -0.14, words)
    say(c, x0 + 1.2, -0.37, "chromosome")
    say(c, x0, HIGH + 0.3, "near match, in 1,000 words", pos="right", gap=0)
    say(c, x0, -0.7, "(b)", pos="right", gap=0)
