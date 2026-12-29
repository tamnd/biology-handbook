"""M2, Chapter 10, fig:m2-10-four-needs. Four needs of a cell and four ways through the same places."""

import numpy as np
from _m2_10 import SUGAR, coin, inch, square
from bhb.figlib import figure, tint

GREY = "#C3C8CF"
Y = {"g": 1.20, "f": 0.82, "t": 0.44, "p": 0.06}
WORDS = {"g": "glucose 6-phosphate", "f": "fructose 6-phosphate", "t": "triose phosphate", "p": "pyruvate"}
NUMBER = {"g": 6, "f": 6, "t": 3, "p": 3, "r": 5}


def small_map(c, x, y, title, on, squares=0, coins=0):
    """The places with the ways of `on` in dark, as pairs of letters: "gr" is from glucose 6-phosphate to pentose."""
    at = {k: np.array([x + 1.40, y + v]) for k, v in Y.items()}
    at["r"] = np.array([x + 2.36, y + 0.98])
    c.text((x, y + 1.50), title, pos="right", gap=0)
    ways = {"gf": "fg", "ft": "tf", "tp": None, "gr": None, "rf": "fr", "rt": "tr"}
    for way, back in ways.items():
        turn = back in on
        a, b = (back if turn else way)
        lit = way in on or turn
        p, q = at[a], at[b]
        d = (q - p) / np.linalg.norm(q - p)
        r = 0.098
        if lit:
            c.arrow(p + (r + 0.01) * d, q - (r + 0.02) * d, color="ink", width=1.6)
        else:
            c.path([p + r * d, q - r * d], color=GREY, width=1.2)
    used = {k for w in on for k in w}
    for k, p in at.items():
        lit = k in used
        c.circle(p, 0.092, fill=tint(SUGAR, 0.6) if lit else "white", color=SUGAR if lit else GREY, width=1.0)
        c.label(p, str(NUMBER[k]), pos="center", color="ink" if lit else "muted")
        if k in WORDS:
            c.text(p - (0.092, 0), WORDS[k], pos="left", gap=2, color="ink" if lit else "muted")
    c.text(at["r"] + (0, 0.092), "pentose", pos="above", gap=1, color="ink")
    for k in range(squares):
        square(c, (x + 1.72 + 0.18 * k, y + 1.29), cut=True, word=None)
    for k in range(coins):
        coin(c, (x + 1.68 + 0.2 * k, y + 0.20), word=None)


@figure("m2-10-four-needs", size=(5.29, 3.6),
        alt="Four small maps with the same places: glucose 6-phosphate at the top left, pentose phosphate at the top right,"
            " fructose 6-phosphate and triose phosphate below, pyruvate at the bottom. Map a, ribose: arrows go down"
            " glycolysis and back through the swaps to pentose. Map b, both: one arrow from glucose 6-phosphate to pentose."
            " Map c, NADPH: a circle through pentose, the swaps and back up to glucose 6-phosphate. Map d, NADPH and ATP:"
            " through pentose, the swaps, and down to pyruvate.")
def draw(c):
    inch(c)
    small_map(c, 0.0, 1.80, "(a)~ribose", {"gf", "ft", "fr", "tr"})
    small_map(c, 2.68, 1.80, "(b)~ribose and NADPH", {"gr"}, squares=2)
    small_map(c, 0.0, 0.0, "(c)~NADPH", {"gr", "rf", "rt", "tf", "fg"}, squares=2)
    small_map(c, 2.68, 0.0, "(d)~NADPH and ATP", {"gr", "rf", "rt", "ft", "tp"}, squares=2, coins=2)
