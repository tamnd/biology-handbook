"""F6, Chapter 11, fig:f6-11-bootstrap-means (05-the-bootstrap-interval.md). The 10,000 means of the program c11bootstrap."""

import numpy as np

from _f6_11 import PCG, SAMPLE, rect, resample, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.10
X0, X1, STEP = 4400, 5560, 20
LEFT, RIGHT, LOW, TOP = 0.25, W - 0.20, 0.78, 2.52
TRUTH = 5076  # the mean of the 123 gentoo penguins of the table


def at(mass):
    return LEFT + (mass - X0) / (X1 - X0) * (RIGHT - LEFT)


@figure("f6-11-bootstrap-means", size=(W, H), aspect="equal",
        alt="A histogram of 10,000 means over the body mass from 4,400 to 5,550 g. The bars form a hill with its top near 4,975. The bars from 4,660 to 5,295 are dark and those outside are pale. A bracket under the dark bars is marked 95 percent of "
            "the means. A solid line at 4,975 is marked our ten birds, and a dashed line at 5,076 is marked all 123 birds.")
def bootstrap_means(c):
    c.view(0, W, 0, H)
    dice = PCG(11)
    means = sorted(sum(SAMPLE[i] for i in resample(dice)) / 10 for _ in range(10000))
    low, high = means[250], means[9749]
    assert (low, high) == (4660.0, 5295.0) and sum(SAMPLE) / 10 == 4975
    edges = np.arange(low - 2.5 - 20 * STEP, high + 2.5 + 20 * STEP + 1, STEP)
    counts, _ = np.histogram(means, bins=edges)
    for a, n in zip(edges, counts):
        if n and a > X0:
            inside = low - 5 < a < high
            c.polygon(rect(at(a), LOW, at(a + STEP), LOW + (TOP - LOW) * n / counts.max()), fill=tint("ink", 0.55 if inside else 0.88), color="white" if inside else "muted", width=0.4)
    c.segment((LEFT, LOW), (RIGHT, LOW), color="ink", width=1.0)
    for v in range(4400, 5501, 200):
        c.segment((at(v), LOW), (at(v), LOW - 0.05), color="ink", width=0.8)
        say(c, at(v), LOW - 0.17, f"{v:,}")
    y = 0.42
    c.path([(at(low), y + 0.06), (at(low), y), (at(high), y), (at(high), y + 0.06)], color="accent", width=1.5)
    say(c, at((low + high) / 2), y - 0.13, r"95\,\% of the means: 4,660 to 5,295", color="accent")
    say(c, RIGHT, 0.12, "body mass, g", pos="left")
    c.segment((at(4975), LOW), (at(4975), 2.72), color="ink", width=1.4)
    say(c, at(4975) - 0.05, 2.80, "our ten birds: 4,975", pos="left")
    c.segment((at(TRUTH), LOW), (at(TRUTH), 2.72), color="accent", width=1.4, dash="dashed")
    say(c, at(TRUTH) + 0.05, 2.80, "all 123 birds: 5,076", pos="right", color="accent")
