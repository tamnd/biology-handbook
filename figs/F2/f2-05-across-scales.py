"""F2, Chapter 5, fig:across-scales. Five rising steps, from one hydrogen bond to a whole gecko, each adding more
weak bonds. The same rule holds at every scale: many weak bonds, a firm hold, an easy release."""

import math

from _f2_05 import CODE, DNA, w
from _f2_kit import Part, lines
from bhb.figlib import figure, mol, tint


def one_bond(c):
    c.segment((-0.32, 0), (-0.08, 0), width=1.2)
    c.segment((-0.02, 0), (0.24, 0), color="accent", width=1.4, dash="dotted")
    for x, r in ((-0.32, 0.13), (-0.08, 0.07), (0.32, 0.13)):
        c.circle((x, 0), r, color="ink", width=0.8, fill=tint("ink", 0.8 if r > 0.1 else 1.0))


def base_pair(c):
    for s in (-1, 1):
        c.rounded_rect(min(s * 0.1, s * 0.42), -0.16, max(s * 0.1, s * 0.42), 0.16, 0.05, color=DNA, width=0.9,
                       fill=tint(DNA, 0.8))
    for y in (-0.07, 0.07):
        c.segment((-0.1, y), (0.1, y), color="accent", width=1.4, dash="dotted")


def helix(c):
    mol.dna(Part(c, (0.0, 0.0), 190.0), angle=90, level=1, pairs=12)


def fold_membrane(c):
    mol.ribbon(Part(c, (-0.26, 0.02), 130.0), "lysozyme", level=1)
    for k in range(5):
        x = 0.12 + 0.09 * k
        for s in (-1, 1):
            c.segment((x, s * 0.2), (x, s * 0.03), color="membrane", width=1.2)
            c.circle((x, s * 0.23), 0.042, color="membrane", width=0.6, fill=tint("membrane", 0.4))


def gecko(c):
    c.spline([(0.0, -0.12), (0.03, -0.26), (0.13, -0.36), (0.24, -0.34)], width=2.6, cap="round")
    for s in (-1, 1):
        for y0, y1, y2 in ((0.12, 0.13, 0.25), (-0.1, -0.09, -0.22)):
            c.polyline([(0, y0), (s * 0.15, y1), (s * 0.21, y2)], width=2.0)
            for a in (-50, 0, 50):
                b = math.radians((90 if y2 > 0 else -90) + a)
                c.segment((s * 0.21, y2), (s * 0.21 + 0.055 * math.cos(b), y2 + 0.055 * math.sin(b)), width=1.4)
    c.spline([(0, 0.18), (0.075, 0.08), (0.07, -0.06), (0, -0.16), (-0.07, -0.06), (-0.075, 0.08)], closed=True,
             fill="ink")
    c.spline([(0, 0.38), (0.075, 0.27), (0.04, 0.17), (-0.04, 0.17), (-0.075, 0.27)], closed=True, fill="ink")


STEPS = [
    (one_bond, 0.18, r"one hydrogen\\bond", r"about\\20 kJ/mol"),
    (base_pair, 0.21, r"one base\\pair", r"2 or 3\\bonds"),
    (helix, 0.41, "a gene", "thousands"),
    (fold_membrane, 0.31, r"a protein,\\a membrane", r"a whole\\surface"),
    (gecko, 0.42, "a gecko", r"about a billion\\contacts"),
]


@figure("f2-05-across-scales", size=(w(1), 3.0),
        alt="A ladder of five rising steps, left to right. Step one, a single hydrogen bond between two atoms, about"
            " 20 kilojoules per mole. Step two, one base pair, two or three hydrogen bonds. Step three, a short DNA"
            " helix, thousands of bonds. Step four, a folded protein and a patch of membrane, a whole surface. Step"
            " five, a gecko, about a billion van der Waals contacts. Along the bottom: each step adds more weak"
            " bonds.")
def across_scales(c):
    for i, (icon, half, title, note) in enumerate(STEPS):
        x, top = i * 1.06, i * 0.24
        c.rounded_rect(x - 0.5, top - 0.44, x + 0.5, top, 0.05, color="muted", width=0.8, fill=tint("ink", 0.94))
        lines(c, (x, top - 0.22), note)
        icon(Part(c, (x, top + half + 0.05)))
        lines(c, (x, top + 2 * half + 0.1), title, pos="above", gap=1)
    c.arrow((-0.5, -0.62), (4.74, -0.62), color="accent", width=1.1)
    c.text((2.12, -0.64), "each step adds more weak bonds", pos="below", color="accent")
