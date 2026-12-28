"""L5, Chapter 13, fig:l5-13-summary (summary.md). The share, the range and the two pushes in one picture."""

from _l5_13 import CODE, RED, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.1
M, C, R = 40, 50, 10
GUESS = (M + 1) * (C + 1) / (R + 1) - 1
assert round(GUESS) == 189
X0, X1 = 1.45, 4.75


def bar(c, y, wide, share, high=0.17):
    c.polygon([(X0, y), (X0 + wide, y), (X0 + wide, y + high), (X0, y + high)], fill="white", color="ink", width=0.9)
    c.polygon([(X0, y), (X0 + wide * share, y), (X0 + wide * share, y + high), (X0, y + high)], fill=RED, color="ink", width=0.9)


def place(v):
    return X0 + (X1 - X0) * (v - 100) / 300


@figure("l5-13-summary", size=(W, H), aspect="equal",
        alt="A diagram in three parts. On top a small bar for the second catch, 10 of 50 red, and a long bar for the whole place, 40 of 200 red, with the words same share. In the middle the"
            " estimate, 189, with a range from 130 to 377. At the bottom two arrows: to the left, too low, marks come back too often; to the right, too high, marks are missing.")
def summary(c):
    c.view(0, W, 0, H)
    small, large = 0.25 * (X1 - X0), X1 - X0
    say(c, 0, 2.855, "second catch", pos="right")
    say(c, 0, 2.355, "whole place", pos="right")
    bar(c, 2.77, small, R / C)
    bar(c, 2.27, large, M / 200)
    for a, b in ((0, 0), (small * R / C, large * M / 200), (small, large)):
        c.segment((X0 + a, 2.75), (X0 + b, 2.46), color="muted", width=0.8, dash="dashed")
    say(c, X0 + small + 0.08, 2.855, "10 of 50", pos="right")
    say(c, X0 + large * 0.6, 2.355, "40 of 200")
    say(c, X0 + 2.9, 2.855, "same share", color="accent")
    y = 1.5
    say(c, 0, y, "estimate", pos="right")
    c.segment((place(130), y), (place(377), y), color="ink", width=1.6)
    for v in (130, 377):
        c.segment((place(v), y - 0.07), (place(v), y + 0.07), color="ink", width=1.6)
        say(c, place(v), y - 0.19, str(v), color="mutedtext")
    c.circle((place(189), y), 0.065, color="ink", width=0.8, fill="accent")
    say(c, place(189), y + 0.2, "189")
    y = 0.62
    mid = W / 2
    c.segment((mid, y - 0.1), (mid, y + 0.1), color="ink", width=1.2)
    c.path([(mid - 0.08, y), (0.75, y)], color="rna", width=2.0, dash="dashed", arrow="->")
    c.path([(mid + 0.08, y), (W - 0.75, y)], color="accent", width=2.0, arrow="->")
    say(c, 1.65, y + 0.2, "too low")
    say(c, W - 1.65, y + 0.2, "too high")
    say(c, 1.65, y - 0.22, "marks come back too often", color="mutedtext")
    say(c, W - 1.65, y - 0.22, "marks are missing", color="mutedtext")
