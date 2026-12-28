"""C1, Chapter 11, fig:lab-result. The share of single cells after each treatment. The data are simulated, with one
true response per onion and a little scatter between onions. A made-up run for the lab.

Baking soda frees the most, lemon fewer than plain hot water: this fits a pectin glue that heat and alkali loosen and
acid does not."""

from _c1_kit import plot_in
from bhb.figlib import figure, tint
from bhb.figlib import physics as ph

CODE = "C1"

# Simulated means and standard deviations of the share of single cells, in percent (a made-up run).
BARS = [("cold", 10, 5), ("hot", 45, 9), ("lemon", 30, 8), ("soda", 80, 7)]
assert [m for _, m, _ in BARS] == [10, 45, 30, 80]


@figure("c1-11-lab-result", size=(3.9, 2.45), alt="A bar chart with four bars, the share of single cells from 0 to 100 percent, each with an error bar. "
            "Cold is about 10 percent, hot water about 45, hot water with lemon about 30, and hot water with baking "
            "soda about 80, the tallest, marked in the accent.")
def lab_result(c):
    f = plot_in(c, 3.9, 2.45, (0, 4), (0, 100), "", "single cells (\\%), simulated", left=0.4, foot=0.3, right=0.2, xticks=[], yticks=[0, 50, 100])
    for i, (name, mean, err) in enumerate(BARS):
        x, col = i + 0.5, "accent" if name == "soda" else "ink"
        c.polygon(f.pts([x - 0.32, x + 0.32, x + 0.32, x - 0.32], [0, 0, mean, mean]), fill=tint(col, 0.65), color=col, width=0.9)
        c.segment(f(x, mean - err), f(x, mean + err), color="ink", width=1.0)
        for y in (mean - err, mean + err):
            c.segment(f(x - 0.1, y), f(x + 0.1, y), color="ink", width=1.0)
        c.text(f(x, 0), {"cold": "cold", "hot": "hot water", "lemon": "with lemon", "soda": "with soda"}[name], pos="below", color=col, gap=4)
