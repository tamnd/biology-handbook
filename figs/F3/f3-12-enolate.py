"""F3, Chapter 12, fig:enolate. The enolate and its two resonance structures; the carbon is the nucleophile."""

from _f3_12 import CODE, double_bond, lone_pair, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("The enolate drawn as two resonance structures joined by a resonance arrow, inside square brackets. On the"
       " left, the carbanion structure: a carbonyl carbon still double-bonded to oxygen, with the alpha carbon"
       " carrying a lone pair and a negative charge, marked in the accent colour. On the right, the oxyanion"
       " structure: a carbon-to-carbon double bond with the oxygen carrying three lone pairs and the negative charge. A"
       " curved arrow on the left structure shows the carbon lone pair sliding into the carbon-to-carbon bond and the"
       " carbonyl double bond lifting onto the oxygen, giving the right structure. Below, a single blended drawing"
       " shows the charge spread over both the alpha carbon and the oxygen, with the alpha carbon labelled the"
       " nucleophile. A note reads the charge sits mostly on the oxygen, but the carbon is the nucleophile.")


@figure("f3-12-enolate", size=(w(0.95), 3.0), aspect="auto", alt=ALT)
def enolate(c):
    y = 2.1
    # brackets
    c.text((0.25, y), "[", pos="center", size="small", color="ink")
    c.text((5.1, y), "]", pos="center", size="small", color="ink")
    c.label((5.2, y + 0.3), r"-", pos="center", size="footnotesize", color="ink")

    # carbanion structure, left
    c.label((0.75, y), r"\mathrm{C}", pos="center", size="small", color="accent")
    c.label((0.75, y + 0.3), r"\alpha", pos="center", size="footnotesize", color="accent")
    lone_pair(c, (0.75, y - 0.25), -90, dist=0.1, color="accent")
    c.label((0.5, y - 0.3), r"-", pos="center", size="footnotesize", color="accent")
    c.segment((0.91, y), (1.25, y), color="ink", width=0.9)
    c.label((1.4, y), r"\mathrm{C}", pos="center", size="small", color="ink")
    double_bond(c, (1.56, y), (1.9, y), color="ink", width=0.9)
    c.label((2.05, y), r"\mathrm{O}", pos="center", size="small", color="ink")
    lone_pair(c, (2.05, y + 0.2), 90, dist=0.1, color="ink")
    lone_pair(c, (2.24, y), 0, dist=0.1, color="ink")
    push(c, (0.75, y - 0.3), (1.0, y + 0.4), (1.45, y + 0.25))
    push(c, (1.73, y + 0.18), (1.95, y + 0.45), (2.1, y + 0.25))

    # resonance arrow
    c.arrow((2.6, y), (3.2, y), color="ink", width=0.8)
    c.arrow((3.2, y), (2.6, y), color="ink", width=0.8)

    # oxyanion structure, right
    c.label((3.7, y), r"\mathrm{C}", pos="center", size="small", color="ink")
    double_bond(c, (3.86, y), (4.2, y), color="ink", width=0.9)
    c.label((4.35, y), r"\mathrm{C}", pos="center", size="small", color="ink")
    c.segment((4.51, y), (4.7, y), color="ink", width=0.9)
    c.label((4.85, y), r"\mathrm{O}", pos="center", size="small", color="accent")
    lone_pair(c, (4.85, y + 0.2), 90, dist=0.1, color="ink")
    lone_pair(c, (5.04, y), 0, dist=0.1, color="ink")
    lone_pair(c, (4.85, y - 0.2), -90, dist=0.1, color="ink")
    c.label((4.6, y - 0.3), r"-", pos="center", size="footnotesize", color="accent")

    # blended drawing below
    yb = 0.9
    c.label((1.9, yb), r"\mathrm{C}", pos="center", size="small", color="accent")
    c.label((1.9, yb + 0.3), r"\alpha", pos="center", size="footnotesize", color="accent")
    c.spline([(2.06, yb), (2.4, yb + 0.12), (2.74, yb)], color="muted", width=0.9)
    c.label((2.9, yb), r"\mathrm{C}", pos="center", size="small", color="ink")
    c.spline([(3.06, yb), (3.4, yb + 0.12), (3.74, yb)], color="muted", width=0.9)
    c.label((3.9, yb), r"\mathrm{O}", pos="center", size="small", color="ink")
    c.text((1.9, yb - 0.35), "the nucleophile", pos="center", size="footnotesize", color="accent")
    c.label((2.0, yb + 0.45), r"\delta^-", pos="center", size="footnotesize", color="muted")
    c.label((3.85, yb + 0.3), r"\delta^-", pos="center", size="footnotesize", color="muted")

    # note
    c.text((3.0, 0.15), "the charge sits mostly on the oxygen, but the carbon is the nucleophile", pos="center",
           size="footnotesize", color="ink")
