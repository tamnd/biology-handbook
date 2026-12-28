"""F3, Chapter 11, fig:f3-11-chapter-map. The six stops of the chapter, from the acyl group to its transfer in the
cell."""

from _f3_11 import enzyme
from _f3_kit import CODE, chapter_map, f, hexagon, inch, push  # noqa: F401
from bhb.figlib import figure, tint


@figure("f3-11-chapter-map",
    size=(5.02, 1.8),
    alt="A path with six stops, left to right. The acyl group and its family, an acyl group with four partner"
    " groups fanning off it. Four derivatives, four small boxes for ester, amide, thioester and anhydride."
    " Add then eliminate, a nucleophile arriving at a carbonyl and a group leaving. The ladder of donors,"
    " a staircase from anhydride down to amide. Cutting with water, a water molecule splitting a bond."
    " Acyl transfer in the cell, a ring and a chain with a small enzyme. The last stop is drawn in the"
    " accent colour.")
def draw_chapter_map(c):
    inch(c)

    def fan(p, color):
        p.text((-0.12, 0), "C", pos="center")
        for y, w1 in ((0.2, "O"), (0.07, "N"), (-0.07, "S"), (-0.2, "O")):
            p.segment((-0.05, y * 0.25), (0.08, y * 0.85), width=0.9)
            p.text((0.15, y), w1, pos="center", color="accent")

    def four(p, color):
        for x, y, col in ((-0.1, 0.1, "accent"), (0.1, 0.1, "dna"), (-0.1, -0.1, "energy"), (0.1, -0.1, "protein")):
            p.rounded_rect(
                x - 0.075, y - 0.075, x + 0.075, y + 0.075, 0.02, fill=tint(col, 0.6), color="ink", width=0.8
            )

    def move(p, color):
        p.circle((0, -0.02), 0.045, fill="ink", color="ink")
        p.arrow((-0.24, -0.16), (-0.06, -0.05), color="accent", width=1.0)
        p.arrow((0.06, 0.02), (0.24, 0.12), color="muted", width=1.0)
        p.segment((0, 0.03), (0, 0.13), width=1.0)
        p.text((0, 0.2), "O", pos="center")

    def stairs(p, color):
        p.polyline(
            [
                (-0.22, 0.15),
                (-0.09, 0.15),
                (-0.09, 0.04),
                (0.03, 0.04),
                (0.03, -0.07),
                (0.14, -0.07),
                (0.14, -0.18),
                (0.24, -0.18),
            ],
            width=1.3,
        )
        p.arrow((-0.02, 0.18), (0.2, 0.0), color="accent", width=1.0)

    def cut(p, color):
        p.label((0, 0.13), f("H2O"), pos="center", color="dna")
        p.segment((-0.22, -0.1), (-0.04, -0.1), width=1.3)
        p.segment((0.04, -0.1), (0.22, -0.1), width=1.3)
        p.arrow((0, 0.05), (0, -0.12), color="dna", width=1.0)

    def hand(p, color):
        hexagon(p, (-0.15, -0.08), 0.085, width=1.0)
        p.circle((-0.15, 0.09), 0.035, fill="accent", color="accent")
        enzyme(p, 0.02, -0.16, 0.24, 0.16, 0.1, -0.05, 0.05)
        push(p, (-0.1, 0.12), (0.07, 0.03), bend=0.06, width=0.9)

    chapter_map(
        c,
        [
            ("The acyl|group and|its family", fan),
            ("Four|derivatives", four),
            ("Add then|eliminate", move),
            ("The ladder|of donors", stairs),
            ("Cutting|with water", cut),
            ("Acyl|transfer in|the cell", hand),
        ],
        width=5.02,
        r=0.33,
    )
