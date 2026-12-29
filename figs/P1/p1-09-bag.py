"""P1, Chapter 9, fig:p1-09-bag (04-three-numbers-on-the-fertilizer-bag.md). What is in 25 kg of 16-16-8: the heights are in the ratio of the masses."""

from _p1_09 import PALE, lead, sack, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.1
N, P, K = 25 * 0.16, 25 * 0.16 * 0.436, 25 * 0.08 * 0.830
PARTS = [N, P, K, 25 - N - P - K]
FOOT, HIGH = 0.42, 2.55


@figure("p1-09-bag", size=(W, H), aspect="equal",
        alt="Left: a sack with the numbers 16-16-8 and the mass 25 kilograms. Right: a tall bar of 25 kilograms, split from the top into nitrogen 4.0, phosphorus 1.7, potassium "
            "1.7 and the rest, 17.6. A line under the bar says sugar, starch and fat: 0.")
def bag(c):
    c.view(0, W, 0, H)
    sack(c, 0.86, FOOT, 1.36, 1.95)
    say(c, 0.86, FOOT + 0.32, "25 kg")
    x0, x1 = 2.02, 2.60
    y = FOOT + HIGH
    names = [("nitrogen, 4.0 kg", 0.0), ("phosphorus, 1.7 kg", 0.02), ("potassium, 1.7 kg", -0.04), ("the rest, 17.6 kg:", 0.10)]
    fills = [tint("series1", 0.35), tint("series2", 0.35), tint("series3", 0.35), PALE]
    for m, (t, d), f in zip(PARTS, names, fills, strict=True):
        h = m / 25 * HIGH
        c.polygon([(x0, y - h), (x1, y - h), (x1, y), (x0, y)], fill=f, color="ink", width=0.8)
        lead(c, (x1, y - h / 2), (x1 + 0.22, y - h / 2 + d))
        say(c, x1 + 0.26, y - h / 2 + d, t, pos="right")
        y -= h
    u = FOOT + PARTS[3] / 25 * HIGH / 2 + 0.10
    say(c, x1 + 0.26, u - 0.20, "oxygen, hydrogen, chlorine,", pos="right")
    say(c, x1 + 0.26, u - 0.40, "sulfur, calcium", pos="right")
    say(c, (x0 + x1) / 2 + 0.85, 0.18, "sugar, starch and fat: 0 kg")
