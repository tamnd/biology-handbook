"""G2, Chapter 8, fig:g2-08-dintzis. Why the last piece made has the most label. The curves are calculated."""

import numpy as np
from _g2_08 import AMINO, CODE, inch, lead, lines, say, tint  # noqa: F401
from bhb.figlib import figure


@figure(
    "g2-08-dintzis",
    size=(5.35, 2.75),
    alt=(
        "Left: chains as bars, longer and longer from top to bottom, from the N-terminus on the left. The part that was "
        "made after the label came is coloured. In the chains that are finished first only the right end is coloured, in "
        "later ones more. Right: a graph of label against the place in the chain, from the N-terminus to the C-terminus, "
        "for a label time of half of the time for one chain. Growth from the N-terminus gives a line that rises at the "
        "right end, growth from the C-terminus the mirror image, and growth at many places a flat line."
    ))
def dintzis(c):
    inch(c)
    w, h = 1.95, 0.2
    for k, old in enumerate((0.95, 0.85, 0.75, 0.65, 0.55)):
        y = 1.72 - 0.32 * k
        c.polygon([(old * w, y), (w, y), (w, y + h), (old * w, y + h)], fill=tint(AMINO, 0.35), color=AMINO, width=0.7)
        c.polygon([(0, y), (old * w, y), (old * w, y + h), (0, y + h)], fill=tint("muted", 0.72), color="muted", width=0.7)
    say(c, 0, 0.2, "N", pos="right", gap=0)
    say(c, w, 0.2, "C", pos="left", gap=0)
    say(c, 0.45, 2.24, "before the label")
    say(c, 1.52, 2.24, "with label", color=AMINO)
    c.arrow((-0.14, 1.86), (-0.14, 0.5), color="muted", width=1.0)
    lines(c, (-0.52, 1.18), "finished|later")
    # the three ideas
    x, y, a, b = 2.55, 0.44, 1.9, 1.5
    c.arrow((x, y), (x, y + b + 0.24), color="ink", width=0.8)
    c.segment((x, y), (x + a, y), color="ink", width=0.8)
    c.path([(x, y + 0.25 * b), (x + a, y + 0.25 * b)], color="muted", width=1.5, dash="dotted")
    c.path([(x, y + b), (x + a / 2, y), (x + a, y)], color="muted", width=1.5, dash="dashed")
    c.path([(x, y), (x + a / 2, y), (x + a, y + b)], color=AMINO, width=2.2)
    say(c, x, 0.2, "N", pos="right", gap=0)
    say(c, x + a, 0.2, "C", pos="left", gap=0)
    say(c, x + a / 2, 0.2, "place")
    say(c, x + 0.02, y + b + 0.36, "label")
    lines(c, (x + 1.4, y + b + 0.1), "from N to C", color=AMINO)
    lines(c, (x + 0.58, y + b + 0.1), "from C to N")
    lines(c, (x + a / 2, y + 0.74), "many places")
