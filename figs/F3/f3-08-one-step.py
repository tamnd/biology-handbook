"""F3, Chapter 8, fig:one-step. The one-step path: both bonds change together, backside attack."""

from _f3_08 import CODE, lone_pair, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A one-step substitution in three frames. In the first frame a nucleophile, Nu with a lone pair, approaches a"
       " carbon from the left, on the side opposite a leaving group L on the right; the carbon carries three"
       " hydrogens. Two curved arrows are drawn together: one from the nucleophile to the carbon, one from the"
       " carbon-to-L bond onto L. In the middle frame a bracket holds the carbon with the three hydrogens in a flat"
       " plane, part bonded to the Nu on the left and to the L on the right by dashed lines, labelled one transition"
       " state, part bonds to both. In the third frame the product: the carbon joined to the Nu on the left, with the"
       " three hydrogens now leaning the other way, and L gone as an anion. A note reads the two bonds change"
       " together, in one pass.")


@figure("f3-08-one-step", size=(w(1), 2.9), aspect="auto", alt=ALT)
def one_step(c):
    y = 1.95
    c.path([(3.0, 0.55), (3.0, 2.7)], color="light", width=0.7)
    c.path([(6.3, 0.55), (6.3, 2.7)], color="light", width=0.7)

    # frame 1: Nu approaches opposite L
    c.label((0.55, y), r"\mathrm{Nu}", pos="right", size="footnotesize", color="accent")
    lone_pair(c, (0.95, y + 0.2), 90, dist=0.12, color="accent")
    cx = 2.0
    c.label((cx, y), r"\mathrm{C}", pos="center", size="footnotesize", color="ink")
    c.label((cx, y + 0.42), r"\mathrm{H_3}", pos="center", size="scriptsize", color="mutedtext")
    c.segment((cx + 0.16, y), (cx + 0.56, y), color="ink", width=0.8)
    c.label((cx + 0.68, y), r"\mathrm{L}", pos="right", size="footnotesize", color="ink")
    push(c, (1.05, y + 0.26), (1.5, y + 0.5), (cx - 0.22, y + 0.06))
    push(c, (cx + 0.34, y + 0.08), (cx + 0.54, y + 0.44), (cx + 0.72, y + 0.22))

    # frame 2: the transition state, part bonds, flat carbon
    mx = 4.65
    c.label((mx, y), r"\mathrm{C}", pos="center", size="footnotesize", color="ink")
    c.segment((mx - 0.6, y), (mx - 0.18, y), color="accent", width=0.8, dash="dashed")
    c.segment((mx + 0.18, y), (mx + 0.6, y), color="ink", width=0.8, dash="dashed")
    c.label((mx - 0.75, y), r"\mathrm{Nu}", pos="left", size="footnotesize", color="accent")
    c.label((mx + 0.72, y), r"\mathrm{L}", pos="right", size="footnotesize", color="ink")
    c.segment((mx, y + 0.16), (mx, y + 0.5), color="mutedtext", width=0.8)       # flat H3 plane, up
    c.segment((mx, y - 0.16), (mx, y - 0.5), color="mutedtext", width=0.8)       # down
    c.path([(mx - 1.05, y + 0.6), (mx - 1.15, y + 0.6), (mx - 1.15, y - 0.6), (mx - 1.05, y - 0.6)],
           color="mutedtext", width=0.8)
    c.path([(mx + 1.05, y + 0.6), (mx + 1.15, y + 0.6), (mx + 1.15, y - 0.6), (mx + 1.05, y - 0.6)],
           color="mutedtext", width=0.8)
    c.text((mx, y - 0.78), "part bonds to both", pos="center", size="footnotesize", color="mutedtext")
    c.text((mx, y + 0.78), "one transition state", pos="center", size="footnotesize", color="ink")

    # frame 3: the product, three groups leaning the other way
    px = 7.3
    c.label((px, y), r"\mathrm{Nu\!-\!CH_3}", pos="right", size="footnotesize", color="accent")
    c.label((8.75, y), r"\mathrm{L^-}", pos="right", size="footnotesize", color="ink")
    c.text((8.0, y - 0.55), "L has gone", pos="center", size="footnotesize", color="mutedtext")

    # note
    c.text((4.65, 0.35), "the two bonds change together, in one pass",
           pos="center", size="footnotesize", color="mutedtext")
