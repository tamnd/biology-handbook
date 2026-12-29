"""F6, Chapter 8, fig:f6-08-chance-lengths (06-frames-by-chance.md). Open frames of at least so many codons, by chance and in lambda.

The numbers are the output of examples/F6/c08chance (region drawing of its session.txt): 1,000 shuffles, seed 8.
"""

import os

import numpy as np

from _f6_08 import DATA, lead, say, w
from bhb.figlib import figure, tint

W, H = w(0.9), 3.40
LEFT, RIGHT, LOW, HIGH = 0.78, W - 0.14, 0.62, 3.06


def across(codons):
    return LEFT + (RIGHT - LEFT) * codons / 620


def up(count):
    return LOW + (HIGH - LOW) * (np.log10(count) + 3.3) / 7.3


def rows():
    """The limit, the frames of the phage and the mean of the shuffles, from the session of the program."""
    with open(os.path.join(DATA, "examples", "F6", "c08chance", "session.txt"), encoding="utf-8") as f:
        part = f.read().split("region drawing\n")[1].split("// endregion")[0]
    return [(int(a), int(b), float(c)) for a, b, c in (line.split() for line in part.splitlines() if not line.startswith("$"))]


@figure("f6-08-chance-lengths", size=(W, H), aspect="equal",
        alt="A chart with the limit in codons from 0 to 600 on the horizontal axis and the number of open frames with at least that many codons on the vertical axis, on a scale of powers of ten from 0.001 to 10,000. The dots for the shuffled "
            "genome fall on a nearly straight line from about 1,100 at zero, through 10 at 100 codons. They end near 0.001 at 280 codons. The dots for the phage fall in the same way at first, then bend away, with 67 at 100, 30 at 200 and "
            "4 at 540 codons.")
def lengths(c):
    c.view(0, W, 0, H)
    data = rows()
    found = {a: (b, d) for a, b, d in data}
    assert len(data) == 31 and found[100] == (67, 9.554) and found[200][0] == 30 and found[540][0] == 4 and found[280][1] == 0.001 and found[300][1] == 0
    for p, name in zip(range(-3, 5), ("0.001", "0.01", "0.1", "1", "10", "100", "1,000", "10,000")):
        c.segment((LEFT, up(10.0 ** p)), (RIGHT, up(10.0 ** p)), color=tint("ink", 0.86), width=0.6)
        say(c, LEFT - 0.06, up(10.0 ** p), name, pos="left")
    c.segment((LEFT, LOW), (LEFT, HIGH), width=0.9)
    c.segment((LEFT, LOW), (RIGHT, LOW), width=0.9)
    for v in range(0, 601, 100):
        c.segment((across(v), LOW), (across(v), LOW - 0.05), width=0.8)
        say(c, across(v), LOW - 0.17, str(v))
    say(c, (LEFT + RIGHT) / 2, 0.13, "at least so many codons before the stop")
    say(c, 0.04, HIGH + 0.20, "number of open frames", pos="right")
    chance = [(across(a), up(d)) for a, _, d in data if d > 0]
    phage = [(across(a), up(b)) for a, b, _ in data]
    c.path(chance, color=tint("series2", 0.45), width=1.0)
    c.path(phage, color=tint("series1", 0.45), width=1.0)
    for x, y in chance:
        c.circle((x, y), 0.042, n=24, fill="white", color="series2", width=1.4)
    for x, y in phage:
        c.circle((x, y), 0.038, n=24, fill="series1", color="series1", width=0.6)
    say(c, across(330), up(45), "phage lambda", pos="right", color="series1")
    lead(c, (across(328), up(42)), (across(284), up(17)))
    say(c, across(245), up(0.32), "shuffled letters,", pos="right", color="series2")
    say(c, across(245), up(0.032), "mean of 1,000 shuffles", pos="right", color="series2")
