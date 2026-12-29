"""F6, Chapter 5, fig:f6-05-summary (summary.md). The three containers, and a table that ends in a line."""

from _f6_05 import NEW, card, gentoo, head, row, say, small, struct, w
from bhb.figlib import figure, tint

W, H = w(1), 3.45


def bird(c, x, y):
    c.rounded_rect(x, y, x + 0.44, y + 0.56, 0.04, fill=tint("water", 0.85), color="ink", width=1.0)
    for i in range(3):
        v = y + 0.10 + i * 0.18
        c.segment((x + 0.05, v), (x + 0.14, v), color="muted", width=1.2)
        c.polygon([(x + 0.18, v - 0.055), (x + 0.40, v - 0.055), (x + 0.40, v + 0.055), (x + 0.18, v + 0.055)], fill="white", color="ink", width=0.6)


@figure("f6-05-summary", size=(W, H), aspect="equal",
        alt="(a) A small box birds points to a row of three boxes. (b) A card with tree sparrow 4, spotted dove 2, "
            "great egret 1. (c) A gentoo penguin beside a box with species, flipper and mass. Below, a row of three "
            "structs, and an arrow to a line through dots, solid inside the range and dashed beyond it.")
def summary(c):
    c.view(0, W, 0, H)
    head(c, 0.06, 3.30, "(a) slice, a row", pos="right")
    small(c, 0.06, 2.42, "birds", "", (0.52, 2.56), wide=0.34)
    row(c, 0.55, 2.42, ["", "", ""], wide=0.32)
    head(c, 1.84, 3.30, "(b) map, a card", pos="right")
    card(c, 1.84, 3.10, [("tree sparrow", "4"), ("spotted dove", "2"), ("great egret", "1")], left=0.95, right=0.42, high=0.235)
    head(c, 3.42, 3.30, "(c) struct, one box", pos="right")
    gentoo(c, 3.60, 2.06, 0.94, k=0.8)
    struct(c, 3.90, 2.12, "", [("species", "Gentoo"), ("flipper", "211"), ("mass", "4500")], left=0.62, right=0.70, high=0.27)
    c.segment((0.06, 1.80), (W - 0.06, 1.80), color=tint("ink", 0.7), width=0.8)
    head(c, 0.06, 1.62, "a slice of structs, a table", pos="right")
    for i in range(3):
        bird(c, 0.30 + 0.47 * i, 0.72)
        say(c, 0.52 + 0.47 * i, 0.60, str(i), color="muted")
    c.arrow((1.98, 1.00), (2.62, 1.00), width=1.6)
    say(c, 2.30, 1.16, "\\texttt{fitLine}")
    x0, y0 = 2.92, 0.22
    c.polygon([(x0 + 0.08, y0), (x0 + 1.02, y0), (x0 + 1.02, 1.42), (x0 + 0.08, 1.42)], fill=tint("wall", 0.82), color=None)
    c.arrow((x0, y0), (W - 0.08, y0), width=0.8)
    c.arrow((x0, y0), (x0, 1.56), width=0.8)

    def line(x):
        return y0 + 0.14 + 0.52 * (x - x0)

    c.segment((x0 + 0.08, line(x0 + 0.08)), (x0 + 1.02, line(x0 + 1.02)), color="accent", width=1.8)
    c.segment((x0 + 1.02, line(x0 + 1.02)), (x0 + 2.10, line(x0 + 2.10)), color="accent", width=1.4, dash="dashed")
    for d, e in ((0.14, -0.03), (0.32, 0.03), (0.48, -0.01), (0.66, 0.04), (0.80, -0.03), (0.95, -0.02)):
        c.circle((x0 + d, line(x0 + d) + e), 0.032, fill="white", color="ink", width=0.9, n=24)
    say(c, x0 + 0.55, 1.28, "inside the range")
    say(c, x0 + 1.72, 0.90, "a guess")
