"""F3, Chapter 10, fig:f3-10-chapter-map. The six stops of the chapter, from the double bond to the hub of the cell."""

import math

import numpy as np
from _f3_10 import sugar
from _f3_kit import CODE, chapter_map, dots, f, hexagon, inch, push  # noqa: F401
from bhb.figlib import figure


@figure("f3-10-chapter-map",
    size=(5.02, 1.8),
    alt="A path with six stops, left to right. The carbon-to-oxygen double bond, a C and an O joined by a"
    " double line with a plus on the carbon and a minus on the oxygen. A nucleophile adds to the carbon, a"
    " lone pair landing on the carbon. Adding water and an alcohol, a small H O H and an R O H above a"
    " carbonyl. The ring of glucose, a six-membered ring. A second alcohol, the acetal, two rings joined"
    " by an oxygen. The carbonyl in the cell, a hub with arrows pointing out. The last stop is drawn in"
    " the accent colour.")
def draw_chapter_map(c):
    inch(c)

    def bond(p, color):
        p.text((-0.14, -0.04), "C", pos="center")
        p.text((0.14, -0.04), "O", pos="center")
        for s in (1, -1):
            p.segment((-0.07, -0.04 + 0.022 * s), (0.065, -0.04 + 0.022 * s), width=1.0)
        p.label((-0.12, 0.13), r"\delta^{+}", pos="center", color="accent")
        p.label((0.16, 0.13), r"\delta^{-}", pos="center", color="dna")

    def lands(p, color):
        p.text((-0.08, -0.12), "C", pos="center")
        p.text((0.19, -0.12), "O", pos="center")
        for s in (1, -1):
            p.segment((-0.01, -0.12 + 0.022 * s), (0.115, -0.12 + 0.022 * s), width=1.0)
        dots(p, (-0.12, 0.17), 0, "accent")
        push(p, (-0.07, 0.16), (-0.05, -0.02), bend=-0.07, width=1.0)

    def two_adds(p, color):
        p.label((0, 0.15), f("HOH"), pos="center", color="dna")
        p.label((0, -0.01), f("ROH"), pos="center", color="accent")
        p.label((0, -0.18), f("C=O"), pos="center")

    def ring(p, color):
        sugar(p, (0, 0), s=0.2, one="", all=False)
        p.text((0.105, 0.09), "O", pos="center")

    def two_rings(p, color):
        for x in (-0.155, 0.155):
            hexagon(p, (x, 0.03), 0.1, width=1.0)
        p.polyline([(-0.07, -0.02), (0, -0.11), (0.07, -0.02)], color="accent", width=1.1)
        p.circle((0, -0.11), 0.035, fill="accent", color="accent")

    def hub(p, color):
        p.circle((0, 0), 0.07, fill="accent", color="accent")
        for k in range(5):
            d = np.array([math.cos(math.radians(90 + 72 * k)), math.sin(math.radians(90 + 72 * k))])
            p.arrow(0.09 * d, 0.27 * d, width=0.9, color="accent")

    chapter_map(
        c,
        [
            ("The carbon-|to-oxygen|double bond", bond),
            ("A nucleophile|adds to the|carbon", lands),
            ("Adding water|and an|alcohol", two_adds),
            ("The ring|of glucose", ring),
            ("A second|alcohol,|the acetal", two_rings),
            ("The carbonyl|in the cell", hub),
        ],
        width=5.02,
        r=0.33,
    )
