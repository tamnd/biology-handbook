"""A1, Chapter 8, fig:a1-08-two-colours (section 2). Two dyes, one after the other, in a mother cell of a leech embryo. The numbers of cells are made up."""

from _a1_08 import PALE, head, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.35
ONE, TWO = PALE, tint("accent", 0.62)


def cell(c, x, y, r, kind):
    c.circle((x, y), r, fill=ONE if kind == 1 else TWO, color="ink", width=0.9)
    mark(c, x, y, kind)


def mark(c, x, y, kind, s=0.045):
    if kind == 1:
        c.circle((x, y), 0.028, fill="ink", color=None)
    else:
        c.segment((x - s, y - s), (x + s, y + s), color="ink", width=1.4)
        c.segment((x - s, y + s), (x + s, y - s), color="ink", width=1.4)


def needle(c, x, y, words):
    c.path([(x, y + 0.24), (x + 0.10, y + 0.46)], color="ink", width=0.9)
    c.polygon([(x + 0.075, y + 0.43), (x + 0.125, y + 0.41), (x + 0.20, y + 0.60), (x + 0.15, y + 0.62)], fill="white", color="ink", width=0.8)
    say(c, x + 0.04, y + 0.50, words, pos="left")


def body(c, x, y, kinds):
    d, h = 0.265, 0.17
    n = len(kinds)
    for k, kk in enumerate(kinds):
        hh = h * (0.78 if k in (0, n - 1) else 1)
        c.rounded_rect(x + k * d, y - hh, x + (k + 1) * d, y + hh, 0.05, fill="white", color="ink", width=0.8)
        for v in (-0.075, 0.075):
            two = kk if isinstance(kk, int) else kk[0 if v > 0 else 1]
            mark(c, x + (k + 0.5) * d, y + v, two, 0.038)
    return x + n * d


@figure("a1-08-two-colours", size=(W, H), aspect="equal",
        alt="Three rows. Row a: the first dye goes into a large mother cell at the right end, and one small daughter with one dot lies in front of it. Row b: two "
            "hours later the second dye goes in, and the row has four daughters: the first with one dot and three younger ones with a cross. Row c, on the left: "
            "what was found, a body of eight fields with one-dye cells in the front and two-dye cells behind them. On the right: what mixing would give, with "
            "both kinds of cells everywhere.")
def colours(c):
    c.view(0, W, 0, H)
    xm = 4.0
    for y, tag, words, inject, kids, kind in ((2.72, "(a)", "at the start", "first dye", [1], 1), (1.72, "(b)", "two hours later", "second dye", [2, 2, 2, 1], 2)):
        say(c, 0.02, y + 0.42, tag, pos="right")
        say(c, 0.32, y + 0.42, words, pos="right")
        needle(c, xm, y, inject)
        cell(c, xm, y, 0.24, kind)
        for k, kk in enumerate(kids):
            cell(c, xm - 0.38 - 0.25 * k, y, 0.115, kk)
        say(c, xm + 0.34, y, "mother cell", pos="right")
    say(c, xm - 0.58, 2.72, "daughter", pos="left")
    say(c, xm - 1.34, 1.72, "oldest daughter", pos="left")
    say(c, 0.02, 1.10, "(c)", pos="right")
    head(c, 1.36, 1.10, "found")
    head(c, 4.00, 1.10, "if mixed")
    e = body(c, 0.30, 0.76, [1, 1, 1, 2, 2, 2, 2, 2])
    body(c, 2.94, 0.76, [(1, 2), (2, 1), (2, 2), (1, 2), (2, 2), (2, 1), (1, 2), (2, 2)])
    for x in (0.30, 2.94):
        say(c, x, 0.43, "front", pos="right")
        say(c, x + e - 0.30, 0.43, "rear", pos="left")
    mark(c, 0.40, 0.11, 1)
    say(c, 0.50, 0.11, "first dye only", pos="right")
    mark(c, 3.04, 0.11, 2)
    say(c, 3.14, 0.11, "both dyes", pos="right")
