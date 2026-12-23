"""F3, Chapter 8, fig:opening-plate. SAM hands its methyl group to a nucleophile in one step."""

from _f3_08 import CODE, box, lone_pair, methyl, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("On the left a molecule called S-adenosylmethionine, SAM, is drawn in outline. Its sulfur atom carries a"
       " positive charge and joins three groups: a methyl group drawn as a small carbon with three hydrogens, a large"
       " adenosyl group drawn as a box, and a chain drawn as a second box. A nucleophile, an oxygen with a lone pair"
       " on a small molecule, sits to the right of the methyl group, on the side opposite the sulfur. A curved arrow"
       " runs from the oxygen lone pair to the methyl carbon, and a second curved arrow runs from the carbon-to-sulfur"
       " bond onto the sulfur. On the right, after a reaction arrow, the products are drawn: the methyl group now"
       " joined to the oxygen of the small molecule, and the sulfur now neutral with only two groups, labelled"
       " S-adenosylhomocysteine. A caption reads one methyl group changes its owner, in a single step.")


@figure("f3-08-opening-plate", size=(w(1), 3.05), aspect="auto", alt=ALT)
def opening_plate(c):
    # SAM, left
    sx, sy = 1.9, 1.95
    c.label((sx, sy), r"\mathrm{S^+}", pos="center", size="small", color="accent")
    methyl(c, sx - 0.05, sy + 0.72)                                  # methyl up and left
    c.segment((sx - 0.03, sy + 0.2), (sx - 0.03, sy + 0.5), color="ink", width=0.8)
    box(c, (sx + 1.15, sy), 0.55, 0.26, "adenosyl")                  # adenosyl right
    c.segment((sx + 0.22, sy), (sx + 0.58, sy), color="ink", width=0.8)
    box(c, (sx - 0.25, sy - 0.75), 0.6, 0.26, "methionine")          # chain down
    c.segment((sx - 0.1, sy - 0.2), (sx - 0.2, sy - 0.46), color="ink", width=0.8)
    c.text((sx, sy - 1.3), "SAM", pos="center", size="footnotesize", color="accent")

    # the nucleophile, on the far side of the methyl from the sulfur
    c.label((sx + 0.95, sy + 0.9), r"\mathrm{O}", pos="center", size="footnotesize", color="ink")
    lone_pair(c, (sx + 0.95, sy + 1.02), 90, dist=0.14, color="ink")
    c.text((sx + 1.5, sy + 0.9), "nucleophile", pos="left", size="footnotesize", color="mutedtext")

    # the two arrows of the step
    push(c, (sx + 0.78, sy + 0.86), (sx + 0.35, sy + 0.92), (sx + 0.1, sy + 0.82))
    push(c, (sx - 0.02, sy + 0.5), (sx - 0.35, sy + 0.4), (sx - 0.18, sy + 0.12))

    # reaction arrow
    c.arrow((4.3, sy), (5.3, sy), color="ink", width=1.0)

    # products, right
    px = 6.6
    c.label((px, sy + 0.72), r"\mathrm{O\!-\!CH_3}", pos="center", size="footnotesize", color="accent")
    c.text((px, sy + 0.36), "methyl moved", pos="center", size="footnotesize", color="mutedtext")
    c.label((px, sy), r"\mathrm{S}", pos="center", size="small", color="ink")
    box(c, (px, sy - 0.75), 0.95, 0.26, "SAH", size="footnotesize")
    c.segment((px, sy - 0.2), (px, sy - 0.46), color="ink", width=0.8)

    # caption
    c.text((4.3, 0.55), "one methyl group changes its owner, in a single step",
           pos="center", size="footnotesize", color="ink")
