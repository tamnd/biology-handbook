"""F3, Chapter 10, fig:carbonyl-hub. One carbon poor in electrons is the handle for five moves of the cell."""

from _f3_10 import CODE, carbonyl, ring, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A carbonyl group drawn in the centre, a carbon marked delta plus joined to an oxygen marked delta minus,"
       " labelled the handle. Five arrows point outward to five labelled branches. Up: nucleophilic addition, to a"
       " hemiacetal and an acetal, labelled this chapter, with a small sugar ring. Upper right: acyl transfer, a group"
       " leaves the carbonyl carbon, labelled Chapter 11. Lower right: enol and aldol, a carbon beside the carbonyl"
       " joins another carbon, labelled Chapter 12. Lower left: imine, a nitrogen adds and water leaves, labelled"
       " Chapter 13. Upper left: hydride adds, the carbonyl is reduced to an alcohol, labelled Chapter 14. A note"
       " reads one carbon poor in electrons is the handle for five moves of the cell.")


@figure("f3-10-carbonyl-hub", size=(w(0.95), 3.4), aspect="auto", alt=ALT)
def carbonyl_hub(c):
    cx, cy = 3.2, 1.95
    # the carbonyl at the centre, the handle
    carbonyl(c, cx - 0.25, cy, length=0.5, delta=True, lone=False)
    c.text((cx, cy - 0.62), "the handle", pos="center", size="footnotesize", color="mutedtext")

    # up: nucleophilic addition, this chapter
    c.arrow((cx, cy + 0.3), (cx, cy + 0.95), color="accent", width=0.8)
    c.text((cx, cy + 1.12), "nucleophilic addition", pos="center", size="footnotesize", color="accent")
    c.text((cx, cy + 1.32), "hemiacetal, acetal (this chapter)", pos="center", size="footnotesize", color="accent")
    ring(c, cx + 1.5, cy + 1.2, r=0.22)

    # upper right: acyl transfer, Chapter 11
    c.arrow((cx + 0.55, cy + 0.18), (cx + 1.35, cy + 0.6), color="ink", width=0.8)
    c.text((cx + 2.0, cy + 0.72), "acyl transfer", pos="center", size="footnotesize", color="ink")
    c.text((cx + 2.0, cy + 0.52), "Chapter 11", pos="center", size="footnotesize", color="mutedtext")

    # lower right: enol and aldol, Chapter 12
    c.arrow((cx + 0.55, cy - 0.18), (cx + 1.35, cy - 0.6), color="ink", width=0.8)
    c.text((cx + 2.0, cy - 0.52), "enol and aldol", pos="center", size="footnotesize", color="ink")
    c.text((cx + 2.0, cy - 0.72), "Chapter 12", pos="center", size="footnotesize", color="mutedtext")

    # lower left: imine, Chapter 13
    c.arrow((cx - 0.55, cy - 0.18), (cx - 1.35, cy - 0.6), color="ink", width=0.8)
    c.text((cx - 2.0, cy - 0.52), "imine", pos="center", size="footnotesize", color="ink")
    c.text((cx - 2.0, cy - 0.72), "Chapter 13", pos="center", size="footnotesize", color="mutedtext")

    # upper left: hydride adds, Chapter 14
    c.arrow((cx - 0.55, cy + 0.18), (cx - 1.35, cy + 0.6), color="ink", width=0.8)
    c.text((cx - 2.0, cy + 0.72), "hydride, to an alcohol", pos="center", size="footnotesize", color="ink")
    c.text((cx - 2.0, cy + 0.52), "Chapter 14", pos="center", size="footnotesize", color="mutedtext")

    # note
    c.text((cx, 0.3), "one carbon poor in electrons, the handle for five moves of the cell",
           pos="center", size="footnotesize", color="ink")
