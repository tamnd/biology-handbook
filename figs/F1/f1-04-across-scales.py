"""F1, Chapter 4, fig:across-scales. The twenty numbers climb from the molecule to the planet, one group to a scale.
A number at a high scale is reached by multiplying the numbers at the scale below [milo2015, sender2016, baron2018].
"""

from _f1_04 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


# name, then the numbers of the scale and what each one is
STATIONS = [
    ("molecule", [("$110\\ \\mathrm{Da}$", "amino acid"), ("$2.5\\ \\mathrm{kJ/mol}$", "thermal energy"),
                  ("$20\\ \\mathrm{nm}$", "ribosome")]),
    ("cell", [("$1\\ \\mu\\mathrm{m}^3$", "E. coli cell"), ("$3\\times10^{6}$", "proteins in it"),
              ("$20\\ \\mathrm{min}$", "doubling time")]),
    ("body", [("$3\\times10^{13}$", "cells"), ("$100\\ \\mathrm{W}$", "power at rest")]),
    ("planet", [("$550\\ \\mathrm{Gt}$", "carbon of all life")]),
]
CARD, GAP, STEP = 1.12, 0.26, 0.24          # inches: width of a card, space between two, rise from one to the next


@figure("f1-04-across-scales", size=(w(1.0), 2.6), aspect="equal",
        alt="Four cards in a row, each higher than the last, above an arrow that climbs from left to right, one"
            " card for each scale of life. The first card, the molecule, lists an amino acid at 110 daltons, the"
            " thermal energy 2.5 kilojoules per mole, and a ribosome 20 nanometres across. The second, the cell,"
            " lists an Escherichia coli of one cubic micrometre, three million proteins, and a doubling time of"
            " twenty minutes. The third, the body, lists thirty trillion cells and a resting power of one"
            " hundred watts. The fourth, the planet, lists 550 gigatonnes of carbon in all life. Arrows between"
            " the cards carry a multiplication sign, to show that a number at one scale is reached by"
            " multiplying the numbers at the scale below.")
def across_scales(c):
    # the unit of the canvas is one inch
    for i, (name, numbers) in enumerate(STATIONS):
        x, y = i * (CARD + GAP), i * STEP
        c.rounded_rect(x, y, x + CARD, y + 1.45, 0.06, color="muted", width=0.9, fill=tint("ink", 0.98))
        c.text((x + CARD / 2, y + 1.32), "\\strut " + name, size="footnotesize", color="accent")
        for k, (value, what) in enumerate(numbers):
            c.text((x + CARD / 2, y + 1.08 - 0.39 * k), "\\strut " + value, size="footnotesize")
            c.text((x + CARD / 2, y + 0.92 - 0.39 * k), "\\strut " + what, size="footnotesize", color="mutedtext")
        if i < 3:
            c.arrow((x + CARD + 0.02, y + 0.84), (x + CARD + GAP - 0.02, y + 0.84), color="accent", width=0.8)
            c.text((x + CARD + GAP / 2, y + 0.96), "$\\times$", size="footnotesize", color="accent")
    # the climb from scale to scale
    c.arrow((0.55, -0.16), (0.55 + 3.3 * (CARD + GAP), -0.16 + 3.3 * STEP), color="muted", width=0.9)
