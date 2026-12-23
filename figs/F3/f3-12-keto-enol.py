"""F3, Chapter 12, fig:keto-enol. Keto-enol tautomerism: one alpha hydrogen moves to the oxygen."""

from _f3_12 import CODE, carbonyl, double_bond, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A carbonyl compound drawn in two forms joined by a double-headed equilibrium arrow. On the left, the keto"
       " form: a carbonyl carbon double-bonded to oxygen, with an alpha carbon carrying a hydrogen marked in the"
       " accent colour. Curved arrows show the alpha hydrogen leaving the carbon and a new bond forming to the oxygen,"
       " and the double bond shifting from the carbon-to-oxygen to the carbon-to-carbon. On the right, the enol form: a"
       " carbon-to-carbon double bond with an O H group on the former carbonyl carbon. A label under the left reads"
       " keto form, common, and under the right reads enol form, the reactive trace. A note reads one alpha hydrogen"
       " moves from the carbon to the oxygen.")


@figure("f3-12-keto-enol", size=(w(0.9), 2.6), aspect="auto", alt=ALT)
def keto_enol(c):
    y = 1.7
    # keto form, left
    c.label((0.6, y), r"\mathrm{C}", pos="center", size="small", color="ink")
    c.label((0.6, y + 0.3), r"\alpha", pos="center", size="footnotesize", color="accent")
    c.label((0.6, y - 0.4), r"\mathrm{H}", pos="center", size="footnotesize", color="accent")
    c.segment((0.6, y - 0.14), (0.6, y - 0.28), color="accent", width=0.8)
    c.segment((0.76, y), (1.1, y), color="ink", width=0.9)
    carbonyl(c, 1.25, y, length=0.55)
    push(c, (0.6, y - 0.3), (0.3, y + 0.3), (1.1, y + 0.55))
    push(c, (1.5, y + 0.2), (1.75, y + 0.5), (1.9, y + 0.2))
    c.text((1.1, 0.95), "keto form, common", pos="center", size="footnotesize", color="mutedtext")

    # equilibrium arrow
    c.arrow((2.5, y + 0.08), (3.1, y + 0.08), color="ink", width=0.7)
    c.arrow((3.1, y - 0.08), (2.5, y - 0.08), color="ink", width=0.7)

    # enol form, right
    c.label((3.7, y), r"\mathrm{C}", pos="center", size="small", color="ink")
    double_bond(c, (3.86, y), (4.2, y), color="ink", width=0.9)
    c.label((4.35, y), r"\mathrm{C}", pos="center", size="small", color="ink")
    c.label((4.7, y + 0.02), r"\mathrm{OH}", pos="left", size="small", color="accent")
    c.segment((4.51, y), (4.66, y), color="ink", width=0.8)
    c.text((4.2, 0.95), "enol form, the reactive trace", pos="center", size="footnotesize", color="mutedtext")

    # note
    c.text((2.7, 0.4), "one alpha hydrogen moves from the carbon to the oxygen", pos="center",
           size="footnotesize", color="ink")
