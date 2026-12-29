"""M1, Chapter 13, fig:m1-13-vitamins. Three vitamins, the coenzymes that a cell makes from them, and their jobs."""

import math

from _m1_13 import RED, inch, lines
from bhb.figlib import figure, tint

DARK, PALE = tint("ink", 0.35), tint("ink", 0.88)


def poly(c, x, y, r, n, a0=90.0, fill=DARK):
    c.path([(x + r * math.cos(math.radians(a0 + 360 * k / n)), y + r * math.sin(math.radians(a0 + 360 * k / n)))
            for k in range(n)], closed=True, color="ink", width=0.8, fill=fill)


def phosphate(c, x, y):
    c.circle((x, y), 0.095, fill=PALE, color="ink", width=0.7)
    c.label((x, y), r"\mathrm{P}", pos="center")


def nucleotide(c, x, y):
    c.rounded_rect(x - 0.17, y - 0.12, x + 0.17, y + 0.12, 0.12, fill=PALE, color="ink", width=0.7)


def thiamine(c, x, y, whole=False):
    c.path([(x, y), (x + 0.34, y)], color="ink", width=1.0)
    if whole:
        c.path([(x + 0.40, y), (x + 1.0, y)], color="muted", width=1.0)
    poly(c, x, y, 0.13, 6)
    poly(c, x + 0.36, y, 0.125, 5)
    if whole:
        phosphate(c, x + 0.76, y)
        phosphate(c, x + 0.99, y)
        c.circle((x + 0.36, y + 0.125), 0.042, fill=RED, color=RED, width=0.5)


def niacin(c, x, y, whole=False):
    if whole:
        c.path([(x, y), (x + 1.15, y)], color="muted", width=1.0)
    poly(c, x, y, 0.13, 6)
    if whole:
        nucleotide(c, x + 0.36, y)
        phosphate(c, x + 0.66, y)
        phosphate(c, x + 0.88, y)
        nucleotide(c, x + 1.18, y)
        c.circle((x, y + 0.13), 0.042, fill=RED, color=RED, width=0.5)


def pantothenate(c, x, y, whole=False):
    if whole:
        c.path([(x - 0.42, y - 0.04), (x - 0.30, y + 0.04), (x - 0.18, y - 0.04), (x - 0.04, y + 0.03)], color="muted", width=1.6)
        c.path([(x + 0.50, y), (x + 1.2, y)], color="muted", width=1.0)
    c.path([(x - 0.04 + 0.11 * k, y + (0.05 if k % 2 else -0.05)) for k in range(6)], color=DARK, width=3.0)
    if whole:
        phosphate(c, x + 0.66, y)
        phosphate(c, x + 0.88, y)
        nucleotide(c, x + 1.18, y)
        c.circle((x - 0.46, y - 0.05), 0.085, fill="white", color=RED, width=1.1)
        c.label((x - 0.46, y - 0.05), r"\mathrm{S}", pos="center", color=RED)


@figure("m1-13-vitamins", size=(5.29, 2.8),
        alt="Three rows. In each row the vitamin is drawn dark at the left, an arrow leads to the coenzyme in the"
            " middle, where the vitamin part is still dark and the added part is pale, and at the right stands the"
            " job. Thiamine gets two phosphates and becomes thiamine diphosphate, which takes an electron pair. Niacin"
            " gets two nucleotides and becomes NAD plus, which carries a hydride. Pantothenic acid gets a tail with"
            " sulfur and a nucleotide and becomes coenzyme A, which carries an acyl group.")
def draw(c):
    inch(c)
    for x, w in ((0.55, "vitamin"), (2.50, "coenzyme"), (4.62, "job")):
        lines(c, (x, 2.62), w, pos="center", color="muted")
    c.path([(0.0, 2.48), (5.25, 2.48)], color="light", width=0.6)
    for y, draw_it, a, b, job, x, xx in (
            (1.96, thiamine, "thiamine", "thiamine diphosphate", "takes an|electron pair", 0.37, 1.98),
            (1.12, niacin, "niacin", "NAD", "carries|a hydride", 0.55, 1.90),
            (0.28, pantothenate, "pantothenic acid", "coenzyme A", "carries an|acyl group", 0.31, 2.02)):
        draw_it(c, x, y)
        lines(c, (0.55, y + 0.20), a, pos="above", gap=0)
        draw_it(c, xx, y, whole=True)
        lines(c, (2.50, y + 0.20), b, pos="above", gap=0)
        c.arrow((1.02, y), (1.42, y), color="muted", width=1.1)
        c.arrow((3.50, y), (3.90, y), color="muted", width=1.1)
        lines(c, (4.62, y), job, pos="center")
        if y < 1.9:
            c.path([(0.0, y + 0.50), (5.25, y + 0.50)], color="light", width=0.6)
