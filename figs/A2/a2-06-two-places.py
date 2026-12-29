"""A2, Chapter 6, fig:a2-06-two-places (01-how-fast-is-a-touch.md). The trial of Helmholtz with the nerve and the muscle of a frog. The nerve between the two places is drawn to its own scale. The bars of time are a scheme."""

import numpy as np

from _a2_06 import GREY, MEAT, NERVE, PALE, closed, hatch, head, lead, line, oval, say, tube, w
from bhb.figlib import figure

W, H = w(1), 2.95
ONE, TWO = 1.55, 3.05          # the places of the wires in part a


@figure("a2-06-two-places", size=(W, H), aspect="equal",
        alt="Panel a: a frog's calf muscle hangs from a clamp, and its nerve lies stretched to the right, 60 millimetres long. A pair of wires touches the nerve near the muscle at "
            "place 1, another pair touches the far end at place 2. The muscle pulls a small lever below it. Panel b: two bars of time, one below the other. Each bar begins with a "
            "shock and ends with the pull. The bar for place 2 has the same grey part as the bar for place 1 and in addition an accent coloured part, marked extra time.")
def two_places(c):
    c.view(0, W, 0, H)
    say(c, 0.02, H - 0.12, "(a)", pos="right")
    # stand and clamp
    c.polygon([(0.14, 0.12), (0.20, 0.12), (0.20, 2.70), (0.14, 2.70)], fill=GREY, color="ink", width=0.8)
    c.polygon([(0.04, 0.06), (0.62, 0.06), (0.62, 0.13), (0.04, 0.13)], fill=GREY, color="ink", width=0.8)
    c.polygon([(0.10, 2.40), (0.86, 2.40), (0.86, 2.48), (0.10, 2.48)], fill=GREY, color="ink", width=0.8)
    # muscle with its tendons, and the lever
    c.segment((0.76, 2.40), (0.76, 2.24), color="ink", width=2.4)
    c.segment((0.76, 1.14), (0.76, 0.62), color="ink", width=1.4)
    c.polygon(closed((0.76, 2.28), (0.60, 2.05), (0.58, 1.75), (0.68, 1.35), (0.76, 1.10), (0.84, 1.35), (0.95, 1.75), (0.92, 2.05)), fill=MEAT, color="ink", width=1.2)
    for m in (-0.09, 0, 0.09):
        line(c, (0.76 + 0.5 * m, 2.14), (0.76 + m, 1.80), (0.76 + 0.4 * m, 1.36), width=0.6, color=GREY)
    c.polygon([(0.30, 0.58), (1.30, 0.58), (1.30, 0.64), (0.30, 0.64)], fill=PALE, color="ink", width=0.9)
    c.polygon([(0.33, 0.58), (0.25, 0.42), (0.41, 0.42)], fill=GREY, color="ink", width=0.8)
    c.segment((0.20, 0.42), (0.46, 0.42), color="ink", width=1.0)
    c.segment((0.20, 0.42), (0.14, 0.42), color="ink", width=1.0)
    c.arrow((1.22, 0.72), (1.22, 1.02), color="ink", width=1.4)
    say(c, 1.32, 0.86, "pull", pos="right")
    say(c, 1.18, 1.30, "muscle")
    lead(c, (1.02, 1.38), (0.84, 1.56))
    # nerve with two pairs of wires
    c.polygon(tube([(0.90, 1.92), (1.15, 1.98), (ONE, 1.94), (2.30, 1.94), (TWO, 1.94), (3.16, 1.94)], 0.075), fill=NERVE, color="ink", width=0.9)
    say(c, (ONE + TWO) / 2, 2.12, "nerve")
    for x, words in ((ONE, "place 1"), (TWO, "place 2")):
        for d in (-0.05, 0.05):
            c.path([(x + d, 1.98), (x + d, 2.24), (x + 2.2 * d, 2.36), (x + 2.2 * d, 2.50)], color="accent", width=1.4)
        say(c, x, 2.62, words)
    c.arrow((ONE + 0.74, 1.62), (ONE, 1.62), color="ink", width=0.9)
    c.arrow((ONE + 0.74, 1.62), (TWO, 1.62), color="ink", width=0.9)
    for x in (ONE, TWO):
        c.segment((x, 1.54), (x, 1.84), color="ink", width=0.6)
    say(c, (ONE + TWO) / 2, 1.46, "60 mm")
    # part b
    say(c, 3.42, H - 0.12, "(b)", pos="right")
    x0, same, more = 3.46, 1.08, 0.60
    for y, extra, words in ((1.98, 0, "place 1"), (1.12, more, "place 2")):
        head(c, x0, y + 0.31, words, pos="right")
        if extra:
            c.polygon([(x0, y - 0.13), (x0 + extra, y - 0.13), (x0 + extra, y + 0.13), (x0, y + 0.13)], fill="accent", color="ink", width=1.0)
        a, b = x0 + extra, x0 + extra + same
        box = [(a, y - 0.13), (b, y - 0.13), (b, y + 0.13), (a, y + 0.13)]
        c.polygon(box, fill=PALE, color="ink", width=1.0)
        hatch(c, box, 0.075)
    say(c, x0 + more / 2, 0.80, "extra time")
    say(c, x0 + more + same / 2, 0.80, "the same")
    say(c, x0 + more + same / 2, 0.64, "in both")
    c.arrow((x0, 0.40), (W - 0.06, 0.40), color="ink", width=1.0)
    say(c, x0, 0.24, "shock", pos="right")
    say(c, W - 0.06, 0.24, "time", pos="left")
