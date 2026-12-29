"""G2, Chapter 7, fig:g2-07-poly-u. A tube with poly(U), and the counts of 1961."""

import math

from _g2_07 import CODE, PLUM, RNA, bead, inch, ribosome, say  # noqa: F401
from bhb.figlib import BACK, figure, tint

BARS = (("no RNA", 44, "44"), ("poly(U)", 39800, "39,800"), ("poly(A)", 50, "50"), ("poly(C)", 38, "38"))


def tube(c, x, y0, y1, r):
    t = [math.pi + k * math.pi / 20 for k in range(21)]
    low = [(x + r * math.cos(a), y0 + r + 0.8 * r * math.sin(a)) for a in t]
    c.path([(x - r, y1 - 0.3), *low, (x + r, y1 - 0.3)], color=None, fill=tint("water", 0.88), closed=True, layer=BACK)
    c.segment((x - r, y1 - 0.3), (x + r, y1 - 0.3), color="muted", width=0.7)
    c.path([(x - r, y1), *low, (x + r, y1)], color="ink", width=1.2)
    c.segment((x - r - 0.06, y1), (x + r + 0.06, y1), color="ink", width=1.6)


@figure(
    "g2-07-poly-u",
    size=(5.29, 2.7),
    alt=(
        "Left, a test tube with an orange strand of letters U, two-part grey ribosomes, and a chain of plum beads marked Phe "
        "that comes out of one of them. Right, a chart with four horizontal bars on a scale from 10 to 100,000 where each "
        "step is ten times the one before. No RNA 44, poly(U) 39,800, poly(A) 50, poly(C) 38."
    ))
def poly_u(c):
    inch(c)
    x, y = 0.95, 0.93
    tube(c, x, -0.02, 2.55, 0.9)
    for dx in (-0.42, 0.42):
        ribosome(c, x + dx, y - 0.075, 0.85)
    c.segment((x - 0.8, y - 0.06), (x + 0.8, y - 0.06), color=RNA, width=2.2)
    for k in range(9):
        c.text((x - 0.68 + k * 0.17, y + 0.045), r"\smash{U}\vphantom{H}")
    at = [(x + 0.42, y + 0.5), (x + 0.42, y + 0.86), (x + 0.07, y + 0.99), (x - 0.28, y + 0.86), (x - 0.55, y + 0.62)]
    c.path(at, color="ink", width=1.2)
    for p in at:
        bead(c, *p, "Phe", 0.165)
    left, unit, foot = 2.75, 0.56, 0.42
    for k in range(5):
        xx = left + k * unit
        c.segment((xx, foot), (xx, 2.42), color="light", width=0.6, layer=BACK)
        c.text((xx, foot - 0.13), ("10", "100", "1,000", "10,000", "100,000")[k])
    c.segment((left, foot), (left, 2.42), color="ink", width=1.0)
    for k, (name, n, words) in enumerate(BARS):
        y = 2.17 - k * 0.48
        z = left + (math.log10(n) - 1) * unit
        c.rounded_rect(left, y - 0.13, z, y + 0.13, 0.01, fill=RNA if n > 1000 else tint("muted", 0.4), color="ink", width=0.8)
        say(c, left - 0.02, y, name, pos="left")
        if n > 1000:
            c.text((z - 0.04, y), r"\smash{" + words + r"}\vphantom{H}", pos="left", color="white")
        else:
            say(c, z + 0.02, y, words, pos="right", halo=True)
    say(c, left + 2 * unit, 0.02, "counts in a minute for each mg")
