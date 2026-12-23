"""F3, Chapter 8, fig:two-step. The two-step path through a flat carbocation."""

from _f3_08 import CODE, lone_pair, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A two-step substitution in two panels. Panel 1, step one: a carbon joined to three groups and to a leaving"
       " group L, with one curved arrow from the carbon-to-L bond onto L; an arrow leads to a flat carbon with three"
       " bonds and a plus charge, labelled carbocation, the reactive intermediate, with an empty space marked above"
       " and below. Panel 2, step two: a nucleophile Nu with a lone pair approaches the flat carbon, and because the"
       " carbon is flat it can be reached from either face, shown by a dashed arrow from above and a dashed arrow from"
       " below; one curved arrow runs from the Nu lone pair to the carbon. Below, a caption reads step one is slow and"
       " makes the carbocation; step two is fast and can add the nucleophile to either face.")


@figure("f3-08-two-step", size=(w(1), 3.0), aspect="auto", alt=ALT)
def two_step(c):
    c.path([(4.7, 0.55), (4.7, 2.8)], color="light", width=0.7)
    c.text((2.2, 2.75), "step one: slow", pos="center", size="footnotesize", color="ink")
    c.text((7.0, 2.75), "step two: fast", pos="center", size="footnotesize", color="ink")

    # panel 1: loss of the leaving group -> carbocation
    y = 1.9
    cx = 1.1
    c.label((cx, y), r"\mathrm{C}", pos="center", size="footnotesize", color="ink")
    c.label((cx, y + 0.42), r"\mathrm{R_3}", pos="center", size="scriptsize", color="mutedtext")
    c.segment((cx + 0.16, y), (cx + 0.56, y), color="ink", width=0.8)
    c.label((cx + 0.68, y), r"\mathrm{L}", pos="right", size="footnotesize", color="ink")
    push(c, (cx + 0.34, y + 0.08), (cx + 0.55, y + 0.45), (cx + 0.72, y + 0.22))
    c.arrow((2.1, y), (3.0, y), color="ink", width=1.0)
    # the carbocation
    kx = 3.6
    c.label((kx, y), r"\mathrm{C^+}", pos="center", size="footnotesize", color="accent")
    c.segment((kx, y + 0.18), (kx, y + 0.52), color="mutedtext", width=0.8)   # empty space marks
    c.segment((kx, y - 0.18), (kx, y - 0.52), color="mutedtext", width=0.8)
    c.text((kx, y - 0.78), "carbocation,", pos="center", size="scriptsize", color="accent")
    c.text((kx, y - 1.0), "flat, electron-poor", pos="center", size="scriptsize", color="mutedtext")

    # panel 2: the nucleophile adds from either face
    fx = 7.0
    c.label((fx, y), r"\mathrm{C^+}", pos="center", size="footnotesize", color="accent")
    c.segment((fx - 0.4, y), (fx - 0.15, y), color="ink", width=0.8)
    c.segment((fx + 0.15, y), (fx + 0.4, y), color="ink", width=0.8)
    c.label((fx - 0.55, y), r"\mathrm{R}", pos="left", size="scriptsize", color="mutedtext")
    c.label((fx + 0.52, y), r"\mathrm{R}", pos="right", size="scriptsize", color="mutedtext")
    c.label((fx, y + 0.9), r"\mathrm{Nu}", pos="center", size="footnotesize", color="accent")
    lone_pair(c, (fx, y + 0.78), -90, dist=0.14, color="accent")
    c.segment((fx, y + 0.6), (fx, y + 0.2), color="accent", width=0.8, dash="dashed")   # from above
    c.segment((fx, y - 0.6), (fx, y - 0.2), color="accent", width=0.8, dash="dashed")   # from below
    c.text((fx + 1.0, y), "either face", pos="left", size="scriptsize", color="mutedtext")

    c.text((4.3, 0.45), "step one makes the carbocation; step two adds the nucleophile to either face",
           pos="center", size="footnotesize", color="mutedtext")
