"""F3, Chapter 8, fig:summary. The move, the two paths and the methyl donor on one picture."""

from _f3_08 import CODE, box, lone_pair, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Three panels. The left panel shows the one move: a nucleophile Nu with a lone pair sends a curved arrow to a"
       " carbon that carries a leaving group L, and a second arrow runs from the carbon-to-L bond onto L, labelled one"
       " group for another. The middle panel shows the two paths: an upper row with a backside attack and the words"
       " one step, inversion, rate on both; and a lower row with a flat plus-charged carbon and the words two steps,"
       " carbocation, rate on the carbon. The right panel shows SAM, a methyl group on a plus-charged sulfur, with an"
       " arrow to a target and SAH left behind, labelled the methyl donor of the cell.")


@figure("f3-08-summary", size=(w(0.97), 2.85), aspect="auto", alt=ALT)
def summary(c):
    c.path([(3.5, 0.5), (3.5, 2.6)], color="light", width=0.7)
    c.path([(7.3, 0.5), (7.3, 2.6)], color="light", width=0.7)

    # left panel: the one move
    y = 1.8
    c.label((0.6, y), r"\mathrm{Nu}", pos="right", size="footnotesize", color="accent")
    lone_pair(c, (1.0, y + 0.2), 90, dist=0.12, color="accent")
    cx = 2.0
    c.label((cx, y), r"\mathrm{C}", pos="center", size="footnotesize", color="ink")
    c.segment((cx + 0.15, y), (cx + 0.5, y), color="ink", width=0.8)
    c.label((cx + 0.62, y), r"\mathrm{L}", pos="right", size="footnotesize", color="ink")
    push(c, (1.1, y + 0.24), (1.5, y + 0.48), (cx - 0.2, y + 0.06))
    push(c, (cx + 0.3, y + 0.08), (cx + 0.5, y + 0.42), (cx + 0.66, y + 0.2))
    c.text((1.9, 0.75), "one group for another", pos="center", size="footnotesize", color="ink")

    # middle panel: the two paths
    mx = 5.4
    c.text((mx, 2.35), "one step: inversion, rate on both", pos="center", size="scriptsize", color="accent")
    c.label((mx - 1.1, 1.95), r"\mathrm{Nu}", pos="right", size="scriptsize", color="accent")
    c.arrow((mx - 0.7, 1.95), (mx - 0.1, 1.95), color="accent", width=0.8)
    c.label((mx + 0.05, 1.95), r"\mathrm{C}", pos="center", size="scriptsize", color="ink")
    c.label((mx + 0.5, 1.95), r"\mathrm{L}", pos="right", size="scriptsize", color="ink")
    c.segment((4.4, 1.55), (6.4, 1.55), color="light", width=0.5)
    c.text((mx, 1.25), "two steps: carbocation, rate on C", pos="center", size="scriptsize", color="mutedtext")
    c.label((mx, 0.9), r"\mathrm{C^+}", pos="center", size="scriptsize", color="mutedtext")
    c.segment((mx - 0.45, 0.9), (mx - 0.15, 0.9), color="mutedtext", width=0.6)
    c.segment((mx + 0.15, 0.9), (mx + 0.45, 0.9), color="mutedtext", width=0.6)

    # right panel: SAM
    sx, sy = 8.6, 1.9
    c.label((sx, sy), r"\mathrm{CH_3{-}S^+}", pos="center", size="scriptsize", color="accent")
    c.arrow((sx, sy - 0.3), (sx, sy - 0.75), color="ink", width=0.8)
    c.text((sx, sy - 0.95), "target", pos="center", size="scriptsize", color="ink")
    box(c, (sx + 0.05, sy - 1.35), 0.55, 0.26, "SAH", size="scriptsize")
    c.text((sx, 0.6), "the methyl donor", pos="center", size="footnotesize", color="accent")
