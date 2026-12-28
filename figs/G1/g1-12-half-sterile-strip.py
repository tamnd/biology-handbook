"""G1, Chapter 12, fig:g1-12-half-sterile-strip (04-pieces-swapped.md). Why a reciprocal translocation is
half-sterile, in three steps: the four shared chromosomes meet in a cross of four, alternate sharing sends
across-the-cross chromosomes to one pole and gives balanced sex cells, and adjacent sharing sends neighbours to one
pole and gives unbalanced ones. The panels match mech:g1-12-half-sterile. Our own drawing, not to scale."""

from bhb.figlib import figure, tint

from _g1_12 import tick


CODE = "G1"

PANELS = 3           # one panel for each step of mech:g1-12-half-sterile

NORMAL = "ink"
TRANS = "accent"


def pole(c, x, chroms, ok):
    """A pole: two short bars stacked at column x, with a tick (balanced) or cross (unbalanced) below them."""
    for i, colour in enumerate(chroms):
        y = 3.6 - 0.8 * i
        c.segment((x - 0.9, y), (x + 0.9, y), color=colour, width=2.6)
    tick(c, x, 1.6, ok=ok, s=0.3)


@figure("g1-12-half-sterile-strip", size=(5.29, 2.1), panels=3, cols=3,
        alt="Three panels. Panel 1: four chromosomes meet in a cross-shaped figure, each bent at the centre so"
            " that it lies along two arms, the two normal ones dark and the two translocated ones red, labelled"
            " cross of four. Panel 2: labelled alternate, two across-the-cross chromosomes drawn going to a left"
            " pole and the other two to a right pole, each pole marked with a tick as a whole balanced set."
            " Panel 3: labelled adjacent, two neighbour chromosomes going to the left pole and the other two to"
            " the right pole, each pole marked with a cross as an unbalanced set carrying a duplication and a"
            " deletion.")
def half_sterile_strip(p1, p2, p3):
    # panel 1: the four chromosomes meet in a cross of four, each bent at the break point: the two normal ones (dark)
    # across the cross from each other, the two translocated ones (red) across the other way
    cx, cy, g = 5.0, 3.0, 0.22
    for sx, sy, colour in ((1, 1, NORMAL), (-1, -1, NORMAL), (-1, 1, TRANS), (1, -1, TRANS)):
        p1.path([(cx + sx * g, cy + sy * 2.0), (cx + sx * g, cy + sy * g), (cx + sx * 2.3, cy + sy * g)],
                color=colour, width=2.2)
    p1.caption = "cross of four"
    # panel 2: alternate sharing -> each pole a whole set, balanced
    pole(p2, 2.6, (NORMAL, NORMAL), ok=True)
    pole(p2, 7.4, (TRANS, TRANS), ok=True)
    p2.label((5.0, 0.9), "alternate", pos="below", color="ink", math=False)
    p2.caption = "balanced sets"
    # panel 3: adjacent sharing -> each pole one normal + one translocated, unbalanced
    pole(p3, 2.6, (NORMAL, TRANS), ok=False)
    pole(p3, 7.4, (NORMAL, TRANS), ok=False)
    p3.label((5.0, 0.9), "adjacent", pos="below", color="ink", math=False)
    p3.caption = "unbalanced sets"
