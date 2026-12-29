"""F6, Chapter 8, fig:f6-08-base-content (02-the-letters-of-lambda-counted.md). Share of G and C along the genome."""

import numpy as np

from _f6_08 import genes, genome, rect, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.40
LEFT, RIGHT, LOW, HIGH = 0.62, W - 0.12, 1.42, 3.14    # the box of the chart
N = 48502


def across(letter):
    return LEFT + (RIGHT - LEFT) * letter / 50000


def up(percent):
    return LOW + (HIGH - LOW) * (percent - 20) / 50


@figure("f6-08-base-content", size=(W, H), aspect="equal",
        alt="A line chart above a map of genes on one scale from letter 1 to letter 48,502. The chart shows the share of G and C in windows of 1,000 letters. It stays between 51 and 61 percent up to letter 22,000, falls to a low of 31 "
            "percent near letter 23,500, and then moves between 35 and 53 percent. A dashed line marks the mean of the whole genome, 49.9 percent. Under it, the genes on the strand of the file are boxes above a line, and the genes on "
            "the other strand are boxes below it. The boxes of the left part, up to about letter 19,600, are marked head and tail.")
def content(c):
    c.view(0, W, 0, H)
    dna = genome()
    share = [100 * sum(s in "GC" for s in dna[i:i + 1000]) / len(dna[i:i + 1000]) for i in range(0, N, 1000)]
    mid = [min(i + 500, (i + N) / 2) for i in range(0, N, 1000)]
    mean = 100 * sum(s in "GC" for s in dna) / N
    assert 51 < min(share[:22]) and max(share[:22]) < 61 and np.argmin(share) == 23 and 49.8 < mean < 49.95
    for p in range(20, 71, 10):
        c.segment((LEFT, up(p)), (RIGHT, up(p)), color=tint("ink", 0.85), width=0.6)
        say(c, LEFT - 0.06, up(p), str(p), pos="left")
    c.segment((LEFT, LOW), (LEFT, HIGH), width=0.9)
    c.segment((LEFT, LOW), (RIGHT, LOW), width=0.9)
    say(c, LEFT - 0.30, HIGH + 0.17, r"G and C, \%", pos="right")
    c.segment((LEFT, up(mean)), (RIGHT, up(mean)), width=1.2, dash="dashed")
    say(c, RIGHT, up(mean) + 0.19, r"mean 49.9 \%", pos="left")
    way = np.array([(across(m), up(s)) for m, s in zip(mid, share)])
    c.path(way, color="series3", width=2.0)
    # the genes on the same scale
    line, tall = 0.86, 0.15
    for strand, first, last, _ in genes():
        y = line + 0.03 if strand == "+" else line - 0.03 - tall
        rect(c, across(first), y, across(last), y + tall, fill=tint("protein", 0.55), color="ink", width=0.5)
    c.segment((across(1), line), (across(N), line), width=1.4)
    a, b = across(1), across(19600)
    c.path([(a, line + 0.24), (a, line + 0.30), (b, line + 0.30), (b, line + 0.24)], width=0.9)
    say(c, (a + b) / 2, line + 0.41, "head and tail")
    for v in range(0, 50001, 10000):
        c.segment((across(v), 0.50), (across(v), 0.45), width=0.8)
        say(c, across(v), 0.34, f"{v:,}" if v else "0")
    c.segment((LEFT, 0.50), (RIGHT, 0.50), width=0.8)
    say(c, (LEFT + RIGHT) / 2, 0.11, "place in the genome, in letters")
