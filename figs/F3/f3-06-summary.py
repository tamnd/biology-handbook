"""F3, Chapter 6, fig:summary. The chapter in one picture: resonance, the pH-pKa rule, and the zwitterion."""

from _f3_06 import CODE, carboxylate, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Three panels. The left panel shows the acetate ion with its negative charge spread over two oxygens, each"
       " marked delta minus, labelled resonance spreads a charge. The middle panel states the rule: compare the pH"
       " with the pKa; an acid group is charged when the pH is above its pKa, giving a negative charge, and a base"
       " group is charged when the pH is below its pKa, giving a positive charge. The right panel shows glycine as a"
       " zwitterion, plus H3N joined through CH2 to COO minus, with its plus and minus ends marked and a net charge"
       " of zero.")


@figure("f3-06-summary", size=(w(0.97), 2.6), aspect="auto", alt=ALT)
def summary(c):
    c.path([(3.75, 0.4), (3.75, 2.4)], color="light", width=0.8)
    c.path([(7.35, 0.4), (7.35, 2.4)], color="light", width=0.8)

    # panel A: resonance
    co = (1.9, 1.6)
    c.label((co[0] - 0.72, co[1] - 0.28), r"\mathrm{H_3C}", pos="left", size="scriptsize", color="ink")
    c.segment((co[0] - 0.7, co[1] - 0.28), co, color="ink", width=0.8)
    carboxylate(c, co, up=0.55, side=0.68, delocalised=True)
    c.text((1.9, 0.6), "resonance spreads a charge", pos="center", size="footnotesize", color="ink")

    # panel B: the rule
    c.text((5.55, 2.15), "compare pH with pKa", pos="center", size="footnotesize", color="ink")
    c.label((5.55, 1.55), r"\mathrm{pH}>\mathrm{p}K_\mathrm{a}:\ \text{acid charged } (-)",
            pos="center", size="footnotesize", color="accent")
    c.label((5.55, 1.05), r"\mathrm{pH}<\mathrm{p}K_\mathrm{a}:\ \text{base charged } (+)",
            pos="center", size="footnotesize", color="ink")

    # panel C: the zwitterion
    c.label((9.35, 1.6), r"\mathrm{^+H_3N{-}CH_2{-}COO^-}", pos="center", size="footnotesize", color="ink")
    c.label((8.3, 1.95), r"+", pos="center", size="footnotesize", color="accent")
    c.label((10.5, 1.95), r"-", pos="center", size="footnotesize", color="accent")
    c.text((9.35, 0.6), "the amino acid is a zwitterion, net 0", pos="center", size="footnotesize", color="ink")
