"""F3, Chapter 6, fig:f3-06-side-chains-at-ph7. The groups of a protein on a pH scale: acids below the line of the body
and bases above it are charged."""

from _f3_06 import PKA
from _f3_kit import CODE, f, inch  # noqa: F401
from bhb.figlib import figure, tint


@figure("f3-06-side-chains-at-ph7", size=(5.02, 3.4),
        alt="A vertical pH scale from 0 at the bottom to 14 at the top, with a dashed horizontal line across it"
            " at the body pH of 7.4. Acid groups are placed in a left column at their pKa: the alpha-carboxyl near"
            " 2.3, aspartate near 3.9, glutamate near 4.1, cysteine near 8.3 and tyrosine near 10.1. Base groups"
            " are placed in a right column at their pKa: histidine near 6.0, the alpha-amino group near 9.6,"
            " lysine near 10.5 and arginine near 12.5. An acid below the line carries a negative charge; a base"
            " above the line carries a positive charge. These charged groups are drawn as filled dots with their"
            " sign, the neutral ones as hollow dots. A note reads compare each pKa with the body pH to read the"
            " charge.")
def side_chains_at_ph7(c):
    inch(c)
    k, xa, xb = 0.2, 1.55, 3.35
    y = lambda v: k * v
    c.arrow((0, 0), (0, y(14.4)), width=1.0)
    for v in range(0, 15, 2):
        c.segment((0, y(v)), (-0.05, y(v)), width=0.9)
        c.text((-0.08, y(v)), str(v), pos="left")
    c.text((0, y(14.4) + 0.03), "pH", pos="above")
    c.segment((0, y(7.4)), (4.6, y(7.4)), color="energy", width=1.2, dash="dashed")
    c.text((0.08, y(7.4) + 0.02), "body, pH 7.4", pos=60, color="energy")
    c.text((xa, y(14.4) + 0.03), "acid groups", pos="above")
    c.text((xb, y(14.4) + 0.03), "base groups", pos="above")
    for x, v, name, sign, side in ((xa, 2.3, "alpha-carboxyl", "-", "right"), (xa, 3.9, "aspartate", "-", "right"),
                                   (xa - 0.22, 4.1, "glutamate", "-", "left"), (xa, 8.3, "cysteine", "", "right"),
                                   (xa, 10.1, "tyrosine", "", "right"), (xb, 6.0, "histidine", "", "right"),
                                   (xb, 9.6, "alpha-amino", "+", "right"), (xb, 10.5, "lysine", "+", "right"),
                                   (xb, 12.5, "arginine", "+", "right")):
        col = {"-": "dna", "+": "accent", "": "ink"}[sign]
        c.circle((x, y(v)), 0.075, color=col, width=1.0, fill=tint(col, 0.75) if sign else "white")
        if sign:
            c.label((x, y(v)), sign, pos="center", color=col)
        c.text((x + (0.11 if side == "right" else -0.11), y(v)), name, pos=side, color=col)
    c.text((2.35, -0.22), f"compare each {PKA} with the pH of the body to read the charge", pos="center", color="muted")
