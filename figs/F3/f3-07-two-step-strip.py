"""F3, Chapter 7, fig:two-step-strip. A two-step substitution through a carbocation."""

from _f3_07 import CODE, lone_pair, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two panels. Panel 1: a carbon joined to three groups and to a leaving group X, with a curved arrow from the"
       " carbon-X bond to X; an arrow leads to a flat, three-bonded carbon carrying a plus charge, labelled"
       " carbocation, the reactive intermediate. Panel 2: a water molecule with a lone pair approaches the positive"
       " carbon, with a curved arrow from the oxygen lone pair to the carbon; an arrow leads to the carbon now joined"
       " to the oxygen. Below, a caption reads step 1 makes the carbocation and is slow; step 2 uses it up and is"
       " fast.")


@figure("f3-07-two-step-strip", size=(w(1), 2.9), aspect="auto", alt=ALT)
def two_step_strip(c):
    y = 1.95
    c.path([(4.55, 0.55), (4.55, 2.7)], color="light", width=0.8)
    c.text((2.2, 2.7), "step 1", pos="center", size="footnotesize", color="ink")
    c.text((6.9, 2.7), "step 2", pos="center", size="footnotesize", color="ink")

    # panel 1: C-X breaks to give the carbocation
    cx = 1.3
    c.label((cx, y), r"\mathrm{C}", pos="center", size="footnotesize", color="ink")
    c.label((cx, y + 0.4), r"\mathrm{R_3}", pos="center", size="scriptsize", color="mutedtext")
    c.segment((cx + 0.15, y), (cx + 0.55, y), color="ink", width=0.8)
    c.label((cx + 0.65, y), r"\mathrm{X}", pos="right", size="footnotesize", color="ink")
    push(c, (cx + 0.32, y + 0.08), (cx + 0.55, y + 0.45), (cx + 0.72, y + 0.22))
    c.arrow((2.5, y), (3.3, y), color="ink", width=0.9)
    c.label((3.75, y), r"\mathrm{C^+}", pos="center", size="footnotesize", color="accent")
    c.label((3.75, y + 0.4), r"\mathrm{R_3}", pos="center", size="scriptsize", color="mutedtext")
    c.text((3.75, y - 0.5), "carbocation", pos="center", size="footnotesize", color="accent")
    c.text((3.75, y - 0.78), "the intermediate", pos="center", size="footnotesize", color="mutedtext")

    # panel 2: water adds to the positive carbon
    c.label((5.2, y), r"\mathrm{H_2O}", pos="right", size="footnotesize", color="ink")
    lone_pair(c, (5.5, y + 0.2), 90, dist=0.12, color="ink")
    c.label((6.4, y), r"\mathrm{C^+}", pos="center", size="footnotesize", color="accent")
    c.label((6.4, y + 0.4), r"\mathrm{R_3}", pos="center", size="scriptsize", color="mutedtext")
    push(c, (5.6, y + 0.26), (6.0, y + 0.5), (6.2, y + 0.12))
    c.arrow((7.1, y), (7.9, y), color="ink", width=0.9)
    c.label((8.3, y), r"\mathrm{C\!-\!O}", pos="center", size="footnotesize", color="ink")

    # caption
    c.text((4.5, 0.35), "step 1 makes the carbocation and is slow; step 2 uses it up and is fast",
           pos="center", size="footnotesize", color="mutedtext")
