"""F3, Chapter 7, fig:one-step. A one-step mechanism: both bonds change together in one pass."""

from _f3_07 import CODE, lone_pair, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A one-step mechanism drawn in three frames. On the left, a nucleophile, a hydroxide O H minus with a lone"
       " pair, approaches a carbon joined to three hydrogens and to a leaving group X, from the side opposite the"
       " group. Two curved arrows are drawn at once: one from the oxygen lone pair to the carbon, one from the"
       " carbon-X bond to X. In the middle frame, a bracket shows the carbon part-bonded to both the incoming oxygen"
       " and the leaving X at the same time, marked with part bonds, labelled one pass, nothing stops here. On the"
       " right, the product: the carbon joined to the O H, with X minus gone. A note reads the two bonds change"
       " together in a single step.")


@figure("f3-07-one-step", size=(w(1), 2.9), aspect="auto", alt=ALT)
def one_step(c):
    y = 1.95
    c.path([(3.0, 0.55), (3.0, 2.7)], color="light", width=0.7)
    c.path([(6.4, 0.55), (6.4, 2.7)], color="light", width=0.7)

    # frame 1: hydroxide approaches the carbon opposite the leaving group
    c.label((0.55, y), r"\mathrm{HO^-}", pos="right", size="footnotesize", color="accent")
    lone_pair(c, (0.9, y + 0.2), 90, dist=0.12, color="ink")
    cx = 1.95
    c.label((cx, y), r"\mathrm{C}", pos="center", size="footnotesize", color="ink")
    c.label((cx, y + 0.4), r"\mathrm{H_3}", pos="center", size="scriptsize", color="mutedtext")
    c.segment((cx + 0.15, y), (cx + 0.55, y), color="ink", width=0.8)
    c.label((cx + 0.65, y), r"\mathrm{X}", pos="right", size="footnotesize", color="ink")
    push(c, (1.0, y + 0.26), (1.45, y + 0.5), (cx - 0.2, y + 0.06))
    push(c, (cx + 0.32, y + 0.06), (cx + 0.52, y + 0.42), (cx + 0.68, y + 0.2))

    # frame 2: the halfway picture, part bonds
    mx = 4.7
    c.label((mx, y), r"\mathrm{C}", pos="center", size="footnotesize", color="ink")
    c.segment((mx - 0.6, y), (mx - 0.18, y), color="ink", width=0.8, dash="dashed")
    c.segment((mx + 0.18, y), (mx + 0.6, y), color="ink", width=0.8, dash="dashed")
    c.label((mx - 0.75, y), r"\mathrm{O}", pos="left", size="footnotesize", color="accent")
    c.label((mx + 0.75, y), r"\mathrm{X}", pos="right", size="footnotesize", color="ink")
    c.path([(mx - 1.0, y + 0.5), (mx - 1.1, y + 0.5), (mx - 1.1, y - 0.5), (mx - 1.0, y - 0.5)],
           color="mutedtext", width=0.8)
    c.path([(mx + 1.0, y + 0.5), (mx + 1.1, y + 0.5), (mx + 1.1, y - 0.5), (mx + 1.0, y - 0.5)],
           color="mutedtext", width=0.8)
    c.text((mx, y - 0.72), "part bonds", pos="center", size="footnotesize", color="mutedtext")
    c.text((mx, y + 0.78), "one pass, nothing stops here", pos="center", size="footnotesize", color="ink")

    # frame 3: the product
    c.label((7.0, y), r"\mathrm{CH_3\!-\!OH}", pos="right", size="footnotesize", color="ink")
    c.label((8.1, y), r"\mathrm{X^-}", pos="right", size="footnotesize", color="accent")
    c.text((7.8, y - 0.5), "X has gone", pos="center", size="footnotesize", color="mutedtext")

    # note
    c.text((4.7, 0.35), "the two bonds change together in a single step",
           pos="center", size="footnotesize", color="mutedtext")
