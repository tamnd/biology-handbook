"""F3, Chapter 1, fig:f3-01-chains-rings. The three frames that carbon makes: a chain, a branched chain and a ring."""

from _f3_01 import COS30, zigzag
from _f3_kit import CODE, hexagon, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-01-chains-rings",
    size=(5.29, 1.6),
    alt="Three skeletal drawings of carbon frames in a row. On the left, a straight chain: a zigzag of six"
    " line segments, labelled a straight chain, hexane. In the middle, a branched chain: a shorter zigzag"
    " with one extra line going up from a middle corner, labelled a branched chain. On the right, a ring:"
    " six line segments joined end to end into a hexagon, labelled a ring, cyclohexane. Under all three, a"
    " note says each corner and each free end is a carbon atom, and the hydrogen atoms are not drawn.")
def chains_rings(c):
    inch(c)
    r = 0.3
    zigzag(c, (0, 0), 6, r)
    zigzag(c, (2.25, 0), 5, r)
    c.segment((2.25 + 1 * r * COS30, r / 2), (2.25 + 1 * r * COS30, 1.5 * r), width=1.2)
    hexagon(c, (4.45, 0.0), r, width=1.2)
    for x, words in (
        (2.5 * r * COS30, "a straight chain,|hexane"),
        (2.25 + 2 * r * COS30, "a branched|chain"),
        (4.45, "a ring,|cyclohexane"),
    ):
        lines(c, (x, -0.42), words, pos="below", gap=0)
    lines(
        c,
        (2.45, -0.88),
        "Each corner and each free end is a carbon atom. The hydrogen atoms are not drawn.",
        pos="below",
        gap=0,
        color="muted",
    )
