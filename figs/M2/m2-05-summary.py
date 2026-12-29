"""M2, Chapter 5, fig:m2-05-summary. The chapter on one page: NAD is emptied on two roads, and lactate travels on."""

from _m2_05 import GAS, card, carp, chain, coin, disc, dough, inch, lines, square, tint
from bhb.figlib import figure


@figure("m2-05-summary", size=(5.30, 3.10),
        alt="Glucose with six numbered carbons at the top left becomes pyruvate; two ATP are made and NAD becomes NADH."
            " From pyruvate one arrow leads down to lactate and one to the right to ethanol and carbon dioxide with"
            " the carbons 3 and 4. The carrier goes round: NADH comes back as NAD plus on"
            " the way to lactate or ethanol. Below lactate an arrow leads to"
            " a cell with oxygen that burns it. On the right stand a bowl of dough and a crucian carp, which both"
            " make ethanol.")
def draw(c):
    inch(c)
    chain(c, (0.12, 2.80), (1, 2, 3, 4, 5, 6))
    lines(c, (0.64, 2.96), "glucose", pos="above", gap=0)
    c.arrow((1.36, 2.80), (2.62, 2.80), color="ink", width=1.6)
    coin(c, (1.98, 2.98), r=0.085, word=None)
    c.label((1.86, 2.98), "2", pos="left", gap=2)
    chain(c, (2.80, 2.92), (1, 2, 3))
    chain(c, (2.80, 2.68), (6, 5, 4))
    lines(c, (3.01, 3.05), "pyruvate", pos="above", gap=0)
    # the carrier goes round
    c.spline([(1.52, 1.98), (1.60, 2.36), (1.96, 2.70), (2.34, 2.36), (2.42, 1.98)], color="muted", width=1.2, arrow="->")
    c.spline([(2.54, 1.87), (2.98, 1.70), (2.30, 1.48), (1.59, 1.77)], color="muted", width=1.2, arrow="->")
    square(c, (1.50, 1.87), False, r=0.075, word="left")
    square(c, (2.44, 1.87), True, r=0.075, word="left")
    # two roads
    c.arrow((3.01, 2.54), (3.01, 1.38), color="ink", width=1.6)
    chain(c, (2.80, 1.10), (1, 2, 3))
    lines(c, (2.70, 1.10), "2 lactate", pos="left", gap=0)
    c.arrow((3.40, 2.70), (3.98, 2.40), color="ink", width=1.6)
    chain(c, (4.10, 2.24), (1, 2))
    lines(c, (4.44, 2.24), "2 ethanol", pos="right", gap=0)
    disc(c, (4.02, 2.96), 3, on=True)
    disc(c, (4.24, 2.96), 4, on=True)
    c.spline([(3.62, 2.60), (3.72, 2.76), (3.88, 2.90)], color=GAS, width=1.3, arrow="->")
    c.label((4.38, 2.96), r"2\,\mathrm{CO_2}", pos="right", gap=0, color=GAS)
    # the things
    dough(c, (4.10, 1.22), w=0.62, risen=True)
    carp(c, (4.90, 1.52), 0.74)
    lines(c, (4.50, 1.10), "yeast, and a fish in winter", pos="below", gap=0)
    c.arrow((3.01, 0.96), (3.01, 0.62), color="ink", width=1.6)
    card(c, 1.60, 0.06, 4.42, 0.58, fill=tint("ink", 0.95), color="ink")
    lines(c, (3.01, 0.32), "in a cell with oxygen lactate|is a fuel", pos="center")
