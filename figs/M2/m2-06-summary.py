"""M2, Chapter 6, fig:m2-06-summary. Three pictures for the chapter."""

import numpy as np
from _m2_06 import card, coin, diamond, disc, inch, lines, pie, square, turn
from bhb.figlib import figure

W, H = 1.72, 2.2


def left(c, x, y):
    turn(c, x, y, 0.36, 70, -250, width=1.8)
    disc(c, (x - 0.08, y + 0.78), "accent", 0.055)
    disc(c, (x + 0.06, y + 0.78), "accent", 0.055)
    c.path([(x - 0.01, y + 0.69), (x - 0.01, y + 0.46)], width=1.2, arrow="->", color="accent")
    for a in (0, -28):
        p = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
        c.path([np.array([x, y]) + 0.41 * p, np.array([x, y]) + 0.6 * p], width=1.0, arrow="->")
        disc(c, np.array([x, y]) + 0.68 * p, None, 0.055)
    for k in range(3):
        square(c, (x - 0.63 + 0.17 * k, y - 0.64), r=0.055, word=None)
    diamond(c, (x - 0.05, y - 0.64), r=0.075, word=None)
    coin(c, (x + 0.22, y - 0.64), word=None)
    lines(c, (x + 0.33, y - 0.64), "a turn", pos="right", gap=0)


def middle(c, x, y):
    rows = (("1", 1, 1), ("2", 1, 0), ("3", 0.5, 0), ("4", 0.25, 0))
    for k, (n, a, b) in enumerate(rows):
        yy = y + 0.55 - 0.36 * k
        c.label((x - 0.52, yy), n, pos="center")
        pie(c, (x - 0.05, yy), a, "accent", 0.12)
        pie(c, (x + 0.42, yy), b, "ink", 0.12)
    c.text((x - 0.52, y + 0.84), "turn")
    disc(c, (x - 0.05, y + 0.84), "accent", 0.055)
    disc(c, (x + 0.42, y + 0.84), "ink", 0.055)


def right(c, x, y):
    turn(c, x + 0.05, y, 0.33, 100, -220, width=1.8)
    c.path([(x - 0.6, y + 0.66), (x - 0.22, y + 0.33)], width=2.2, arrow="->", color="accent")
    for a in (40, 0, -40, -80):
        d = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
        o = np.array([x + 0.05, y])
        c.path([o + 0.4 * d, o + 0.68 * d], width=1.0, arrow="->", dash="densely dashed")


@figure(
    "m2-06-summary",
    size=(5.33, 2.4),
    alt=(
        "Three cards. Two in, two out: a ring with two full discs that go in at the top and two open discs that go out on the right,"
        " and under it three full squares, a diamond and a coin, called a turn. Which carbon stays: four rows for the turns 1 to 4; the"
        " red methyl disc is full, full, half and a quarter, the black carbonyl disc is full, then empty three times. Out and back in:"
        " a ring with four dashed arrows out and one thick coloured arrow in."
    ))
def summary(c):
    inch(c)
    for k, (title, picture) in enumerate((("two in, two out", left), ("which carbon stays", middle), ("out and back in", right))):
        x = (W + 0.06) * k
        card(c, x - W / 2, -H / 2, x + W / 2, H / 2)
        c.text((x, H / 2 - 0.14), r"\textbf{" + title + "}")
        picture(c, x, -0.14)
