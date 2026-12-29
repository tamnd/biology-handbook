"""M2, Chapter 7, fig:m2-07-chapter-map. Six stops, and the small map of the volume."""

import numpy as np
from _m2_07 import IV, RED, SYN, III, card, carrier, coin, cross, electron, inch, lines, membrane, metabolic_map, proton, protein
from bhb.figlib import figure

W, H = 1.17, 1.3


def fold(c, x, y):
    pts = []
    for k in range(3):
        a = x - 0.42 + 0.38 * k
        pts += [(a - 0.09, y - 0.3), (a - 0.09, y + 0.2), (a, y + 0.29), (a + 0.09, y + 0.2), (a + 0.09, y - 0.3)]
    c.spline(pts, color="membrane", width=2.4)


def order(c, x, y):
    for k, full in enumerate((True, True, False, False)):
        carrier(c, (x - 0.45 + 0.28 * k, y), full, 0.075)
        if k < 3:
            c.arrow((x - 0.36 + 0.28 * k, y), (x - 0.26 + 0.28 * k, y), width=0.9)


def pump(c, x, y):
    c.rounded_rect(x - 0.5, y - 0.07, x + 0.5, y + 0.07, 0.02, fill="#E3DAC4", color="membrane", width=0.9)
    c.arrow((x - 0.3, y + 0.3), (x - 0.3, y - 0.27), color="water", width=1.6)
    c.arrow((x + 0.3, y - 0.27), (x + 0.3, y + 0.3), color="water", width=1.6)
    proton(c, (x, y + 0.22))
    proton(c, (x, y - 0.22))


def count(c, x, y):
    for k in range(3):
        coin(c, (x - 0.42 + 0.2 * k, y + 0.1), r=0.085, word=None)
        coin(c, (x - 0.32 + 0.2 * k, y - 0.1), r=0.085, word=None)
    c.text((x + 0.41, y), "?")


def shuttle(c, x, y):
    c.segment((x, y - 0.32), (x, y + 0.32), color="membrane", width=3.0)
    a = np.radians(np.linspace(155, 25, 30))
    c.path(np.stack([x + 0.42 * np.cos(a), y + 0.32 * np.sin(a) - 0.02], axis=1), color=RED, width=1.5, arrow="->")
    a = np.radians(np.linspace(-25, -155, 30))
    c.path(np.stack([x + 0.42 * np.cos(a), y + 0.32 * np.sin(a) + 0.02], axis=1), color="muted", width=1.2, arrow="->")
    electron(c, (x - 0.46, y), 0.055)


def still(c, x, y):
    for k in range(4):
        carrier(c, (x - 0.46 + 0.21 * k, y), True, 0.068)
    cross(c, (x + 0.41, y), 0.085)


STOPS = [("1", "a folded room", fold), ("2", "four stops", order), ("3", "out and back", pump),
         ("4", "thirty or so", count), ("5", "the shuttles", shuttle), ("6", "standing still", still)]


@figure(
    "m2-07-chapter-map",
    size=(5.35, 3.05),
    alt=(
        "Six numbered boxes in two rows of three, joined by arrows, and the small map of metabolism at the right with the respiratory"
        " chain in colour. 1, a folded room: a membrane with three folds. 2, four stops: four discs in a row, two full and two empty."
        " 3, out and back: two arrows through a membrane. 4, thirty or so: six coins and a question mark. 5, the shuttles: a ring"
        " of two arrows through a membrane. 6, standing still: four full discs and a cross."
    ))
def draw(c):
    inch(c)
    for k, (n, words, icon) in enumerate(STOPS):
        x, y = 1.29 * (k % 3), -1.6 * (k // 3)
        card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
        c.text((x - W / 2 + 0.12, y + H / 2 - 0.13), r"\textbf{" + n + "}")
        icon(c, x + 0.03, y + 0.06)
        c.text((x, y - H / 2 + 0.14), words)
        if k % 3 < 2:
            c.arrow((x + W / 2 + 0.01, y), (x + 1.29 - W / 2 - 0.01, y), color="muted", width=1.2)
    y = -H / 2 - 0.15
    c.path([(2.58, -H / 2 - 0.02), (2.58, y), (0, y), (0, -1.6 + H / 2 + 0.02)], color="muted", width=1.2, arrow="->")
    metabolic_map(c, lit=7, at=(3.24, -1.24), width=1.36)
