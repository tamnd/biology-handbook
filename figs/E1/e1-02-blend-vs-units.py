"""E1, Chapter 2, fig:e1-02-blend-vs-units. The shares of a trait after no, one and two generations of random mating,
under blending and under Mendel's units. Calculated."""

from math import comb

from _e1_02 import CODE, bar, frame, w  # noqa: F401
from bhb.figlib import figure


def blend(shares):
    """The shares of the young when each is the mean of two random parents. Keys are values of the trait."""
    out = {}
    for x, p in shares.items():
        for y, q in shares.items():
            out[(x + y) / 2] = out.get((x + y) / 2, 0) + p * q
    return out


def variance(shares):
    m = sum(x * p for x, p in shares.items())
    return sum(p * (x - m) ** 2 for x, p in shares.items())


START = {0.0: 0.25, 1.0: 0.5, 2.0: 0.25}
ONE = blend(START)
TWO = blend(ONE)
assert abs(ONE[1.0] - comb(4, 2) / 16) < 1e-9
assert [round(variance(s), 6) for s in (START, ONE, TWO)] == [0.5, 0.25, 0.125]


@figure("e1-02-blend-vs-units", size=(w(1), 3.5), panels=6, cols=3, aspect="auto",
        alt="Two rows of three bar charts. All have the colour value from 0 to 2 on the horizontal axis and the share of"
            " the population on the vertical axis. Both rows start with bars at 0, 1 and 2 with shares of one quarter, one"
            " half and one quarter. In the top row, blending, the bars crowd towards the middle after one generation and"
            " still more after two, and the outer bars shrink almost to nothing. In the bottom row, units, the three bars"
            " are the same in all three generations.")
def blend_units(*panels):
    rows = [("blending", (START, ONE, TWO)), ("units", (START, START, START))]
    names = ("start", "one generation", "two generations")
    for r, (name, cols) in enumerate(rows):
        for k, shares in enumerate(cols):
            c = panels[3 * r + k]
            frame(c, -0.35, 2.35, 0, 0.62, drop=0.42, lift=0.2, x="colour value", y="share",
                  xticks=[0, 1, 2], yticks=[0, 0.25, 0.5], yticklabels=["0", "0.25", "0.5"])
            wd = {3: 0.3, 5: 0.3, 9: 0.17}[len(shares)]
            for x, p in shares.items():
                bar(c, x, 0, p, wd, fill="muted" if r == 0 else "accent")
            c.caption = f"{name}, {names[k]}" if k else f"{name}, the start"
