"""F12, Chapter 8, fig:f12-08-two-streets (06-a-tree-in-the-street.md). The most common street trees of Berlin and of Ha Noi, on one scale.

The counts are those of the two cities: Berlin at the end of 2025 (all street trees), Ha Noi in September 2024 (streets of 12 inner districts).
"""

from _f12_08 import BARK, GREEN, SUN, WATER, curve, head, rect, say, stroke, tint, tree, trunk, w
from bhb.figlib import figure

W, H = w(1), 3.46
BERLIN = [("lime", 150.6), ("maple", 91.2), ("oak", 39.9), ("plane", 24.8), ("horse chestnut", 20.2)]
HANOI = [("sấu", 26.4), ("bằng lăng", 17.5), ("phượng vĩ", 16.0), ("hoa sữa", 14.4), ("muồng", 12.5), ("xà cừ", 10.4)]
X0 = 1.24                       # where the bars begin
UNIT = 3.30 / 160               # inches for a thousand trees
STEP = 0.225


def bars(c, y, rows, fill):
    for i, (name, n) in enumerate(rows):
        t = y - STEP * i
        say(c, X0 - 0.07, t, name, pos="left")
        rect(c, X0, t - 0.075, X0 + UNIT * n, t + 0.075, fill, "ink", 0.7)
        say(c, X0 + UNIT * n + 0.05, t, f"{n:.1f}", pos="right")


def bare(c, x, y, high):
    trunk(c, x, y, y + 0.50 * high, 0.10)
    for a, b, v in ((-0.30, 0.90, 0.40), (0.30, 0.92, 0.40), (-0.13, 1.0, 0.46), (0.14, 1.0, 0.46)):
        p = curve([(x, y + v * high), (x + 0.6 * a * high, y + (v + 0.6 * (b - v)) * high), (x + a * high, y + b * high)], 21)
        stroke(c, p, BARK, 2.4)
        for i, m in ((8, 1), (12, -1), (15, 1)):
            q = p[i]
            stroke(c, curve([q, q + [m * 0.05 * high, 0.07 * high], q + [m * 0.09 * high, 0.17 * high]], 9), BARK, 1.2)


@figure("f12-08-two-streets", size=(W, H), aspect="equal",
        alt="Two bar charts with one scale, thousands of trees. Berlin, end of 2025: lime 150.6, maple 91.2, oak 39.9, plane 24.8, horse chestnut 20.2. Ha Noi, 12 inner districts, 2024: "
            "sấu 26.4, bằng lăng 17.5, phượng vĩ 16.0, hoa sữa 14.4, muồng 12.5, xà cừ 10.4. Beside each chart stands a small tree, bare for the winter in Berlin and green in Ha Noi.")
def two_streets(c):
    c.view(0, W, 0, H)
    head(c, X0, H - 0.13, "Berlin, thousands of trees", pos="right")
    bars(c, H - 0.40, BERLIN, tint(WATER, 0.45))
    y = H - 0.40 - STEP * 5 - 0.12
    head(c, X0, y, "Ha Noi, thousands of trees", pos="right")
    bars(c, y - 0.27, HANOI, tint(GREEN, 0.45))
    bare(c, 4.46, 2.02, 0.74)
    c.path([(4.00, 2.02), (4.92, 2.02)], color="ink", width=1.0)
    tree(c, 4.00, 0.18, 0.98, 0.52, "hanoi", 1.0, 0.13)
    c.path([(3.40, 0.18), (4.60, 0.18)], color="ink", width=1.0)
