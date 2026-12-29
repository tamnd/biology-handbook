"""M2, Chapter 5, fig:m2-05-gas-steps. Carbon 3 and carbon 4 on their way from the sugar to a bubble of the dough."""

from _m2_05 import CRUST, GAS, card, chain, disc, inch, lines, tint
from bhb.figlib import figure

PANELS = 4


@figure("m2-05-gas-steps", size=(5.30, 2.30),
        alt="Four panels. (a) Six carbon atoms in a row, 1 to 6; 3 and 4 are rust red. (b) Two halves: the carbons 1,"
            " 2, 3 and the carbons 6, 5, 4; the red ones stand at the end. (c) The red atoms leave the two halves, each"
            " along an arrow; four carbons stay, in two pairs. (d) The two red atoms lie in a round bubble in the"
            " dough; the pairs 1, 2 and 6, 5 stay in the wall as ethanol.")
def draw(c):
    inch(c)
    w, h, gap = 1.25, 1.62, 0.10
    for k, word in enumerate(("(a)~one glucose", "(b)~two halves", "(c)~the gas leaves", "(d)~the bubble grows")):
        x = k * (w + gap)
        card(c, x, 0, x + w, h, fill=tint(CRUST, 0.72) if k == 3 else None)
        lines(c, (x + w / 2, -0.08), word, pos="below", gap=0)
        if k:
            c.arrow((x - gap + 0.005, h / 2), (x - 0.005, h / 2), color="ink", width=1.0)
    chain(c, (0.15, 0.81), (1, 2, 3, 4, 5, 6), gap=0.19, r=0.078)
    lines(c, (0.625, 1.10), "sugar", pos="center")
    x = w + gap
    for y, row in ((1.12, (1, 2, 3)), (0.50, (6, 5, 4))):
        chain(c, (x + 0.415, y), row)
    lines(c, (x + 0.625, 0.81), "pyruvate", pos="center")
    x = 2 * (w + gap)
    for y, row, n, s in ((1.02, (1, 2), 3, 1), (0.60, (6, 5), 4, -1)):
        chain(c, (x + 0.22, y), row)
        c.spline([(x + 0.56, y + 0.03 * s), (x + 0.74, y + 0.08 * s), (x + 0.87, y + 0.24 * s)], color=GAS, width=1.3, arrow="->")
        disc(c, (x + 0.96, y + 0.37 * s), n, on=True)
    lines(c, (x + 0.12, 0.81), "acetaldehyde", pos="right", gap=0)
    x = 3 * (w + gap)
    c.circle((x + 0.63, 1.02), 0.42, fill="white", color="ink", width=0.9)
    disc(c, (x + 0.50, 1.10), 3, on=True)
    disc(c, (x + 0.77, 0.93), 4, on=True)
    chain(c, (x + 0.22, 0.40), (1, 2))
    chain(c, (x + 0.82, 0.40), (6, 5))
    lines(c, (x + 0.63, 0.17), "ethanol", pos="center")
