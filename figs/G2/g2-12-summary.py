"""G2, Chapter 12, fig:g2-12-summary. Two sources of small RNAs, one protein that uses them, two results."""

import math

from _g2_12 import FIVE, RNA, THREE, blob, duplex, inch, lines
from bhb.figlib import figure, tint

LOW = tint("rna", 0.4)


@figure(
    "g2-12-summary",
    size=(5.29, 3.6),
    alt=(
        "A flow drawing. At the top left a long double strand of RNA, at the top right a hairpin. Arrows lead from both to Dicer in the middle, and from Dicer to a short "
        "double piece and to Argonaute with one short strand. From Argonaute two arrows lead down. Left: a message paired along the whole short strand is cut in two. "
        "Right: a message paired with the seed only stays whole, and less protein is made from it."
    ))
def summary(c):
    inch(c)
    duplex(c, 0.15, 1.75, 3.2, gap=0.14, low=LOW)
    lines(c, (0.95, 3.34), "long double strand", pos="above", gap=2)
    # the hairpin
    duplex(c, 3.35, 4.65, 3.2, gap=0.14, top=RNA, low=RNA)
    c.path([(4.65 + 0.12 * 1.2 * math.cos(math.radians(a)) + 0.09, 3.2 + 0.12 * math.sin(math.radians(a))) for a in range(144, -145, -12)], color=RNA, width=1.8)
    lines(c, (4.1, 3.34), "hairpin of the cell", pos="above", gap=2)
    c.arrow((1.5, 3.02), (2.12, 2.72), width=1.2), c.arrow((3.7, 3.02), (3.1, 2.72), width=1.2)
    blob(c, 2.6, 2.6, 0.46, 0.22, seed=4)
    c.text((2.6, 2.6), "Dicer")
    c.arrow((2.6, 2.34), (2.6, 2.1), width=1.2)
    duplex(c, 2.38, 2.82, 1.98, gap=0.12, low=LOW, step=0.063)
    lines(c, (2.95, 1.98), "about 22 letters", pos="right", gap=3)
    c.arrow((2.6, 1.86), (2.6, 1.68), width=1.2)
    blob(c, 2.6, 1.42, 0.62, 0.23, seed=7)
    c.text((2.6, 1.46), "Argonaute")
    c.segment((2.3, 1.29), (2.9, 1.29), color=LOW, width=2.0)
    c.arrow((2.05, 1.25), (1.6, 0.95), width=1.2), c.arrow((3.15, 1.25), (3.6, 0.95), width=1.2)
    # left: cut
    y = 0.62
    c.segment((0.2, y), (1.13, y), color=RNA, width=2.0), c.segment((1.27, y), (2.2, y), color=RNA, width=2.0)
    c.text((0.2, y), FIVE, pos="left", gap=2), c.text((2.2, y), THREE, pos="right", gap=2)
    c.segment((0.92, y - 0.13), (1.48, y - 0.13), color=LOW, width=2.0)
    for n in range(8):
        u = 0.95 + 0.071 * n
        c.segment((u, y - 0.12), (u, y - 0.02), color="muted", width=0.7)
    lines(c, (1.2, 0.4), "whole match:|the message is cut", pos="below", gap=2)
    c.segment((3.05, y), (5.0, y), color=RNA, width=2.0)
    c.text((3.05, y), FIVE, pos="left", gap=2), c.text((5.0, y), THREE, pos="right", gap=2)
    c.path([(3.88, y - 0.18), (4.05, y - 0.18), (4.17, y - 0.13), (4.42, y - 0.13)], color=LOW, width=2.0)
    for n in range(4):
        u = 4.2 + 0.065 * n
        c.segment((u, y - 0.12), (u, y - 0.02), color="muted", width=0.7)
    lines(c, (4.02, 0.4), "seed only:|less protein is made", pos="below", gap=2)
