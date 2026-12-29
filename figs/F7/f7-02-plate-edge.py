"""F7, Chapter 2, fig:f7-02-plate-edge. Controls in order and by lot on a plate whose rim dries (made-up numbers)."""

import numpy as np
from _f7_02 import CODE, WARN, inch, say  # noqa: F401
from bhb.figlib import figure

ROWS, COLS, STEP = 8, 12, 0.2
RIM = {(r, k) for r in range(ROWS) for k in range(COLS) if r in (0, ROWS - 1) or k in (0, COLS - 1)}
assert len(RIM) == 36


def value(w):
    return 1 / 0.9 if w in RIM else 1.0


def means(controls):
    rest = [(r, k) for r in range(ROWS) for k in range(COLS) if (r, k) not in controls]
    assert len(controls) == 16 and len(rest) == 80
    return sum(map(value, controls)) / 16, sum(map(value, rest)) / 80


def draw_lots():
    """The first draw by lot in which the share of rim wells is the average one, 6 of 16."""
    for seed in range(100):
        pick = np.random.default_rng(seed).permutation(ROWS * COLS)[:16]
        wells = {(int(i) // COLS, int(i) % COLS) for i in pick}
        if len(wells & RIM) == 6:
            return wells
    raise ValueError


ORDER = {(r, k) for r in range(ROWS) for k in (0, COLS - 1)}
LOT = draw_lots()
assert [round(v, 2) for v in means(ORDER)] == [1.11, 1.03]
assert [round(v, 2) for v in means(LOT)] == [1.04, 1.04]


@figure(
    "f7-02-plate-edge",
    size=(5.29, 3.2),
    alt=(
        "Two plates of 8 by 12 wells with the 36 rim wells shaded. Panel a: 16 controls fill the first and the last "
        "column; the means are 1.11 for controls and 1.03 for samples. Panel b: the controls are scattered, six of "
        "them at the rim; both means are 1.04."
    ))
def plate(c):
    inch(c)
    for k, wells in enumerate((ORDER, LOT)):
        x0 = 2.74 * k
        c.rounded_rect(x0, 0, x0 + 2.5, 1.72, 0.08, fill="white", color="ink", width=0.9)
        for r in range(ROWS):
            for j in range(COLS):
                p = (x0 + 0.15 + STEP * j, 1.56 - STEP * r)
                c.circle(p, 0.082, fill=WARN if (r, j) in RIM else "white", color="muted", width=0.6)
                if (r, j) in wells:
                    c.circle(p, 0.048, fill="series1", color=None)
        a, b = means(wells)

        def at(v):
            return x0 + 0.35 + 1.8 * (v - 1) / 0.12

        y = -0.42
        c.segment((at(1), y), (at(1.12), y), color="ink", width=0.8)
        for v in (1.0, 1.05, 1.1):
            c.tick((at(v), y), (0, 1))
        say(c, at(1.0), y, "1.00", pos="below", gap=4)
        say(c, at(1.05), y, "1.05", pos="below", gap=4)
        say(c, at(1.1), y, "1.10", pos="below", gap=4)
        c.circle((at(a), y), 0.055, fill="series1", color="white", width=0.5)
        if k == 0:
            c.circle((at(b), y), 0.055, fill="white", color="ink", width=1.0)
            say(c, at(a), y + 0.17, "controls", color="series1")
            say(c, at(b), y + 0.17, "samples")
        else:
            c.circle((at(b), y), 0.08, color="ink", width=1.0)
            say(c, at(b) + 0.12, y + 0.17, "both the same")
        say(c, x0 + 1.25, -0.86, ("(a)~in order", "(b)~by lot")[k])
