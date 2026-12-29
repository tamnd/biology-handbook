"""L1, Chapter 9, fig:l1-09-ladybird-meals (03-how-much-one-eater-eats.md). Meals of an adult ladybird in one day at two temperatures."""

import numpy as np

from _l1_09 import CODE, dot_bar, frame, meals, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.75
FIT = {25: (1.08, 0.0064), 15: (0.95, 0.041)}          # search rate per day and handling time in days, our fit
INK = {25: "accent", 15: "ink"}
B1, B2 = (0.42, 0.50, 2.46, 2.30), (3.12, 0.50, 5.16, 2.30)


@figure("l1-09-ladybird-meals", size=(W, H), aspect="equal",
        alt="Two graphs side by side. Left: aphids eaten in one day against aphids in the dish, from 0 to 128. At 25 degrees the dots rise from 4 to 73.5 along a line that bends. At 15 degrees they"
            " rise from 3.4 to 19.7 along a line that becomes nearly flat. Right: the share eaten against the same axis. At 25 degrees it stays near 0.9 up to 32 aphids and falls to 0.57 at 128. At"
            " 15 degrees it falls from 0.84 to 0.15.")
def ladybird_meals(c):
    c.view(0, W, 0, H)
    left = frame(c, (0, 140), (0, 90), "aphids in the dish", "eaten in one day", xticks=(0, 32, 64, 96, 128), yticks=(0, 20, 40, 60, 80), box=B1)
    right = frame(c, (0, 140), (0, 1.1), "aphids in the dish", "share eaten", xticks=(0, 32, 64, 96, 128), yticks=(0, 0.25, 0.5, 0.75, 1), yticklabels=("0", "0.25", "0.5", "0.75", "1"), box=B2)
    for t, (a, h) in FIT.items():
        n = np.linspace(0, 134, 200)
        e = a * n / (1 + a * h * n)
        c.path(left.pts(n, e), color=INK[t], width=1.2)
        c.path(right.pts(n, a / (1 + a * h * n)), color=INK[t], width=1.2)
        for off, mean, se in meals(t):
            dot_bar(c, *left(off, mean), se * abs(left.ky), 0.025, INK[t])
            dot_bar(c, *right(off, mean / off), se / off * abs(right.ky), 0.025, INK[t])
    say(c, *left(66, 66), "25 °C", color="accent")
    say(c, *left(104, 27), "15 °C")
    say(c, *right(104, 0.80), "25 °C", color="accent")
    say(c, *right(100, 0.33), "15 °C")
