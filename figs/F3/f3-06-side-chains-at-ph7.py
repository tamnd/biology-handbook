"""F3, Chapter 6, fig:side-chains-at-ph7. Which groups of a protein carry charge at the pH of the body."""

from _f3_06 import CODE, w  # noqa: F401
from bhb.figlib import figure

BODY = 7.4

# (name, pKa); acids carry a negative charge when the pH is above their pKa
ACIDS = [("alpha-COOH", 2.3), ("Asp", 3.9), ("Glu", 4.1), ("Cys", 8.3), ("Tyr", 10.1)]
# bases carry a positive charge when the pH is below their pKa
BASES = [("His", 6.0), ("alpha-NH3", 9.6), ("Lys", 10.5), ("Arg", 12.5)]

ALT = ("A vertical pH scale from 0 at the bottom to 14 at the top, with a dashed horizontal line across it at the"
       " body pH of 7.4. Acid groups are placed in a left column at their pKa: the alpha-carboxyl near 2.3, aspartate"
       " near 3.9, glutamate near 4.1, cysteine near 8.3 and tyrosine near 10.1. Base groups are placed in a right"
       " column at their pKa: histidine near 6.0, the alpha-amino group near 9.6, lysine near 10.5 and arginine near"
       " 12.5. An acid below the line carries a negative charge; a base above the line carries a positive charge."
       " These charged groups are drawn as filled dots with their sign, the neutral ones as hollow dots. A note"
       " reads compare each pKa with the body pH to read the charge.")


def Y(ph, y0=0.7, y1=3.2, lo=0, hi=14):
    return y0 + (ph - lo) / (hi - lo) * (y1 - y0)


@figure("f3-06-side-chains-at-ph7", size=(w(0.95), 3.3), aspect="auto", alt=ALT)
def side_chains(c):
    ax = 1.2
    c.path([(ax, Y(0)), (ax, Y(14) + 0.15)], color="ink", width=0.9, arrow="->")
    c.label((ax, Y(14) + 0.15), r"\mathrm{pH}", pos="above", size="footnotesize", color="ink")
    for ph in (0, 7, 14):
        c.tick((ax, Y(ph)), (1, 0), length=3.0)
        c.label((ax, Y(ph)), str(ph), pos="left", size="footnotesize", color="mutedtext", tick=True)
    # the body-pH line
    c.path([(ax, Y(BODY)), (9.4, Y(BODY))], color="accent", width=0.9, dash="dashed")
    c.label((9.4, Y(BODY)), r"\text{body, pH } 7.4", pos="right", size="footnotesize", color="accent")

    c.text((3.3, Y(14) + 0.12), "acid groups", pos="center", size="footnotesize", color="ink")
    c.text((7.0, Y(14) + 0.12), "base groups", pos="center", size="footnotesize", color="ink")

    for name, pka in ACIDS:
        charged = pka < BODY        # deprotonated, so negative
        c.point((3.3, Y(pka)), color="accent" if charged else "muted", r=2.2, hollow=not charged)
        tag = name + (" (-)" if charged else "")
        c.text((3.0, Y(pka)), tag, pos="left", size="footnotesize", color="accent" if charged else "mutedtext")
    for name, pka in BASES:
        charged = pka > BODY        # protonated, so positive
        c.point((7.0, Y(pka)), color="ink" if charged else "muted", r=2.2, hollow=not charged)
        tag = name + (" (+)" if charged else "")
        c.text((7.3, Y(pka)), tag, pos="right", size="footnotesize", color="ink" if charged else "mutedtext")

    c.text((5.2, Y(0) - 0.32), "compare each pKa with the body pH to read the charge",
           pos="center", size="footnotesize", color="mutedtext")
