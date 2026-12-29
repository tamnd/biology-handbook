"""M2, Chapter 5, fig:m2-05-chapter-map. The way through the chapter, and its place on the map of the volume."""

import numpy as np

from _m2_05 import GAS, bottle, carp, chapter_map, coin, disc, dough, inch, lines, metabolic_map, square, tint
from bhb.figlib import figure


def bowl(p, col):
    dough(p, (0, -0.15), w=0.40, risen=True, dots=False)


def ring(p, col):
    p.spline([(-0.15, 0.06), (-0.08, 0.17), (0.08, 0.17), (0.15, 0.06)], color=col, width=1.1, arrow="->")
    p.spline([(0.15, -0.06), (0.08, -0.17), (-0.08, -0.17), (-0.15, -0.06)], color=col, width=1.1, arrow="->")
    square(p, (-0.18, 0.0), full=False, r=0.05, word=None)
    square(p, (0.18, 0.0), full=True, r=0.05, word=None)


def carbons(p, col):
    for k, n in enumerate((3, 4)):
        disc(p, (-0.10 + 0.20 * k, -0.08), n, 0.085, on=True)
    p.arrow((0.0, 0.05), (0.0, 0.24), color=GAS, width=1.2)


def muscle(p, col):
    p.spline([(-0.24, 0.0), (-0.12, 0.10), (0.0, 0.13), (0.12, 0.10), (0.24, 0.0), (0.12, -0.10), (0.0, -0.13), (-0.12, -0.10)],
             closed=True, color=col, width=1.0, fill=tint("ink", 0.85))
    for y in (-0.05, 0.0, 0.05):
        p.path([(-0.13, y), (0.13, y)], color=col, width=0.6)


def sugars(p, col):
    for x, r in ((-0.11, 0.0), (0.11, 0.075)):
        bottle(p, (x, -0.21), r, w=0.14, h=0.24, color=GAS, s=0.6)


def fish(p, col):
    carp(p, (0, -0.01), 0.52)


def numbers(p, col):
    for k, h in enumerate((0.08, 0.16, 0.30)):
        p.path([(-0.17 + 0.13 * k, -0.15), (-0.07 + 0.13 * k, -0.15), (-0.07 + 0.13 * k, -0.15 + h), (-0.17 + 0.13 * k, -0.15 + h)],
               closed=True, color=col, width=0.8, fill=tint("ink", 0.75))


@figure("m2-05-chapter-map", size=(5.30, 2.35),
        alt="Seven round pictures in a row, joined by arrows: a bowl of risen dough; a ring of two arrows with an open"
            " and a full square; two carbon atoms with the numbers 3 and 4 and an arrow up; a muscle; two bottles, one"
            " with a balloon; a fish; three bars. Below them the small map of metabolism, grey, with one arrow in"
            " colour: from pyruvate to lactate and ethanol.")
def draw(c):
    inch(c)
    chapter_map(c, [("why dough|rises", bowl), ("NAD|comes back", ring), ("a carbon|is lost", carbons), ("lactate|is a fuel", muscle),
                    ("which|sugars?", sugars), ("little|oxygen", fish), ("all|scales", numbers)], width=5.30, r=0.31, last="ink")
    at = (1.05, -1.95)
    places = metabolic_map(c, lit=5, at=at, width=1.55, tone=GAS)
    q = np.array(places["lactate, ethanol"], float)
    c.path([q + (0.16, 0.0), (3.02, q[1])], color="muted", width=0.6)
    lines(c, (3.06, q[1]), "this chapter: from|pyruvate to lactate|or ethanol", pos="right", align="left", gap=0)
