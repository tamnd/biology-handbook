"""E4, Chapter 4, fig:e4-04-summary (summary.md). Six witnesses of the change on one line of time; ages in million years, from the sections."""

from _e4_04 import BRASS, CODE, GAS, RUST, SAND, rect, say, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.3
X0, X1, Y0 = 0.14, W - 0.14, 0.52


def X(age):
    return X0 + (3200 - age) * (X1 - X0) / 3200


ROWS = [             # from, to, end of a dashed part, colour, label, place of the label
    (3080, 2400, None, BRASS, "round pyrite in river sand", "right"),
    (3200, 2430, 2220, SAND, "odd part of sulfur", "right"),
    (3000, 1800, None, RUST, "great banded iron formations", "right"),
    (2310, 0, None, tint("accent", 0.6), "red beds on land", "in"),
    (2018, 0, None, GAS, "fossil cells of cyanobacteria", "in"),
    (400, 0, None, tint("muted", 0.2), "wildfire charcoal", "left"),
]


@figure("e4-04-summary", size=(W, H), aspect="equal",
        alt="A time axis from 3,200 million years ago to today with six bars. Round pyrite in river sand: 3,080 to 2,400. Odd part of sulfur: up to 2,430, then dashed to 2,220. Great"
            " banded iron formations: 3,000 to 1,800. Red beds: 2,310 to today. Fossil cells of cyanobacteria: 2,018 to today. Wildfire charcoal: 400 to today. A shaded column from 2,450"
            " to 2,220 is the Great Oxidation Event.")
def summary(c):
    c.view(0, W, 0, H)
    c.polygon(rect(X(2450), Y0, X(2220), 2.98), fill=tint("dna", 0.8), color=None)
    say(c, X(2335), 3.12, "Great Oxidation Event")
    for k, (a, b, dash, fill, words, where) in enumerate(ROWS):
        y = 2.72 - 0.4 * k
        lo, hi = y - 0.12, y + 0.12
        c.polygon(rect(X(a), lo, X(b), hi), fill=fill, color=None if a == 3200 else "ink", width=0.8)
        if a == 3200:       # this bar goes on to the left, so its end is open
            c.path([(X(a), lo), (X(b), lo), (X(b), hi), (X(a), hi)], color="ink", width=0.8)
        end = X(b)
        if dash:
            end = X(dash)
            for z in (lo, hi):
                c.segment((X(b), z), (end, z), color="ink", width=0.8, dash="dashed")
            c.segment((end, lo), (end, hi), color="ink", width=0.8, dash="dashed")
        if where == "right":
            say(c, max(end, X(2220)) + 0.08, y, words, pos="right", gap=0)
        elif where == "in":
            say(c, X(1005), y, words)
        else:
            say(c, X(a) - 0.08, y, words, pos="left", gap=0)
    c.segment((X0, Y0), (X1, Y0), color="ink", width=0.9)
    for t in range(0, 3201, 500):
        c.segment((X(t), Y0 - 0.06), (X(t), Y0), color="ink", width=0.8)
        say(c, X(t), Y0 - 0.17, f"{t // 1000},{t % 1000:03d}" if t >= 1000 else str(t))
    say(c, (X0 + X1) / 2, 0.1, "million years ago")
