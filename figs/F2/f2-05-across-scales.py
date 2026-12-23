"""F2, Chapter 5, fig:across-scales. Five rising steps, from one hydrogen bond to a whole gecko, each adding more
weak bonds. The same rule holds at every scale: many weak bonds, a firm hold, an easy release."""

import math

from _f2_05 import CODE, DNA, w  # noqa: F401
from bhb.figlib import figure, tint

WATERC = "water"


def one_bond(c, x, y):
    c.circle((x - 0.18, y), 0.09, color="ink", width=0.7)
    c.circle((x + 0.18, y), 0.09, color="ink", width=0.7)
    c.segment((x - 0.09, y), (x + 0.09, y), color="accent", width=0.7, dash="dotted")


def base_pair(c, x, y):
    c.rounded_rect(x - 0.3, y - 0.14, x - 0.05, y + 0.14, 0.04, color=DNA, width=0.7, fill=tint(DNA, 0.8))
    c.rounded_rect(x + 0.05, y - 0.14, x + 0.3, y + 0.14, 0.04, color=DNA, width=0.7, fill=tint(DNA, 0.8))
    for k in (-0.06, 0.06):
        c.segment((x - 0.05, y + k), (x + 0.05, y + k), color="accent", width=0.6, dash="dotted")


def helix(c, x, y):
    for s in (-1, 1):
        pts = [(x + s * 0.18 * math.cos(t), y - 0.3 + 0.08 * t) for t in [i * 0.4 for i in range(8)]]
        c.spline(pts, color=DNA, width=0.9)


def fold_membrane(c, x, y):
    c.circle((x - 0.18, y), 0.16, color="protein", width=0.8, fill=tint("membrane", 0.4))
    for dx in (0.12, 0.26):
        c.circle((x + dx, y + 0.18), 0.06, color="signal", width=0.5, fill=tint("signal", 0.5))
        c.segment((x + dx, y + 0.12), (x + dx, y - 0.1), color="membrane", width=0.6)


def gecko(c, x, y):
    c.circle((x, y + 0.05), 0.18, color="ink", width=0.8, fill=tint("ink", 0.85))
    for a in (210, 250, 290, 330):
        p = (x + 0.22 * math.cos(math.radians(a)), y + 0.05 + 0.22 * math.sin(math.radians(a)))
        c.segment((x, y + 0.05), p, color="ink", width=0.7)


STEPS = [
    (one_bond, ["one hydrogen", "bond"], "~20 kJ/mol"),
    (base_pair, ["one base", "pair"], "2 or 3 bonds"),
    (helix, ["a gene"], "thousands"),
    (fold_membrane, ["protein,", "membrane"], "a whole surface"),
    (gecko, ["a gecko"], "~a billion contacts"),
]


@figure("f2-05-across-scales", size=(w(1), 3.0), aspect="auto",
        alt="A ladder of five rising steps, left to right. Step one, a single hydrogen bond between two atoms, about"
            " 20 kilojoules per mole. Step two, one base pair, two or three hydrogen bonds. Step three, a short DNA"
            " helix, thousands of bonds. Step four, a folded protein and a patch of membrane, a whole surface. Step"
            " five, a gecko, about a billion van der Waals contacts. Along the bottom: each step adds more weak"
            " bonds.")
def across_scales(c):
    for i, (icon, title, note) in enumerate(STEPS):
        x = 1.0 + i * 2.3
        base = 0.4 + i * 0.5
        c.rounded_rect(x - 0.9, base - 0.25, x + 0.9, base, 0.06, color="muted", width=0.7,
                       fill=tint("ink", 0.92))
        icon(c, x, base + 0.7)
        for k, line in enumerate(title):
            c.text((x, base + 1.25 + 0.3 * k), line, pos="center", size="footnotesize")
        c.text((x, base - 0.45), note, pos="below", size="footnotesize", color="mutedtext")
    c.text((5.5, -0.5), "each step adds more weak bonds \u2192", pos="below", size="footnotesize", color="accent")
