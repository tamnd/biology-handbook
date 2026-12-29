"""M2, Chapter 6, fig:m2-06-three-turns. The two carbon atoms of one acetyl group in the first three turns.

The shares are calculated from the rule of the text: the four carbon atoms of oxaloacetate become the two carbon dioxides (its
ends) and one half of succinate (its middle), the acetyl group becomes the other half, and succinate turns both ways round."""

from fractions import Fraction as F

import numpy as np
from _m2_06 import card, disc, inch, lines, pie, turn
from bhb.figlib import figure


def one_turn(four, acetyl=(0, 0)):
    """The oxaloacetate after a turn, and what left. `four` is (end, middle, middle, end); the second one is next to the keto
    group's side. acetyl is (methyl, carbonyl)."""
    e1, m1, m2, e2 = four
    # citrate keeps all; e1 and e2 leave as carbon dioxide; m2 becomes a carboxyl group, m1 a middle carbon of succinate
    half = (m2, m1, acetyl[0], acetyl[1])
    mean = [(F(p) + F(q)) / 2 for p, q in zip(half, half[::-1], strict=True)]
    return tuple(mean), (F(e1), F(e2))


START = (F(0),) * 4
ROWS = []  # for each label: the oxaloacetate after turn 1, 2, 3 and the carbon dioxides of each turn
for acetyl in ((1, 0), (0, 1)):
    four, states, gas = START, [], []
    for n in range(3):
        four, out = one_turn(four, acetyl if n == 0 else (0, 0))
        states.append(four)
        gas.append(out)
    ROWS.append((states, gas))
assert [sum(s) for s in ROWS[0][0]] == [1, 1, F(1, 2)] and [sum(s) for s in ROWS[1][0]] == [1, 0, 0]
assert [sum(g) for g in ROWS[0][1]] == [0, 0, F(1, 2)] and [sum(g) for g in ROWS[1][1]] == [0, 1, 0]
TONE = ("accent", "ink")


def four_discs(c, x, y, shares, r=0.1, step=0.25):
    """Oxaloacetate as four discs in a column, with the share of each label."""
    c.segment((x, y - 1.5 * step), (x, y + 1.5 * step), width=1.0, layer=2)
    for k in range(4):
        p = (x, y + (1.5 - k) * step)
        lit = [i for i in (0, 1) if shares[i][k]]
        if not lit:
            pie(c, p, 0, r=r)
        for i in lit:
            pie(c, p, float(shares[i][k]), TONE[i], r)


@figure(
    "m2-06-three-turns",
    size=(5.25, 3.4),
    alt=(
        "From left to right: oxaloacetate as a column of four open discs, an acetyl group with a red methyl disc and a black"
        " carbonyl disc that joins it, and then three round arrows for turns 1, 2 and 3, each followed by the column of"
        " oxaloacetate after it. Over each round arrow stand the two carbon dioxides that leave: two open discs in turn 1, two half"
        " black discs in turn 2, two discs with a red quarter in turn 3. After turn 1 the ends of the column are half black and"
        " the two middle discs half red. After turn 2 all four have a red quarter. After turn 3 all four have a red eighth. Under"
        " the columns the sums still in the ring: red 1, 1 and one half, black 1, 0 and 0."
    ))
def three_turns(c):
    inch(c)
    y, xs = 0.0, [0.3, 1.92, 3.45, 4.98]
    four_discs(c, xs[0], y, [START, START])
    for n in range(3):
        x0, x1 = xs[n], xs[n + 1]
        m = (x0 + x1) / 2
        if n == 0:
            m += 0.12
        turn(c, m, y, 0.33, 215, -100, color="muted", width=1.6)
        c.text((m, y), r"\textbf{" + str(n + 1) + "}")
        c.path([(m - 0.05, 0.42), (m - 0.05, 0.92)], color="muted", width=1.0, arrow="->")
        for k in (0, 1):
            lit = [i for i in (0, 1) if ROWS[i][1][n][k]]
            pie(c, (m - 0.18 + 0.26 * k, 1.1), float(ROWS[lit[0]][1][n][k]) if lit else 0, TONE[lit[0]] if lit else "accent")
        c.label((m - 0.05, 1.27), r"2\,\mathrm{CO_{2}}", pos="above", gap=0)
        four_discs(c, x1, y, [ROWS[0][0][n], ROWS[1][0][n]])
    # the acetyl group
    x = 0.74
    c.segment((x, 0.62), (x + 0.25, 0.62), width=1.0, layer=2)
    disc(c, (x, 0.62), "accent", 0.1)
    disc(c, (x + 0.25, 0.62), "ink", 0.1)
    c.path([(x + 0.12, 0.49), (x + 0.2, 0.3)], width=1.0, arrow="->")
    # the sums
    top, step = -0.72, 0.23
    c.segment((0.0, top + 0.13), (5.18, top + 0.13), color="muted", width=0.6)
    for i, words in enumerate(("methyl in the ring", "carbonyl in the ring")):
        yy = top - 0.05 - step * i
        disc(c, (0.08, yy), TONE[i], 0.065)
        c.text((0.2, yy), words, pos="right", gap=0)
        for n in range(3):
            v = sum(ROWS[i][0][n])
            c.label((xs[n + 1], yy), str(v) if v.denominator == 1 else r"\tfrac{1}{2}", pos="center")
