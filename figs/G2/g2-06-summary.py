"""G2, Chapter 6, fig:g2-06-summary. The way from the gene to the finished message, in one picture."""

import numpy as np
from _g2_06 import BASE, CODE, DNA1, DNA2, EXON, FIVE, PLUM, RNA, THREE, blob, box, inch  # noqa: F401
from bhb.figlib import BACK, figure, tint

STEP = 0.165


def capped(c, x, y):
    c.circle((x, y), 0.09, fill="ink", color="ink")
    c.text((x - 0.09, y), FIVE, pos="left", gap=2.5)


def tail(c, x, y, n=4):
    for k in range(n):
        u = x + 0.09 + k * STEP
        c.rounded_rect(u - 0.078, y - 0.11, u + 0.078, y + 0.11, 0.015, fill=BASE["A"], color="ink", width=0.6)
        c.text((u, y), r"\smash{A}\vphantom{H}")
    c.text((x + n * STEP, y), THREE, pos="right", gap=3)


@figure(
    "g2-06-summary",
    size=(5.29, 3.5),
    alt=(
        "A drawing in four levels. At the top a plum polymerase copies double blue DNA. Below it the long RNA has a black cap at the 5' end, three orange "
        "boxes with thin lines between them, and a tail of letters A at the 3' end. In the next level the three boxes are joined, and "
        "two loops with short tails, the introns, lie at the side. At the bottom, on the other side of a grey double line with a gap, "
        "the finished message with cap and tail stands in the cytoplasm."
    ))
def summary(c):
    inch(c)
    # the nucleus above, the cytoplasm below, with one pore
    c.rounded_rect(0, 0.95, 5.27, 3.45, 0.12, fill=tint("muted", 0.92), color=None, layer=BACK)
    for y in (0.95, 0.87):
        c.path([(0, y), (2.0, y)], color="muted", width=1.8)
        c.path([(2.5, y), (5.27, y)], color="muted", width=1.8)
    c.text((5.2, 1.0), "nucleus", pos="above left", gap=2)
    c.text((5.2, 0.82), "cytoplasm", pos="below left", gap=2)
    # the gene
    y = 3.15
    for d, col in ((0.035, DNA2), (-0.035, DNA1)):
        c.path([(0.3, y + d), (4.9, y + d)], color=col, width=1.4)
    blob(c, 4.0, y, 0.33, 0.21, fill=PLUM, seed=3)
    c.text((0.3, y - 0.05), "gene", pos="below right", gap=3)
    # the precursor
    y = 2.35
    capped(c, 0.35, y)
    c.path([(0.44, y), (3.9, y)], color=RNA, width=1.6)
    for a, b, n in ((0.44, 1.0, "1"), (1.45, 2.0, "2"), (3.1, 3.9, "3")):
        box(c, a, b, y, 0.22, words=n, r=0.0)
    tail(c, 3.9, y)
    c.text((2.6, y), "intron", pos="above", gap=3)
    c.arrow((2.25, 2.98), (2.25, 2.55), color="ink", width=1.1)
    c.arrow((2.25, 2.15), (2.25, 1.7), color="ink", width=1.1)
    # joined exons and the two loops
    y = 1.45

    def message(x, y):
        capped(c, x, y)
        c.path([(x + 0.09, y), (x + 2.0, y)], color=RNA, width=1.6)
        u = x + 0.09
        for w, n in ((0.56, "1"), (0.55, "2"), (0.8, "3")):
            box(c, u, u + w, y, 0.22, words=n, r=0.0)
            u += w
        tail(c, x + 2.0, y)

    message(0.95, y)
    for x, r in ((4.15, 0.1), (4.65, 0.17)):
        t = np.linspace(-90, 270, 30) * np.pi / 180
        c.path([(x + r * np.cos(s), 1.55 + r + r * np.sin(s)) for s in t], color=RNA, width=1.6)
        c.path([(x, 1.55), (x + 0.2, 1.47)], color=RNA, width=1.6)
        c.circle((x, 1.55), 0.04, fill="ink", color="ink")
    c.arrow((2.25, 1.27), (2.25, 0.55), color="ink", width=1.1)
    message(0.95, 0.35)
    c.text((0.95, 0.25), "cap", pos="below", gap=3)
    c.text((2.95 + 2 * STEP, 0.22), "tail", pos="below", gap=3)
