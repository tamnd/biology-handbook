"""F9, Chapter 13, fig:f9-13-across-scales (07-genomes-and-machines-across-scales.md). The length of seven sequences by the year of the paper."""

import math

from _f9_13 import say, w
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(1), 3.2
SEEN = [(1970, 8, "8 letters", 1, 0), (1977, 5375, "a phage", 1, -0.05), (1981, 16569, "human mitochondrion", 1, 0.05), (1995, 1830137, "a bacterium", 1, 0.02), (1996, 12.068e6, "yeast", -1, 0.02), (1998, 97e6, "a worm", -1, 0.09),
        (2022, 3.055e9, "a human being, no gap", -1, 0)]


@figure("f9-13-across-scales", size=(W, H), aspect="equal",
        alt="A chart with the years 1965 to 2025 across and the number of letters read upwards, on a scale where each step is ten times more, from 1 to ten "
        "thousand million. Seven dots rise from left to right: 8 letters in 1970, phage phiX174 in 1977, human mitochondrion in 1981, a bacterium in 1995, "
        "baker's yeast in 1996, a worm in 1998 and a complete human genome in 2022.")
def across_scales(c):
    c.view(0, W, 0, H)
    f = ph.Frame(c, (1965, 2026), (0, 10), box=(0.52, 0.42, W - 0.16, 2.88))
    for k in range(2, 11, 2):
        c.segment(f(1965, k), f(2026, k), color="light", width=0.6)
    f.axes("", "", xticks=range(1970, 2021, 10), xticklabels=[str(k) for k in range(1970, 2021, 10)], yticks=range(0, 11, 2), yticklabels=["1", "10^{2}", "10^{4}", "10^{6}", "10^{8}", "10^{10}"], grid=False, over=(0.10, 0.12))
    say(c, 0.62, H - 0.10, "letters read", pos="right")
    say(c, (0.52 + W - 0.16) / 2, 0.09, "year")
    for year, n, words, side, dy in SEEN:
        x, y = f(year, math.log10(n))
        c.circle((x, y), 0.045, fill="accent", color="ink", width=0.7)
        say(c, x + 0.10 * side, y + dy, words, pos="right" if side > 0 else "left")
