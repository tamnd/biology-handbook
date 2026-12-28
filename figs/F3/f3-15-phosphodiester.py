"""F3, Chapter 15, fig:f3-15-phosphodiester. Two nucleotides join through a phosphate that holds two esters, and a short
strand."""

import math

import numpy as np
from _f3_15 import nucleotide, ph
from _f3_kit import CODE, both, f, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-15-phosphodiester", size=(5.29, 3.4),
        alt="A reaction drawn left to right. On the left, two nucleotides, each a five-membered sugar ring with a"
            " flat base hanging to one side and a phosphate group on the other, drawn as a P in a circle with"
            " oxygens and a negative charge. A reaction arrow labelled condensation, lose water joins the"
            " phosphate of the first to a hydroxyl on the sugar of the second, with a water molecule leaving, and"
            " the reverse arrow is labelled hydrolysis. On the right, the two nucleotides joined, with the"
            " phosphate now bonded to two sugars through two oxygens, marked the phosphodiester bond, a double"
            " ester, and the spare oxygen marked negative, turns water away. Below, a short strand: a"
            " sugar-phosphate backbone running down with a base hanging off each sugar. A caption reads two esters"
            " to one phosphate; the backbone is negative, stable yet cut on command.")
def draw_phosphodiester(c):
    inch(c)
    def low(p):
        return np.asarray(p) + 0.15 * np.array([math.cos(math.radians(234)), math.sin(math.radians(234))])

    def high(p):
        return np.asarray(p) + 0.15 * np.array([math.cos(math.radians(162)), math.sin(math.radians(162))])

    def group(p, q=None):
        """The phosphate p with its spare oxygens at the left; q is the corner of the sugar it holds."""
        ph(c, p)
        if q is not None:
            c.segment(np.asarray(p) + 0.09 * (q - p) / np.linalg.norm(q - p), q, width=1.1)
        c.segment((p[0] - 0.09, p[1]), (p[0] - 0.2, p[1]), width=1.0)
        c.label((p[0] - 0.29, p[1]), f("O-"), pos="center", color="energy")

    for x, joined in ((0.75, False), (3.05, True)):
        a, b = np.array([x, 0.62]), np.array([x, -0.62])
        for q in (a, b):
            nucleotide(c, q)
        p = high(a) + (-0.12, 0.3)
        group(p, high(a))
        p = high(b) + (-0.12, 0.33)
        if joined:
            (low(a) + p) / 2 + (0.0, 0.02)
            group(p, high(b))
            c.segment(low(a), p + (0.03, 0.085), color="accent", width=1.3)
            c.segment(p + (0.035, -0.083), high(b), color="accent", width=1.3)
            c.text((p[0] + 0.16, p[1] + 0.02), "a double ester", pos="right", gap=0, color="accent")
        else:
            group(p, high(b))
            c.segment(low(a), low(a) + (-0.06, -0.12), color="accent", width=1.1)
            c.label(low(a) + (-0.03, -0.19), f("OH"), pos="center", color="accent")
            c.segment(p + (0.06, 0.07), p + (0.12, 0.13), color="accent", width=1.1)
            c.label(p + (0.2, 0.17), f("OH"), pos="center", color="accent")
        c.segment(low(b), low(b) + (-0.05, -0.12), width=1.0)
        c.label(low(b) + (-0.03, -0.19), f("OH"), pos="center")
    both(c, 1.62, 2.44, 0.0, "condensation:|lose water", "hydrolysis:|add water")
    c.text((0.85, 1.42), "two nucleotides", pos="center")
    c.text((3.15, 1.42), "the phosphodiester bond", pos="center", color="accent")
    lines(c, (3.15, -1.08), "the spare oxygen is negative|and turns water away", pos="below", gap=0, color="energy")
    x = 4.55
    ys = [1.02 - 0.55 * i for i in range(4)]
    for i, y in enumerate(ys):
        a = np.array([x, y])
        nucleotide(c, a, word="ATGC"[i], wide=0.24)
        p = high(a) + (-0.06, 0.2)
        c.segment(high(a), p, width=1.0)
        if i:
            c.segment(low((x, ys[i - 1])), p, width=1.0)
        ph(c, p, 0.075)
    c.text((4.7, 1.42), "a short strand", pos="center")
    lines(c, (4.7, -1.08), "a backbone of sugar|and phosphate", pos="below", gap=0)
