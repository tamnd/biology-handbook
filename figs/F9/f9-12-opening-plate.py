"""F9, Chapter 12, fig:f9-12-opening-plate (index.md). Four objects on a shelf: a letter, a strip of bark, a flask and a book of counts."""

import math

from _f9_12 import DARK, FAINT, GREY, PALE, SOFT, book, flask, head, rect, say, w
from bhb.figlib import figure

W, H = w(1), 2.55
S = 0.86


def letter(c, x):
    """A sheet that was folded twice and stands open, with lines of writing and a broken seal."""
    y0, folds = S + 0.02, [(-0.50, 0.00), (-0.17, 0.08), (0.17, 0.00), (0.50, 0.08)]
    for k in range(3):
        (a, p), (b, q) = folds[k], folds[k + 1]
        c.polygon([(x + a, y0 + p), (x + b, y0 + q), (x + b, y0 + q + 1.05), (x + a, y0 + p + 1.05)], fill="white" if k % 2 == 0 else FAINT, color="ink", width=1.1)
        for j in range(8):
            v = 0.92 - 0.10 * j
            if j == 7 and k == 2:
                continue
            m = 0.05
            t0, t1 = m / (b - a), 1 - m / (b - a)
            c.segment((x + a + (b - a) * t0, y0 + p + (q - p) * t0 + v), (x + a + (b - a) * t1, y0 + p + (q - p) * t1 + v), color="muted", width=1.0)
    c.circle((x + 0.36, y0 + 0.14), 0.07, fill="accent", color="ink", width=0.8)


def bark(c, x):
    """A curled strip of bark that lies on the shelf, rolled in from both long sides."""
    y0, y1, x0, x1 = S + 0.01, S + 0.33, x - 0.52, x + 0.44
    c.polygon([(x0, y0), (x1, y0 + 0.04), (x1, y1 + 0.04), (x0, y1)], fill=SOFT, color="ink", width=1.1)
    for k, (a, b, v) in enumerate([(0.05, 0.30, 0.26), (0.40, 0.72, 0.27), (0.15, 0.52, 0.19), (0.62, 0.92, 0.18), (0.08, 0.34, 0.12), (0.46, 0.80, 0.10), (0.24, 0.44, 0.05), (0.70, 0.95, 0.05)]):
        c.segment((x0 + a * (x1 - x0), y0 + v + 0.01), (x0 + b * (x1 - x0), y0 + v + 0.03), color=DARK, width=1.0)
    for sx in (0.22, 0.58, 0.80):
        u = x0 + sx * (x1 - x0)
        c.path([(u, y0 + 0.02), (u + 0.02, y0 + 0.14), (u - 0.01, y0 + 0.30)], color=DARK, width=0.8)
    roll = []
    for k in range(40):
        a = -math.pi / 2 + k * 2 * math.pi * 1.6 / 39
        r = 0.19 - 0.12 * k / 39
        roll.append((x1 + 0.6 * r * math.cos(a), y0 + 0.21 + r * math.sin(a)))
    c.polygon([(x1 + 0.6 * 0.19 * math.cos(t), y0 + 0.21 + 0.19 * math.sin(t)) for t in [k * math.pi / 14 for k in range(28)]], fill=PALE, color="ink", width=1.1)
    c.path(roll, color="ink", width=1.0)


@figure("f9-12-opening-plate", size=(W, H), aspect="equal",
        alt="Four objects stand in a row on a shelf. First a folded letter with lines of writing, over the words Boston, 1716. Then a curled strip of bark, over "
        "the words Lima, 1631. Then a glass flask with a label that bears the number 191, over the words Beijing, 1971. Last an open book with short lines and "
        "a pencil, over the words Vietnam, 1991.")
def opening_plate(c):
    c.view(0, W, 0, H)
    rect(c, 0.04, S - 0.13, W - 0.04, S, fill=SOFT, color="ink", width=1.1)
    for x in (1.32, W - 1.46):
        c.polygon([(x - 0.05, S - 0.13), (x + 0.05, S - 0.13), (x + 0.05, S - 0.27)], fill=GREY, color="ink", width=0.9)
    xs = (0.70, 1.94, 3.18, 4.47)
    letter(c, xs[0])
    bark(c, xs[1])
    flask(c, xs[2], S, 1.52, level=0.42)
    top = S + 1.52 * 0.86
    c.polygon([(xs[2] - 0.13, top - 0.10), (xs[2] + 0.13, top - 0.10), (xs[2] + 0.17, top + 0.14), (xs[2] - 0.17, top + 0.14)], fill=GREY, color="ink", width=1.0)
    rect(c, xs[2] - 0.25, S + 0.16, xs[2] + 0.25, S + 0.46, fill="white", color="ink", width=0.9)
    head(c, xs[2], S + 0.31, "191")
    book(c, xs[3], S + 0.02, 1.16)
    # The pencil leans on the right page; its point stands on the shelf.
    (px, py), (qx, qy) = (xs[3] + 0.72, S + 0.12), (xs[3] + 0.44, S + 1.00)
    n = math.hypot(qx - px, qy - py)
    u, v = 0.035 * (qy - py) / n, -0.035 * (qx - px) / n
    c.polygon([(px + u, py + v), (qx + u, qy + v), (qx - u, qy - v), (px - u, py - v)], fill="accent", color="ink", width=0.9)
    c.polygon([(px + u, py + v), (px - u, py - v), (px + 0.035, S + 0.005)], fill="white", color="ink", width=0.9)
    for x, place, year in zip(xs, ("Boston", "Lima", "Beijing", "Vietnam"), ("1716", "1631", "1971", "1991")):
        head(c, x, 0.36, place)
        say(c, x, 0.15, year)
