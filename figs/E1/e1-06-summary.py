"""E1, Chapter 6, fig:e1-06-summary (summary.md). The chapter on one page: one gene, the shape of fitness, the next
generation. Drawn for an example."""

import math

from _e1_06 import CODE, FAINT, bell, box, hill, sheet, w, words  # noqa: F401
from bhb.figlib import figure, tint


@figure("e1-06-summary", size=(w(1), 9.1 / 2.54), aspect="equal",
        alt="A picture in three rows. Top row, one gene: a bar with the share of A before selection, an arrow, a bar"
            " with a larger share; beside it a falling curve for a recessive allele that hides, and two curves that"
            " meet where the mixed pair does best. Middle row, one trait: three small fitness curves, a slope, a hill"
            " and a valley, with the names directional, stabilising and disruptive. Bottom row, the next generation:"
            " two hills with the gap S between all animals and the chosen parents, and a third hill moved by R, the"
            " fraction h squared of S.")
def summary(c):
    sheet(c, 13.4, 9.1)
    for y in (6.0, 3.35):
        c.segment((0, y), (13.4, y), color="light", width=0.9)
    words(c, 0.0, 8.8, "one gene", pos="right")
    for x0, p in ((0.6, 0.4), (2.6, 0.533)):
        box(c, x0, 6.35, x0 + 0.9, 6.35 + 1.9 * (1 - p), fill=FAINT)
        box(c, x0, 6.35 + 1.9 * (1 - p), x0 + 0.9, 8.25, fill=tint("accent", 0.45))
        c.label((x0 + 0.45, 8.25 - 0.95 * p), "A", pos="center")
        c.label((x0 + 0.45, 6.35 + 0.95 * (1 - p)), "a", pos="center")
    c.arrow((1.65, 7.3), (2.45, 7.3), width=1.2)
    for x0, name in ((5.1, "it hides when rare"), (9.6, "both alleles stay")):
        c.path([(x0, 8.2), (x0, 6.85), (x0 + 3.1, 6.85)], width=0.8)
        words(c, x0 + 1.55, 6.45, name)
        if x0 < 6:
            c.path([(x0 + 0.05 * t, 6.88 + 1.25 / (1 + 0.16 * t)) for t in range(61)], color="accent", width=1.4)
        else:
            c.segment((x0, 7.55), (x0 + 3.0, 7.55), color="muted", width=0.8, dash="dashed")
            for s in (-0.6, 0.6):
                c.path([(x0 + 0.05 * t, 7.55 + s * 0.92 ** t) for t in range(61)], color="accent", width=1.4)
    words(c, 0.0, 5.7, "one trait", pos="right")
    curves = (("directional", lambda t: 1 / (1 + math.exp(-9 * (t - 0.55)))),
              ("stabilising", lambda t: 0.05 + 0.92 * bell(t, 0.5, 0.17)),
              ("disruptive", lambda t: 0.95 - 0.88 * bell(t, 0.5, 0.17)))
    for x0, (name, fn) in zip((2.3, 6.1, 9.9), curves):
        c.path([(x0, 5.55), (x0, 4.25), (x0 + 2.9, 4.25)], width=0.8)
        c.path([(x0 + 2.8 * i / 50, 4.27 + 1.1 * fn(i / 50)) for i in range(51)], color="accent", width=1.4)
        words(c, x0 + 1.45, 3.8, name)
    words(c, 0.0, 3.02, "the next generation", pos="right")
    base, wide, sd = 0.72, 5.0, 0.17
    s, h2 = 1.4 * sd * wide, 0.5             # the best fifth of a bell-shaped trait lies 1.4 standard deviations up
    for x0, name in ((0.35, "all animals and the chosen parents"), (7.4, "their young")):
        first = x0 < 5
        mid = x0 + wide / 2
        to = s if first else s * h2
        c.segment((x0, base), (x0 + 5.8, base), width=0.8)
        words(c, x0 + 2.9, 0.28, name)
        if first:
            tail = [(mid + sd * wide * (0.84 + 0.04 * i), base + 1.4 * bell(0.84 + 0.04 * i)) for i in range(50)]
            c.path([(tail[0][0], base), *tail, (tail[-1][0], base)], color="accent", fill=tint("accent", 0.55),
                   closed=True, width=0.8)
        hill(c, x0, x0 + wide, base, 1.4, s=sd, color="ink", dash="solid" if first else "dashed")
        if not first:
            hill(c, x0 + to, x0 + to + wide, base, 1.4, s=sd, color="accent", width=1.4)
        for x in (mid, mid + to):
            c.segment((x, base), (x, 2.5), color="muted", width=0.7, dash="dashed")
        c.arrow((mid, 2.4), (mid + to, 2.4), color="accent", width=1.4)
        c.label((mid + to, 2.42), "S" if first else r"R = h^2 S", pos="right", color="accent")
