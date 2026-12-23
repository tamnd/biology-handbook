"""F2, Chapter 6, fig:across-scales. Five rising steps, from one hydrogen bond to the whole planet, each the same net
of water seen at a larger size."""

import math

from _f2_06 import CODE, OIL, WATER, water_molecule, w  # noqa: F401
from bhb.figlib import figure, tint


def one_bond(c, x, y):
    a = water_molecule(c, (x - 0.3, y - 0.05), r=0.09, angle=0, color=WATER)
    water_molecule(c, (x + 0.3, y - 0.05), r=0.09, angle=180, color=WATER)
    c.segment((x - 0.1, y - 0.05), (x + 0.1, y - 0.05), color="accent", width=0.7, dash="dotted")


def net(c, x, y):
    water_molecule(c, (x, y), r=0.08, angle=90, color=WATER)
    for k in range(4):
        ang = 90 * k + 45
        p = (x + 0.42 * math.cos(math.radians(ang)), y + 0.42 * math.sin(math.radians(ang)))
        water_molecule(c, p, r=0.07, angle=ang + 180, color=WATER)
        c.segment((x + 0.12 * math.cos(math.radians(ang)), y + 0.12 * math.sin(math.radians(ang))),
                  (p[0] - 0.1 * math.cos(math.radians(ang)), p[1] - 0.1 * math.sin(math.radians(ang))),
                  color="accent", width=0.6, dash="dotted")


def cell(c, x, y):
    c.circle((x, y), 0.46, color=WATER, width=1.0, fill=tint(WATER, 0.8))
    for dx, dy in [(-0.18, 0.12), (0.16, -0.14)]:
        c.circle((x + dx, y + dy), 0.05, color="accent", width=0.6, fill=tint("accent", 0.5))
        c.circle((x + dx, y + dy), 0.12, color=WATER, width=0.4, dash="dotted")
    c.circle((x + 0.18, y + 0.2), 0.1, color=OIL, width=0.7, fill=tint(OIL, 0.5))


def pond(c, x, y):
    c.rounded_rect(x - 0.5, y - 0.4, x + 0.5, y + 0.3, 0.05, color=WATER, width=0.8, fill=tint(WATER, 0.82))
    c.polygon([(x - 0.5, y + 0.18), (x + 0.5, y + 0.18), (x + 0.5, y + 0.3), (x - 0.5, y + 0.3)],
              color=WATER, width=0.5, fill=tint(WATER, 0.55))
    c.polygon([(x - 0.18, y + 0.18), (x + 0.02, y + 0.18), (x - 0.02, y + 0.33), (x - 0.22, y + 0.33)],
              color="muted", width=0.5, fill="white")
    c.circle((x + 0.1, y - 0.15), 0.05, color="ink", width=0.5, fill=tint("ink", 0.6))


def earth(c, x, y):
    c.circle((x, y), 0.46, color=WATER, width=1.0, fill=tint(WATER, 0.6))
    for dx, dy, r in [(-0.15, 0.12, 0.16), (0.2, -0.1, 0.13), (0.05, 0.28, 0.1)]:
        c.circle((x + dx, y + dy), r, color=OIL, width=0.5, fill=tint(OIL, 0.45))


STEPS = [
    (one_bond, ["two molecules,", "one bond"], "the smallest"),
    (net, ["one molecule,", "four bonds"], "the net"),
    (cell, ["a cell"], "ions and membranes"),
    (pond, ["a pond"], "floating ice, life below"),
    (earth, ["the planet"], "oceans steady the climate"),
]


@figure("f2-06-across-scales", size=(w(1), 3.0), aspect="auto",
        alt="A ladder of five steps rising in size from left to right. Step one, two water molecules joined by one"
            " hydrogen bond. Step two, one molecule bonded to four neighbours in the shifting net. Step three, a"
            " single cell, mostly water, holding its ions each in a shell and its oily parts gathered into membranes."
            " Step four, a pond with a lid of floating ice and liquid water below. Step five, the Earth seen from"
            " space, its oceans steadying the climate. An arrow along the bottom reads: the same hydrogen bond at"
            " every scale.")
def across_scales(c):
    for i, (icon, title, note) in enumerate(STEPS):
        x = 1.0 + i * 2.3
        base = 0.4 + i * 0.5
        c.rounded_rect(x - 0.9, base - 0.25, x + 0.9, base, 0.06, color="muted", width=0.7, fill=tint("ink", 0.92))
        icon(c, x, base + 0.7)
        for k, line in enumerate(title):
            c.text((x, base + 1.3 + 0.3 * k), line, pos="center", size="footnotesize")
        c.text((x, base - 0.45), note, pos="below", size="footnotesize", color="mutedtext")
    c.text((5.5, -0.5), "the same hydrogen bond at every scale \u2192", pos="below", size="footnotesize",
           color="accent")
