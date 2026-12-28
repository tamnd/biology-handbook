"""F3, Chapter 9, fig:f3-09-chapter-map. The six stops of the chapter, from a double bond made to the double bond in
the cell."""

from _f3_kit import CODE, chapter_map, f, inch  # noqa: F401
from bhb.figlib import figure


@figure("f3-09-chapter-map",
    size=(5.02, 1.8),
    alt="A path with six stops, left to right. Making a double bond, two groups leaving a pair of carbons."
    " Adding across a double bond, a group landing on a double bond. Each other's reverse, two arrows"
    " curving in opposite directions. Water that leaves and returns, a small water molecule above a double"
    " arrow. Which end takes which group, a double bond with a label on each carbon. The double bond in"
    " the cell, a ring and a chain. The last stop is drawn in the accent colour.")
def draw_chapter_map(c):
    inch(c)

    def twin(p, y=-0.06, n=2):
        for s in (-0.025, 0.025) if n == 2 else (0,):
            p.segment((-0.13, y + s), (0.13, y + s), width=1.3)

    def make(p, color):
        twin(p)
        for s in (1, -1):
            p.arrow((0.13 * s, 0.02), (0.17 * s, 0.2), color="accent", width=1.0)

    def land(p, color):
        twin(p)
        p.circle((0, 0.19), 0.045, fill="accent", color="accent")
        p.arrow((0, 0.13), (0, 0.0), color="accent", width=1.0)

    def back(p, color):
        p.spline([(-0.18, 0.04), (0, 0.13), (0.18, 0.04)], arrow="->", width=1.1)
        p.spline([(0.18, -0.04), (0, -0.13), (-0.18, -0.04)], arrow="->", width=1.1, color="accent")

    def water(p, color):
        p.label((0, 0.1), f("H2O"), pos="center", color="accent")
        p.arrow((-0.18, -0.07), (0.18, -0.07), width=1.0)
        p.arrow((0.18, -0.15), (-0.18, -0.15), width=1.0)

    def which(p, color):
        twin(p, -0.08)
        p.text((-0.14, 0.09), "H", pos="center")
        p.text((0.12, 0.09), "OH", pos="center", color="accent")

    def cell(p, color):
        p.circle((-0.08, 0.04), 0.12, color="accent", width=1.2)
        p.polyline([(-0.02 + 0.055 * k, -0.17 + 0.05 * (k % 2)) for k in range(5)], width=1.2)

    chapter_map(
        c,
        [
            ("Making|a double|bond", make),
            ("Adding|across a|double bond", land),
            ("Each|other's|reverse", back),
            ("Water that|leaves and|returns", water),
            ("Which end|takes which|group", which),
            ("The double|bond in|the cell", cell),
        ],
        width=5.05,
        r=0.33,
    )
