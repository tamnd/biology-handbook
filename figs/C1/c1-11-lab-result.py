"""C1, Chapter 11, fig:lab-result. The share of single cells after each treatment. The data are simulated, with one
true response per onion and a little scatter between onions. A made-up run for the lab.

Baking soda frees the most, lemon fewer than plain hot water: this fits a pectin glue that heat and alkali loosen and
acid does not."""

from bhb.figlib import figure, tint
from bhb.figlib import physics as ph

CODE = "C1"

# Simulated means and standard deviations of the share of single cells, in percent (a made-up run).
BARS = [("cold", 10, 5), ("hot", 45, 9), ("lemon", 30, 8), ("soda", 80, 7)]
assert [m for _, m, _ in BARS] == [10, 45, 30, 80]


@figure("c1-11-lab-result", size=(3.9, 2.45), aspect="auto",
        alt="A bar chart with four bars, the share of single cells from 0 to 100 percent, each with an error bar. "
            "Cold is about 10 percent, hot water about 45, hot water with lemon about 30, and hot water with baking "
            "soda about 80, the tallest, marked in the accent.")
def lab_result(c):
    ph.plot_frame(c, 0, 5, 0, 100, x="", y=r"\text{single cells}", yunit=r"\%",
                  xticks=[], yticks=[0, 50, 100])
    for i, (name, mean, sd) in enumerate(BARS, start=1):
        key = name == "soda"
        c.polygon([(i - 0.35, 0), (i + 0.35, 0), (i + 0.35, mean), (i - 0.35, mean)],
                  fill=tint("accent", 0.5) if key else tint("membrane", 0.5),
                  color="accent" if key else "ink", width=0.8)
        c.segment((i, mean - sd), (i, mean + sd), color="ink", width=0.9)
        c.segment((i - 0.15, mean + sd), (i + 0.15, mean + sd), color="ink", width=0.9)
        c.segment((i - 0.15, mean - sd), (i + 0.15, mean - sd), color="ink", width=0.9)
        label = {"cold": r"\text{cold}", "hot": r"\text{hot}", "lemon": r"\text{lemon}",
                 "soda": r"\text{soda}"}[name]
        c.text((i, -7), label, pos="below", color="accent" if key else "ink")
    c.text((2.5, 112), r"\text{simulated}", pos="center", color="mutedtext")
