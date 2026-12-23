"""F3, Chapter 12, fig:summary. The chapter in one picture: the nucleophile, the join and cut, the thioester."""

from _f3_12 import CODE, carbonyl, double_bond, lone_pair, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Three panels. The left panel shows a carbonyl with its alpha carbon; a base lifts the alpha hydrogen to give"
       " an enolate, whose alpha carbon is marked the nucleophile. The middle panel shows the aldol reaction as a"
       " forward arrow joining two carbons with a new bond and an O H, and the retro-aldol as a backward arrow cutting"
       " a six-carbon sugar into two three-carbon pieces. The right panel shows acetyl-CoA, a two-carbon unit on a"
       " coenzyme A block joined by a thioester bond, running a Claisen condensation to join carbon to carbon. A"
       " caption reads make a carbon beside a carbonyl a nucleophile, then add it to another carbon.")


@figure("f3-12-summary", size=(w(0.97), 3.0), aspect="auto", alt=ALT)
def summary(c):
    c.path([(4.0, 0.4), (4.0, 2.7)], color="light", width=0.8)
    c.path([(7.9, 0.4), (7.9, 2.7)], color="light", width=0.8)

    # panel A: make the alpha carbon a nucleophile
    c.text((2.0, 2.5), "make it a nucleophile", pos="center", size="footnotesize", color="ink")
    c.label((1.3, 1.8), r"\mathrm{C}", pos="center", size="small", color="accent")
    c.label((1.3, 2.1), r"\alpha", pos="center", size="footnotesize", color="accent")
    c.segment((1.46, 1.8), (1.7, 1.8), color="ink", width=0.9)
    carbonyl(c, 1.85, 1.8, length=0.5)
    c.label((0.95, 1.5), r"\mathrm{B}", pos="center", size="footnotesize", color="accent")
    push(c, (1.3, 1.6), (1.05, 1.55), (1.0, 1.4))
    lone_pair(c, (1.3, 1.55), -90, dist=0.1, color="accent")
    c.text((2.0, 0.9), "the enolate:", pos="center", size="footnotesize", color="ink")
    c.text((2.0, 0.65), "the carbon is the nucleophile", pos="center", size="footnotesize", color="accent")

    # panel B: join and cut
    c.text((5.95, 2.5), "join and cut", pos="center", size="footnotesize", color="ink")
    c.point((5.2, 1.95), color="ink", r=1.5)
    c.segment((5.25, 1.95), (5.55, 1.95), color="ink", width=0.9)
    c.point((5.6, 1.95), color="ink", r=1.5)
    c.label((5.6, 2.2), r"\mathrm{OH}", pos="center", size="footnotesize", color="accent")
    c.arrow((4.9, 1.6), (6.0, 1.6), color="ink", width=0.8)
    c.text((5.45, 1.38), "aldol", pos="center", size="footnotesize", color="mutedtext")
    c.label((5.0, 1.0), r"\mathrm{C_6}", pos="center", size="footnotesize", color="ink")
    c.arrow((6.3, 1.0), (5.3, 1.0), color="ink", width=0.8)
    c.text((5.75, 0.78), "retro-aldol", pos="center", size="footnotesize", color="mutedtext")
    c.label((6.55, 1.0), r"\mathrm{C_3 + C_3}", pos="center", size="footnotesize", color="ink")

    # panel C: the thioester and the Claisen
    c.text((10.0, 2.5), "the thioester", pos="center", size="footnotesize", color="ink")
    c.label((9.2, 1.9), r"\mathrm{CH_3}", pos="center", size="footnotesize", color="accent")
    c.segment((9.46, 1.9), (9.66, 1.9), color="ink", width=0.9)
    c.label((9.8, 1.9), r"\mathrm{C}", pos="center", size="footnotesize", color="ink")
    double_bond(c, (9.8, 2.04), (9.8, 2.26), color="ink", width=0.8)
    c.label((9.8, 2.38), r"\mathrm{O}", pos="center", size="footnotesize", color="ink")
    c.segment((9.94, 1.9), (10.12, 1.9), color="ink", width=0.9)
    c.label((10.26, 1.9), r"\mathrm{S}", pos="center", size="footnotesize", color="accent")
    c.rounded_rect(10.5, 1.68, 11.3, 2.12, 0.1, color="ink", width=0.8, fill="light")
    c.text((10.9, 1.9), "CoA", pos="center", size="footnotesize", color="ink")
    c.segment((10.4, 1.9), (10.5, 1.9), color="ink", width=0.9)
    c.text((10.0, 0.9), "a Claisen condensation", pos="center", size="footnotesize", color="ink")
    c.text((10.0, 0.65), "joins carbon to carbon", pos="center", size="footnotesize", color="mutedtext")

    # caption
    c.text((5.95, 0.2), "make a carbon beside a carbonyl a nucleophile, then add it to another carbon",
           pos="center", size="footnotesize", color="ink")
