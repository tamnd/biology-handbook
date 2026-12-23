"""F3, Chapter 12, fig:acetyl-coa. Acetyl-CoA: a ready enolate and a good leaving group, one thioester."""

from _f3_12 import CODE, double_bond, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Acetyl-CoA drawn in two parts. On the left, the acetyl group: a methyl carbon joined to a carbonyl carbon,"
       " with the three alpha hydrogens on the methyl marked in the accent colour. The carbonyl carbon is joined to a"
       " sulfur atom, drawn large and labelled S. On the right, a rounded block labelled coenzyme A stands for the rest"
       " of the molecule. The bond between the carbonyl and the sulfur is ringed and labelled the thioester bond. Two"
       " call-outs point to the acetyl group: one reads acidic alpha hydrogens, a ready enolate, and the other reads"
       " S-CoA, a good leaving group. A note reads one thioester, two jobs: a carbon nucleophile and an acyl donor.")


@figure("f3-12-acetyl-coa", size=(w(0.85), 2.8), aspect="auto", alt=ALT)
def acetyl_coa(c):
    y = 1.8
    # the acetyl group
    c.label((0.7, y), r"\mathrm{CH_3}", pos="center", size="small", color="accent")
    c.label((0.7, y + 0.32), r"\alpha", pos="center", size="footnotesize", color="accent")
    c.segment((0.98, y), (1.22, y), color="ink", width=0.9)
    c.label((1.4, y), r"\mathrm{C}", pos="center", size="small", color="ink")
    double_bond(c, (1.4, y + 0.16), (1.4, y + 0.42), color="ink", width=0.9)
    c.label((1.4, y + 0.56), r"\mathrm{O}", pos="center", size="small", color="ink")
    c.segment((1.56, y), (1.82, y), color="ink", width=0.9)
    c.label((2.0, y), r"\mathrm{S}", pos="center", size="small", color="accent")
    c.circle((1.72, y), 0.2, color="accent", width=1.0)
    c.text((1.72, y - 0.4), "the thioester bond", pos="center", size="footnotesize", color="accent")

    # the coenzyme A block
    c.rounded_rect(2.4, y - 0.4, 3.7, y + 0.4, 0.12, color="ink", width=0.9, fill="light")
    c.text((3.05, y), "coenzyme A", pos="center", size="footnotesize", color="ink")
    c.segment((2.16, y), (2.4, y), color="ink", width=0.9)

    # call-outs
    c.text((0.9, y + 0.95), "acidic alpha hydrogens,", pos="center", size="footnotesize", color="ink")
    c.text((0.9, y + 0.72), "a ready enolate", pos="center", size="footnotesize", color="mutedtext")
    c.arrow((0.8, y + 0.6), (0.72, y + 0.2), color="muted", width=0.7)
    c.text((2.3, y + 0.95), "S-CoA,", pos="center", size="footnotesize", color="ink")
    c.text((2.3, y + 0.72), "a good leaving group", pos="center", size="footnotesize", color="mutedtext")
    c.arrow((2.15, y + 0.6), (2.02, y + 0.2), color="muted", width=0.7)

    # note
    c.text((1.9, 0.55), "one thioester, two jobs:", pos="center", size="footnotesize", color="ink")
    c.text((1.9, 0.3), "a carbon nucleophile and an acyl donor", pos="center", size="footnotesize",
           color="mutedtext")
