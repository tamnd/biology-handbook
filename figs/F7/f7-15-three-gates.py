"""F7, Chapter 15, fig:f7-15-three-gates. One set of 10,000 made-up events, three plots in order, and two first gates."""

import numpy as np
from _f7_15 import A, B, CODE, DEAD, GFP, E, axes, head, inch, lines, say  # noqa: F401
from bhb.figlib import figure

assert A == [8501, 7503, 6805, 2701] and B == [4026, 4026, 3466, 720]
assert round(100 * A[3] / A[2]) == 40 and round(100 * B[3] / B[2]) == 21
SHOWN = 700
W, H, STEP, Y = 1.36, 1.42, 1.86, 1.25


def dots(c, at, xs, ys, keep, size=0.02, color="muted"):
    ix = [i for i in E.order[: SHOWN] if keep[i]]
    c.stipple([at(xs[i], ys[i]) for i in ix], size, color=color)


@figure(
    "f7-15-three-gates",
    size=(5.33, 3.55),
    alt=(
        "Three plots of dots in a row. 1: side light against forward light, dust in the lower left corner. A solid line A encloses the "
        "whole cloud of cells, a dashed line B only its lower half. 2: height against area, the single cells on a steep band and the "
        "stuck pairs below it. 3: red against green, dead cells on top, below them a dark and a green cloud. Below: A keeps 8,501, "
        "7,503, 6,805 and 2,701 events, 40 percent; B keeps 4,026, 4,026, 3,466 and 720, 21 percent."
    ))
def gates(c):
    inch(c)
    everything = np.ones(10000, bool)
    a = axes(c, 0.28, Y, W, H, (0, 1300), (0, 1300))
    dots(c, a, E.area, E.side, everything)
    big = [(200, 84), (200, 320), (812, 1290), (1290, 1290), (1290, 542)]
    small = [(214, 105), (214, 330), (430, 670), (430, 195)]
    c.polygon([a(u, v) for u, v in big], color="accent", width=1.4)
    c.polygon([a(u, v) for u, v in small], color="water", width=1.4, dash="dashed")
    c.text(a(1190, 1180), r"\textbf{A}", color="accent")
    c.text(a(130, 560), r"\textbf{B}", color="water")
    b = axes(c, 0.28 + STEP, Y, W, H, (0, 1300), (0, 900))
    dots(c, b, E.area, E.high, E.cells())
    c.polygon([b(180, 144), b(1115, 892), b(700, 892), b(180, 260)], color="accent", width=1.4)
    lines(c, b(1010, 270), "stuck|pairs")
    d = axes(c, 0.28 + 2 * STEP, Y, W, H, (1, 10000), (1, 10000), xlog=True, ylog=True)
    keep = E.cells() & E.single()
    dots(c, d, E.light, E.red, keep & E.living() & ~E.bright())
    dots(c, d, E.light, E.red, keep & E.living() & E.bright(), color=GFP)
    dots(c, d, E.light, E.red, keep & ~E.living(), color=DEAD)
    c.segment(d(1, 150), d(10000, 150), color="accent", width=1.4)
    c.segment(d(60, 1), d(60, 150), color="accent", width=1.4)
    say(c, d(900, 0)[0] + 0.06, d(0, 2000)[1], "dead")
    say(c, d(1200, 0)[0], d(0, 1.9)[1], "green", color=GFP)
    say(c, d(8, 0)[0], d(0, 1.9)[1], "dark")
    for k, (n, u, v) in enumerate((("1. whole cells", "forward light", "side light"), ("2. single cells", "area", "height"), ("3. living cells", "green light", "red light"))):
        x = 0.28 + k * STEP
        head(c, x + W / 2, Y + H + 0.13, n)
        say(c, x + W / 2, Y - 0.13, u)
        c.text((x - 0.12, Y + H / 2), r"\rotatebox{90}{\strut " + v + "}", box=(0.45, 2.2))
    cols = (1.1, 2.0, 2.85, 3.7, 4.72)
    y = 0.78
    for x, words in zip(cols, ("whole", "single", "living", "green", "green share"), strict=True):
        say(c, x, y, words)
    c.segment((0.1, y - 0.12), (5.2, y - 0.12), color="muted", width=0.7)
    for name, row, color, dy in (("A", A, "accent", 0.27), ("B", B, "water", 0.51)):
        head(c, 0.35, y - dy, name, color=color)
        for x, n in zip(cols, row, strict=False):
            say(c, x, y - dy, f"{n:,}")
        head(c, cols[4], y - dy, rf"{round(100 * row[3] / row[2])}\,\%", color=color)
