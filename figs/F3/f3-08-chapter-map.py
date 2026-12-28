"""F3, Chapter 8, fig:f3-08-chapter-map. The seven stops of the chapter, from the swap of a group to the methyl
donor of the cell."""

import math

from _f3_kit import CODE, ball, chapter_map, dots, f, inch, push  # noqa: F401
from bhb.figlib import figure, tint


@figure("f3-08-chapter-map",
    size=(5.02, 1.8),
    alt="A path with seven stops, left to right. One group for another, a carbon with a group swapped. The"
    " leaving group, a group departing with a pair of dots. Substitution in one step, a single arrow in"
    " and a single arrow out together. Inversion of the carbon, three bonds flipping like an umbrella."
    " Substitution in two steps, a flat positive carbon between two arrows. What controls the path, a"
    " small signpost with four labels. The methyl donor of the cell, a sulfur handing over a methyl group."
    " The last stop is drawn in the accent colour.")
def draw_chapter_map(c):
    inch(c)

    def swapped(p, color):
        for s in (1, -1):
            p.segment((-0.13, 0.08 * s), (0.06, 0.08 * s), width=1.2)
            p.circle((-0.15, 0.08 * s), 0.035, fill="ink", color="ink")
        p.circle((0.11, 0.08), 0.05, fill="white", color="ink", width=1.0)
        p.circle((0.11, -0.08), 0.05, fill="accent", color="accent", width=1.0)

    def leaves(p, color):
        p.circle((-0.17, 0), 0.04, fill="ink", color="ink")
        dots(p, (-0.02, 0), 0, "accent")
        p.circle((0.06, 0), 0.055, fill="white", color="ink", width=1.0)
        p.arrow((0.13, 0), (0.25, 0), color="accent", width=1.0)

    def pass_(p, color):
        p.circle((0.02, -0.06), 0.035, fill="ink", color="ink")
        p.segment((0.02, -0.06), (0.17, -0.06), width=1.1)
        push(p, (-0.22, -0.02), (0.0, 0.0), bend=0.08, width=0.9)
        push(p, (0.1, -0.03), (0.22, 0.0), bend=0.07, width=0.9)

    def turn(p, color):
        for s, col in ((-1, "muted"), (1, "ink")):
            for a in (55, 0, -55):
                q = (0.12 * s + 0.0, 0)
                e = (q[0] - s * 0.0 + s * 0.12 * math.cos(math.radians(a)), 0.13 * math.sin(math.radians(a)) - 0.04)
                p.segment((q[0] - 0.02 * s, -0.04), e, width=1.1, color=col)
        push(p, (-0.13, 0.1), (0.13, 0.1), bend=0.07, width=0.9)

    def twice(p, color):
        ball(p, (0, 0), 0.09, "+", fill="accent", k=0.8)
        p.arrow((-0.16, 0.18), (-0.06, 0.09), color="accent", width=1.0)
        p.arrow((-0.16, -0.18), (-0.06, -0.09), color="accent", width=1.0)

    def sign(p, color):
        p.segment((0, -0.22), (0, 0.2), width=1.4)
        for i, s in enumerate((1, -1, 1, -1)):
            y = 0.14 - 0.085 * i
            p.polygon(
                [(0, y + 0.032), (0.13 * s, y + 0.032), (0.17 * s, y), (0.13 * s, y - 0.032), (0, y - 0.032)],
                color="ink",
                width=0.7,
                fill=tint("energy", 0.6),
            )

    def donor(p, color):
        p.label((-0.14, -0.05), f("S+"), pos="center")
        p.segment((-0.05, -0.06), (0.04, -0.06), width=1.1)
        p.circle((0.08, -0.06), 0.04, fill="accent", color="accent")
        push(p, (0.09, 0.0), (0.22, 0.06), bend=0.07, width=0.9)

    chapter_map(
        c,
        [
            ("One group|for|another", swapped),
            ("The|leaving|group", leaves),
            ("One step", pass_),
            ("Inversion", turn),
            ("Two steps", twice),
            ("What|controls|the path", sign),
            ("The methyl|donor", donor),
        ],
        width=5.1,
        r=0.3,
    )
