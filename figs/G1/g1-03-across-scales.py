"""G1, Chapter 3, fig:across-scales. The scales of chance in a cross, from a single sex cell up to many experiments.
Chance averages out as the count grows, so a larger scale carries a firmer conclusion.
"""

from _g1_03 import CODE, bar, coin, seed, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("g1-03-across-scales", size=(w(1), 3.6), aspect="equal",
        alt="A ladder of five levels, drawn from bottom to top. The lowest level, one sex cell, shows a single"
            " coin marked r, labelled one factor chosen at random, chance one half. The next level, one seed,"
            " shows two coins, marked R and r, labelled two draws combined by the product rule. The next level,"
            " one family, shows a row of eight seeds, some filled, labelled the binomial spread, wide when the"
            " family is small. The next level, one experiment, shows a square block of many seeds with a"
            " balance, labelled the chi-square test weighs the whole count against the ratio. The top level,"
            " many experiments, shows four bars side by side with a curve over them, labelled the fits should"
            " scatter, and a fit too good is a signal. A note on the right says chance averages out as the count"
            " grows.")
def across_scales(c):
    def label(x, y, title, detail):
        c.text((x, y + 0.22), title, pos="right", size="footnotesize")
        c.text((x, y - 0.22), detail, pos="right", size="footnotesize", color="mutedtext")

    # level 1: one sex cell, a single coin
    coin(c, 1.6, 0.7, r=0.32, face="r")
    label(2.7, 0.7, "one sex cell", "one factor at random, chance 1/2")

    # level 2: one seed, two coins
    coin(c, 1.25, 2.1, r=0.32, face="R")
    coin(c, 1.95, 2.1, r=0.32, face="r")
    label(2.7, 2.1, "one seed", "two draws, the product rule")

    # level 3: one family, a row of eight seeds
    for i, dx in enumerate((-0.77, -0.55, -0.33, -0.11, 0.11, 0.33, 0.55, 0.77)):
        seed(c, 1.6 + dx, 3.5, r=0.1, filled=(i in (2, 6)))
    label(2.7, 3.5, "one family", "the binomial spread, wide when small")

    # level 4: one experiment, a stack of seeds and a balance
    for row in range(5):
        for col in range(5):
            seed(c, 1.05 + col * 0.17, 4.75 + row * 0.17, r=0.06, filled=((row + col) % 4 == 0))
    c.segment((1.9, 5.1), (2.25, 5.1), color="ink", width=1.0)
    c.polygon([(2.0, 4.9), (2.15, 4.9), (2.075, 5.08)], fill=tint("ink", 0.2), color="ink", width=0.7)
    label(2.7, 5.1, "one experiment", "chi-square weighs count against ratio")

    # level 5: many experiments, several stacks under a curve
    for s in range(4):
        bar(c, 1.0 + s * 0.42, 6.3, 6.9 + 0.12 * (s % 2), 0.3, fill=tint("ink", 0.2), edge="ink")
    pts = [(0.8 + 0.0415 * i, 7.25 + 0.35 * (1 - ((i / 40) - 0.5) ** 2 * 4)) for i in range(41)]
    c.spline(pts, color="ink", width=1.0)
    label(2.7, 6.7, "many experiments", "fits should scatter; too good is a signal")

    # the direction of the ladder
    c.arrow((8.4, 0.5), (8.4, 7.4), color="muted", width=1.0)
    for k, line in enumerate(["chance", "averages out", "as the count", "grows"]):
        c.text((8.65, 4.5 - 0.36 * k), line, pos="right", size="footnotesize", color="mutedtext")
