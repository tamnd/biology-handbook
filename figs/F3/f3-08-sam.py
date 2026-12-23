"""F3, Chapter 8, fig:sam. SAM carries a methyl group on a charged sulfur."""

from _f3_08 import CODE, box, lone_pair, methyl, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A drawing of S-adenosylmethionine. In the centre a sulfur atom carries a plus charge and joins three bonds. Up"
       " and to the left, a methyl group drawn as a carbon with three hydrogens, marked with a small part positive"
       " sign and labelled the methyl that moves. To the right, a large box labelled adenosyl, from ATP. Down and to"
       " the left, a box labelled methionine chain, with a plus charge on an amino nitrogen and a minus charge on a"
       " carboxyl group. A dashed arrow from a nucleophile below points up at the methyl carbon from the side opposite"
       " the sulfur. A note reads the positive sulfur makes the methyl an electrophile and the rest a good leaving"
       " group.")


@figure("f3-08-sam", size=(w(0.95), 3.0), aspect="auto", alt=ALT)
def sam(c):
    sx, sy = 3.0, 1.7
    c.label((sx, sy), r"\mathrm{S^+}", pos="center", size="small", color="accent")

    # methyl up and left
    mx, my = sx - 1.0, sy + 0.85
    methyl(c, mx, my)
    c.segment((sx - 0.12, sy + 0.12), (mx + 0.3, my - 0.22), color="ink", width=0.8)
    c.label((mx - 0.02, my + 0.3), r"\delta+", pos="center", size="scriptsize", color="accent")
    c.text((mx - 0.65, my - 0.35), "the methyl", pos="center", size="scriptsize", color="accent")
    c.text((mx - 0.65, my - 0.57), "that moves", pos="center", size="scriptsize", color="accent")

    # adenosyl right
    box(c, (sx + 1.4, sy), 0.7, 0.3, "adenosyl")
    c.segment((sx + 0.22, sy), (sx + 0.68, sy), color="ink", width=0.8)
    c.text((sx + 1.4, sy - 0.5), "from ATP", pos="center", size="scriptsize", color="mutedtext")

    # methionine chain down and left
    box(c, (sx - 0.3, sy - 0.95), 0.9, 0.3, "methionine chain", size="scriptsize")
    c.segment((sx - 0.1, sy - 0.2), (sx - 0.25, sy - 0.62), color="ink", width=0.8)

    # the nucleophile attacks from below, opposite the sulfur
    nx, ny = mx + 0.35, my - 1.35
    c.label((nx, ny), r"\mathrm{Nu}", pos="center", size="footnotesize", color="ink")
    lone_pair(c, (nx, ny + 0.18), 90, dist=0.12, color="ink")
    c.segment((nx + 0.05, ny + 0.3), (mx + 0.22, my - 0.3), color="ink", width=0.8, dash="dashed")

    c.text((3.4, 0.5), "the positive sulfur makes the methyl an electrophile and the rest a good leaving group",
           pos="center", size="footnotesize", color="mutedtext")
