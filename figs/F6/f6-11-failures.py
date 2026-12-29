"""F6, Chapter 11, fig:f6-11-failures (06-when-the-bootstrap-fails.md). (a) The output of c11cover. (b) The largest value of
10,000 resamples, the same as in c11largest."""

from collections import Counter

from _f6_11 import PCG, SAMPLE, penguin, rect, resample, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.20
COVER = {3: 73, 5: 85, 10: 90, 20: 92, 50: 94}  # percent, the printed output of examples/F6/c11cover
LOW, TOP = 0.72, 2.55


def left(i):
    return 0.62 + 0.42 * i


def high(percent):
    return LOW + (percent - 70) / 30 * (TOP - LOW)


def right(mass):
    return 3.22 + (mass - 5100) / 1300 * 1.92


@figure("f6-11-failures", size=(W, H), aspect="equal",
        alt="Two graphs. Graph a has the number of birds in the sample, 3, 5, 10, 20 and 50, on the horizontal axis, and the percentage of intervals that hold the true mean on the vertical axis, from 70 to 100. The points climb from the lower left "
            "to just under a dashed line at 95. Graph b shows the heaviest bird of a resample. A tall bar with 65 percent stands at 5,800 g, with shorter bars to its left. To the right of it there is nothing but a dashed line at 6,300 g, marked the true heaviest, with a penguin.")
def failures(c):
    c.view(0, W, 0, H)
    say(c, 0.10, 3.06, "(a) intervals with the true mean", pos="right")
    c.segment((0.42, LOW), (2.55, LOW), color="ink", width=1.0)
    c.segment((0.42, LOW), (0.42, TOP + 0.08), color="ink", width=1.0)
    for v in (70, 80, 90, 100):
        c.segment((0.37, high(v)), (0.42, high(v)), color="ink", width=0.8)
        say(c, 0.38, high(v), str(v), pos="left")
    say(c, 0.48, TOP + 0.24, r"\%")
    c.segment((0.42, high(95)), (2.55, high(95)), color="accent", width=1.2, dash="dashed")
    say(c, 2.55, high(95) + 0.14, "promised: 95", pos="left", color="accent")
    spots = [(left(i), high(v)) for i, v in enumerate(COVER.values())]
    c.path(spots, color="muted", width=1.0)
    for i, (n, v) in enumerate(COVER.items()):
        c.circle(spots[i], 0.045, n=30, fill="ink", color="ink", width=0.5)
        say(c, left(i) + (0.10 if i < 2 else 0.0), high(v) - (0.17 if i else 0.03), str(v), pos="right" if i < 2 else "center")
        say(c, left(i), LOW - 0.16, str(n))
    say(c, 1.48, 0.26, "birds in the sample")

    dice = PCG(11)
    top = Counter(max(SAMPLE[i] for i in resample(dice)) for _ in range(10000))
    assert top[5800] == 6454 and max(top) == 5800
    say(c, 2.88, 3.06, "(b) heaviest bird of a resample", pos="right")
    c.segment((3.02, LOW), (W - 0.04, LOW), color="ink", width=1.0)
    for mass, n in top.items():
        if mass >= 5200:
            y = LOW + n / 10000 / 0.72 * (TOP - LOW)
            c.polygon(rect(right(mass) - 0.055, LOW, right(mass) + 0.055, y), fill=tint("ink", 0.55), color="ink", width=0.7)
            if n > 1000:
                say(c, right(mass), y + 0.12, f"{n / 100:.0f}" + r"\,\%")
    for v in (5300, 5800, 6300):
        c.segment((right(v), LOW), (right(v), LOW - 0.05), color="ink", width=0.8)
        say(c, right(v), LOW - 0.16, f"{v:,}")
    c.segment((right(6300), LOW), (right(6300), 1.98), color="accent", width=1.3, dash="dashed")
    penguin(c, "Gentoo", right(6300) - 0.03, 2.02, 0.56, k=0.7)
    say(c, right(6300) - 0.06, 1.42, "the true", pos="left", color="accent")
    say(c, right(6300) - 0.06, 1.24, "heaviest", pos="left", color="accent")
    say(c, 4.10, 0.26, "body mass, g")
