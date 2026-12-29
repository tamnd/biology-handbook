"""M2, Chapter 8, fig:m2-08-chapter-map. Six stops, and the place of the cycle on the map of the volume."""

from _m2_08 import card, carbon, coin, inch, metabolic_map, square, sugar, turn
from bhb.figlib import figure

W, H = 1.16, 1.3


def spot(c, x, y):
    c.polygon([(x - 0.33, y - 0.36), (x + 0.33, y - 0.36), (x + 0.33, y + 0.38), (x - 0.33, y + 0.38)], fill="#FBF8EF", width=1.0)
    c.circle((x + 0.16, y - 0.18), 0.055, n=30, fill="ink", width=0.4)


def join(c, x, y):
    carbon(c, (x - 0.42, y + 0.22), True)
    sugar(c, x - 0.14, y + 0.22, 5, step=0.15)
    c.arrow((x, y + 0.1), (x, y - 0.1), width=1.3)
    sugar(c, x - 0.45, y - 0.23, 3, hot=(1,), step=0.15)
    sugar(c, x + 0.13, y - 0.23, 3, step=0.15)


def ring(c, x, y):
    for a in (90, -30, -150):
        turn(c, x, y, 0.29, a - 14, a - 106, width=1.4)
        carbon(c, (x + 0.29 * [0, 0.866, -0.866][(90, -30, -150).index(a)], y + 0.29 * [1, -0.5, -0.5][(90, -30, -150).index(a)]), True, r=0.05)
    c.label((x, y), "3", pos="center")


def cost(c, x, y):
    for k in range(3):
        coin(c, (x - 0.3 + 0.3 * k, y + 0.16), r=0.115, word=None)
    for k in range(2):
        square(c, (x - 0.15 + 0.3 * k, y - 0.17), cut=True, r=0.095, word=None)


def fork(c, x, y):
    c.path([(x - 0.42, y), (x - 0.1, y)], width=1.5)
    c.path([(x - 0.1, y), (x + 0.38, y + 0.25)], width=1.5, arrow="->")
    c.path([(x - 0.1, y), (x + 0.38, y - 0.25)], width=1.5, arrow="->", dash="densely dashed", color="muted")
    c.label((x + 0.06, y + 0.3), r"\mathrm{CO_{2}}", pos="center")
    c.label((x + 0.06, y - 0.31), r"\mathrm{O_{2}}", pos="center")


def share(c, x, y):
    c.circle((x - 0.15, y), 0.3, n=60, width=1.2)
    c.circle((x + 0.15, y), 0.3, n=60, width=1.2)
    for dy in (-0.13, 0.0, 0.13):
        c.circle((x, y + dy), 0.03, n=20, fill="accent", color="accent", width=0.4)


STOPS = [("1", "a first spot", spot), ("2", "one joins five", join), ("3", "three turns", ring),
         ("4", "the cost", cost), ("5", "oxygen instead", fork), ("6", "shared steps", share)]


@figure(
    "m2-08-chapter-map",
    size=(5.35, 3.0),
    alt=(
        "Six numbered boxes in two rows. 1, a first spot: a sheet with one dark spot. 2, one joins five: one full disc and a chain"
        " of five become two chains of three. 3, three turns: a ring of three arrows round the number 3. 4, the cost: three coins"
        " and two squares with a cut corner. 5, oxygen instead: a way that forks to carbon dioxide and to oxygen. 6, shared steps:"
        " two rings that overlap. On the right the small map of metabolism, with the Calvin cycle and its line to the sugars in colour."
    ))
def chapter_map(c):
    inch(c)
    for k, (n, words, icon) in enumerate(STOPS):
        x, y = 1.27 * (k % 3), -1.6 * (k // 3)
        card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
        c.text((x - W / 2 + 0.12, y + H / 2 - 0.13), r"\textbf{" + n + "}")
        icon(c, x + 0.02, y + 0.06)
        c.text((x, y - H / 2 + 0.14), words)
        if k % 3 < 2:
            c.arrow((x + W / 2 + 0.0, y), (x + 1.27 - W / 2, y), color="muted", width=1.2)
    y = -H / 2 - 0.15
    c.path([(2.54, -H / 2 - 0.02), (2.54, y), (0, y), (0, -1.6 + H / 2 + 0.02)], color="muted", width=1.2, arrow="->")
    metabolic_map(c, lit=8, at=(3.33, -1.25), width=1.35, tone="accent")
