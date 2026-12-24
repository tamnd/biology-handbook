"""F3, Chapter 16, fig:chromatography. Paper chromatography of a leaf extract, in three frames."""

from _f3_16 import CODE, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Three frames of a paper chromatography run, left to right. In the first a strip of paper stands in a shallow"
       " layer of solvent in a jar, with a single dark spot of leaf extract near the bottom labelled a mixture. In"
       " the second the solvent has climbed partway and the spot has begun to spread into bands of different colours."
       " In the third the solvent has climbed near the top and the mixture has separated into three bands at three"
       " heights, labelled from the bottom a polar pigment that sticks and moves little, a middle pigment, and at the"
       " top a non-polar pigment that runs with the solvent. A caption reads each pigment moves by how strongly it"
       " sticks; polarity decides the distance.")


def jar(c, x0, solvent_h, spots):
    # the jar, open at the top
    c.path([(x0, 2.9), (x0, 0.5), (x0 + 2.6, 0.5), (x0 + 2.6, 2.9)], color="muted", width=1.0)
    # the solvent layer
    c.region([(x0, 0.5), (x0 + 2.6, 0.5), (x0 + 2.6, 0.5 + solvent_h), (x0, 0.5 + solvent_h)],
             color="water", k=0.7)
    # the paper strip
    sx = x0 + 1.3
    c.path([(sx - 0.25, 2.8), (sx - 0.25, 0.7), (sx + 0.25, 0.7), (sx + 0.25, 2.8)],
           color="ink", width=0.8)
    # the solvent front on the paper
    c.segment((sx - 0.25, 0.7 + solvent_h), (sx + 0.25, 0.7 + solvent_h), color="muted", width=0.6, dash="dashed")
    for yy, col in spots:
        c.circle((sx, yy), 0.1, color=col, width=1.0, fill=col)


@figure("f3-16-chromatography", size=(w(0.9), 3.3), aspect="auto", alt=ALT)
def chromatography(c):
    jar(c, 0.3, 0.3, [(0.95, "plastid")])
    c.text((1.6, 0.1), "a mixture", pos="center", size="scriptsize", color="ink")
    jar(c, 3.6, 1.1, [(1.25, "plastid"), (1.55, "rna")])
    c.text((4.9, 0.1), "it spreads", pos="center", size="scriptsize", color="ink")
    jar(c, 6.9, 2.0, [(1.05, "plastid"), (1.9, "rna"), (2.55, "accent")])
    sx = 6.9 + 1.3
    c.text((sx + 0.45, 1.05), "polar, sticks", pos="right", size="scriptsize", color="mutedtext")
    c.text((sx + 0.45, 1.9), "middle", pos="right", size="scriptsize", color="mutedtext")
    c.text((sx + 0.45, 2.55), "non-polar, runs", pos="right", size="scriptsize", color="mutedtext")
    c.text((5.0, -0.25), "each pigment moves by how strongly it sticks; polarity decides the distance",
           pos="center", size="scriptsize", color="ink")
