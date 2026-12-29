"""F6, Chapter 13, fig:f6-13-summary (summary.md). Four ways to do the work."""

from _f6_13 import DARK, GONE, NEW, WOOD, drawer, head, hops, rect, say, w, worker
from bhb.figlib import figure, tint

W, H = w(1), 3.56


@figure("f6-13-summary", size=(W, H), aspect="equal",
        alt="Four panels. (a) A long row of boxes with an arrow that visits each: a walk, n steps. (b) A row of cards cut in "
            "half again and again: a sorted list, at most 16 looks for "
            "48,478 words. (c) A cabinet with one open drawer: a map, 1 question. "
            "(d) Four workers with a box each, and arrows to one sum: many hands, at best times the number of cores.")
def summary(c):
    c.view(0, W, 0, H)
    left, right = 0.08, 2.80
    c.segment((W / 2, 0.06), (W / 2, H - 0.06), color=tint("ink", 0.75), width=0.8)
    c.segment((0.06, 1.80), (W - 0.06, 1.80), color=tint("ink", 0.75), width=0.8)
    # (a) a walk
    head(c, left, 3.42, "(a) a walk", pos="right")
    for i in range(10):
        rect(c, left + 0.04 + 0.235 * i, 2.44, 0.235, 0.26, fill=NEW if i == 9 else "white", color="ink", width=0.9)
    hops(c, [left + 0.04 + 0.235 * (i + 0.5) for i in range(10)], 2.74, 0.17, color="accent", width=1.1)
    say(c, 1.30, 2.04, r"$n$ steps")
    # (b) halves
    head(c, right, 3.42, "(b) a sorted list", pos="right")
    low, high = 0, 16
    for k, middle in enumerate((8, 12, 10, 11)):
        y = 3.04 - 0.24 * k
        for i in range(16):
            rect(c, right + 0.02 + 0.147 * i, y, 0.147, 0.18, fill=NEW if i == middle else "white" if low <= i < high else GONE, color="ink" if low <= i < high else tint("ink", 0.6), width=0.7)
        if middle < 11:
            low = middle + 1
        else:
            high = middle
    say(c, 3.98, 2.04, "at most 16 looks for 48,478 words")
    # (c) a cabinet
    head(c, left, 1.62, "(c) a map", pos="right")
    x0, y0 = 0.62, 0.50
    rect(c, x0 - 0.04, y0 - 0.04, 1.44, 0.92, fill=WOOD, color="ink", width=1.1)
    rect(c, x0 - 0.08, y0 + 0.88, 1.52, 0.06, fill=DARK, color="ink", width=0.8)
    for r in range(3):
        for k in range(4):
            if (r, k) != (1, 2):
                drawer(c, x0 + 0.34 * k, y0 + 0.28 * r, 0.34, 0.28, k=0.8)
    x, y = x0 + 0.68, y0 + 0.28
    rect(c, x, y, 0.34, 0.28, fill=tint("ink", 0.35), color="ink", width=0.8)
    rect(c, x + 0.05, y + 0.04, 0.24, 0.36, fill="white", color="ink", width=0.9)
    for i in range(2):
        c.segment((x + 0.09, y + 0.32 - 0.08 * i), (x + 0.25 - 0.05 * i, y + 0.32 - 0.08 * i), color="muted", width=1.0)
    rect(c, x - 0.03, y - 0.10, 0.40, 0.24, fill=NEW, color="ink", width=1.1)
    c.circle((x + 0.17, y + 0.02), 0.022, fill="ink", color=None, n=16)
    say(c, 1.30, 0.22, "1 question")
    # (d) many hands
    head(c, right, 1.62, "(d) many hands", pos="right")
    for i in range(4):
        x = right + 0.30 + 0.60 * i
        worker(c, x, 1.12, 0.36, k=0.8)
        rect(c, x - 0.10, 0.90, 0.20, 0.17, fill="white", color="ink", width=0.9)
        c.arrow((x, 0.88), (4.00 + 0.09 * (i - 1.5), 0.66), width=1.0)
    rect(c, 3.81, 0.40, 0.38, 0.24, fill=NEW, color="ink", width=1.2)
    say(c, 4.00, 0.20, r"at best $\times$ cores")
