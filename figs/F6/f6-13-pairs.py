"""F6, Chapter 13, fig:f6-13-pairs (02-count-the-steps-of-a-program.md). All pairs of 4, 8 and 16 reads."""

from _f6_13 import head, ring, say, w
from bhb.figlib import figure

W, H = w(1), 2.24


@figure("f6-13-pairs", size=(W, H), aspect="equal",
        alt="Three circles of dots, each dot joined with each other dot by a line. (a) 4 reads, 6 pairs. (b) 8 reads, "
            "28 pairs. (c) 16 reads, 120 pairs. The third circle is almost filled with lines.")
def pairs(c):
    c.view(0, W, 0, H)
    for k, (n, lines) in enumerate(((4, 6), (8, 28), (16, 120))):
        x = W * (k + 0.5) / 3
        assert ring(c, x, 1.40, 0.74, n, dot=0.055, width=(1.2, 0.9, 0.6)[k]) == lines
        head(c, x, 0.40, f"({'abc'[k]}) {n} reads")
        say(c, x, 0.18, f"{lines} pairs")
