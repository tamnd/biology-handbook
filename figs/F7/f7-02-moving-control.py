"""F7, Chapter 2, fig:f7-02-moving-control. A lane with many proteins; the loading control itself moves (made up)."""

import numpy as np
from _f7_02 import CODE, PALE, band, inch, lines, say  # noqa: F401
from bhb.figlib import figure, tint

COOL = {"X": 100, "Pgk1": 200, "rest": 9700}
WARM = {"X": 300, "Pgk1": 400, "rest": 9700}
X_RISE = WARM["X"] / COOL["X"]
BY_PGK = X_RISE / (WARM["Pgk1"] / COOL["Pgk1"])
BY_ALL = X_RISE / (sum(WARM.values()) / sum(COOL.values()))
assert sum(COOL.values()) == 10000 and sum(WARM.values()) == 10400
assert X_RISE == 3 and BY_PGK == 1.5 and round(BY_ALL, 1) == 2.9


@figure(
    "f7-02-moving-control",
    size=(5.29, 3.0),
    alt=(
        "Two lanes, cool and warm, with many grey bands. In the warm lane X is three times and Pgk1 twice as strong, "
        "and the rest is the same. A chart gives the rise of X: per cell 3.0, divided by Pgk1 1.5, divided by all "
        "bands 2.9."
    ))
def moving(c):
    inch(c)
    high = 2.3
    y_x, y_p = 1.86, 0.86
    rng = np.random.default_rng(12)
    ys, y = [], high - 0.12
    while y > 0.12:
        if min(abs(y - y_x), abs(y - y_p)) > 0.075:
            ys.append((y, float(rng.uniform(0.12, 0.62))))
        y -= float(rng.uniform(0.066, 0.115))
    for k, (name, amount) in enumerate((("25", COOL), ("37", WARM))):
        x = 0.86 + 0.78 * k
        c.rounded_rect(x - 0.32, 0, x + 0.32, high, 0.02, fill=PALE, color="ink", width=0.8)
        for y, s in ys:
            band(c, x, y, s, 0.5, "muted", 0.06)
        band(c, x, y_x, amount["X"] / 320, 0.54, "series1", 0.13)
        band(c, x, y_p, amount["Pgk1"] / 420, 0.54, "series2", 0.13)
        say(c, x, high + 0.14, f"{name} °C")
    say(c, 0.48, y_x, "X", pos="left", gap=0, color="series1")
    say(c, 0.48, y_p, "Pgk1", pos="left", gap=0, color="series2")
    x0, wide = 3.55, 1.55
    say(c, x0 + wide / 2, high + 0.14, "rise of X")
    c.segment((x0, 0.32), (x0, 2.2), color="ink", width=0.8)
    c.segment((x0 + wide, 0.24), (x0 + wide, 2.2), color="muted", width=0.9, dash="dashed")
    for y, words, v, color in ((1.88, "for each|cell", X_RISE, tint("series1", 0.35)), (1.25, "divided|by Pgk1", BY_PGK, tint("series2", 0.35)), (0.62, "divided|by all", BY_ALL, tint("muted", 0.35))):
        c.rounded_rect(x0, y - 0.16, x0 + wide * v / 3, y + 0.16, 0.005, fill=color, color="ink", width=0.7)
        lines(c, (x0 - 0.06, y), words, pos="left", align="right", gap=0)
        c.text((x0 + wide * v / 3 - 0.06, y), f"${v:.1f}$", pos="left", gap=0)
    say(c, x0 + wide, 0.1, "true rise")
