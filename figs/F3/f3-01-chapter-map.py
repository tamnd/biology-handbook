"""F3, Chapter 1, fig:f3-01-chapter-map. The six stops of the chapter."""

import math

import numpy as np
from _f3_kit import CODE, chapter_map, hexagon, inch  # noqa: F401
from bhb.figlib import figure


@figure("f3-01-chapter-map",
    size=(4.75, 1.2),
    alt="A path with six stops, left to right, each with a small icon. One carbon with four bonds, a cross of"
    " four lines. Chains, rings and branches, a zigzag and a hexagon. The same formula, many forms, two"
    " different zigzags. Single, double and triple bonds, one line, two lines and three lines between two"
    " dots. The frames of life, a ring and a long tail. Carbon across scales, a small globe. The last stop"
    " sits a little below the line.")
def draw_chapter_map(c):
    inch(c)

    def four(p, color):
        for a in (45, 135, 225, 315):
            p.segment(
                (0, 0), (0.19 * math.cos(math.radians(a)), 0.19 * math.sin(math.radians(a))), color=color, width=1.1
            )
        p.point((0, 0), color=color, r=2.4)

    def frames(p, color):
        p.polyline([(-0.2, 0.1), (-0.1, 0.17), (0, 0.1), (0.1, 0.17), (0.2, 0.1)], color=color, width=1.0)
        hexagon(p, (0, -0.1), 0.12, color=color)

    def forms(p, color):
        p.polyline([(-0.17, 0.06), (-0.06, 0.13), (0.06, 0.06), (0.17, 0.13)], color=color, width=1.0)
        p.polyline([(-0.13, -0.16), (0, -0.1), (0.13, -0.16)], color=color, width=1.0)
        p.segment((0, -0.1), (0, 0.0), color=color, width=1.0)

    def bonds(p, color):
        for y, k in ((0.13, 1), (0, 2), (-0.13, 3)):
            for s in np.arange(k) - (k - 1) / 2:
                p.segment((-0.13, y + 0.034 * s), (0.13, y + 0.034 * s), color=color, width=0.9)
            for x in (-0.15, 0.15):
                p.point((x, y), color=color, r=1.8)

    def life(p, color):
        hexagon(p, (-0.12, 0.04), 0.1, color=color)
        p.polyline(
            [(-0.033, -0.01), (0.04, -0.06), (0.11, -0.01), (0.18, -0.06), (0.25, -0.01)], color=color, width=1.0
        )

    def globe(p, color):
        p.circle((0, 0), 0.19, color=color, width=1.0)
        t = np.linspace(-90, 90, 13)
        for s in (-0.09, 0.09):
            p.curve(
                [(s * math.cos(math.radians(a)), 0.19 * math.sin(math.radians(a))) for a in t], color=color, width=0.7
            )
        for y in (-0.09, 0, 0.09):
            x = math.sqrt(0.19**2 - y * y)
            p.segment((-x, y), (x, y), color=color, width=0.7)

    chapter_map(
        c,
        [
            ("one carbon,|four bonds", four),
            ("chains, rings,|branches", frames),
            ("one formula,|many forms", forms),
            ("one, two and|three bonds", bonds),
            ("the frames|of life", life),
            ("carbon across|scales", globe),
        ],
        width=4.86,
        r=0.31,
        drop=0.14,
    )
