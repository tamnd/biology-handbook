"""F5, Chapter 14, fig:f5-14-births-deaths (07-births-and-deaths-in-one-count.md). One mean for three pairs of rates,
and forty made-up colonies for each pair, run event by event with the exact method of chance."""

import math
import random

from _f5_14 import CODE, axes, sheet, w, words  # noqa: F401
from bhb.figlib import figure

SIZE = (w(1), 2.85)
PAIRS = ((0.2, 0.0), (0.5, 0.3), (1.2, 1.0))
START, DAYS, COLONIES = 10, 5, 40


def colony(b, d, rng):
    n, t = START, 0.0
    while n:
        t += rng.expovariate((b + d) * n)
        if t > DAYS:
            break
        n += 1 if rng.random() < b / (b + d) else -1
    return n


@figure("f5-14-births-deaths", size=SIZE,
        alt="Panel a: a rounded box, cells, with an arrow in and an arrow out, and one curve of the mean from 10 to"
            " 27.2 in five days. Panel b: three columns of forty dots about a dashed line at 27.2, close together for"
            " the first pair of rates and far apart for the last.")
def births(c):
    sheet(c, *SIZE)
    words(c, 0.0, 2.6, "(a)", pos="right")
    words(c, 2.55, 2.6, "(b)", pos="right")
    c.rounded_rect(0.88, 2.02, 1.62, 2.38, 0.07, color="ink", width=1.0, fill="white")
    words(c, 1.25, 2.2, "cells")
    c.segment((0.35, 2.2), (0.88, 2.2), width=1.1, arrow="->")
    c.segment((1.62, 2.2), (2.15, 2.2), width=1.1, arrow="->")
    words(c, 0.6, 2.38, "$b\\,N$")
    words(c, 1.9, 2.38, "$d\\,N$")
    f = axes(c, (0, 5), (0, 30), (0.42, 0.48, 2.1, 1.45), [(q, str(q)) for q in (0, 1, 2, 3, 4, 5)],
             [(q, str(q)) for q in (0, 10, 20, 30)], "days", "mean number of cells", drop=0.33)
    c.path([f(5 * i / 60, START * math.exp(0.2 * 5 * i / 60)) for i in range(61)], color="accent", width=1.3)
    g = axes(c, (0, 3), (0, 100), (3.02, 0.62, 5.05, 2.2), [], [(q, str(q)) for q in (0, 25, 50, 75, 100)], "",
             "cells after five days")
    c.segment(g(0, 27.2), g(3, 27.2), color="accent", width=0.9, dash="dashed")
    rng = random.Random(27)
    for k, (b, d) in enumerate(PAIRS):
        counts = sorted(colony(b, d, rng) for _ in range(COLONIES))
        used = {}
        for n in counts:
            slot = used.setdefault(round(n / 3.2), [])
            i = len(slot)
            slot.append(n)
            c.point(g(k + 0.5 + 0.052 * ((i + 1) // 2) * (1 if i % 2 else -1), n), r=1.15)
        words(c, g(k + 0.5, 0)[0], 0.47, f"$b = {b}$")
        words(c, g(k + 0.5, 0)[0], 0.29, f"$d = {d:g}$" if d < 1 else f"$d = {d}$")
