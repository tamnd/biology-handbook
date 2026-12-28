"""F2, Chapter 11, fig:two-boxes. Four particles in a split box, and the ways they can fall."""

from _f2_11 import CODE, split_box, w
from _f2_kit import lines
from bhb.figlib import figure

PITCH = 0.95


@figure("f2-11-two-boxes", size=(w(0.9), 2.9),
        alt="At the top, a single box split by a dashed line into a left half and a right half, with four small"
            " numbered dots spread two in each half. Below it, a row of five small boxes shows the possible splits:"
            " all four dots on the left; three left and one right; two and two; one left and three right; all four"
            " on the right. Under each box is the number of arrangements that give that split: one, four, six, four,"
            " one. A bracket marks the two end boxes, all on one side, as two arrangements out of sixteen. The"
            " middle, even splits, are marked as the many.")
def two_boxes(c):
    split_box(c, 2 * PITCH, 1.5, 1.4, 0.6, 2, 2, r=0.1, numbers=True)
    c.text((2 * PITCH - 0.78, 1.5), "left", pos="left")
    c.text((2 * PITCH + 0.78, 1.5), "right", pos="right")
    for i, ways in enumerate((1, 4, 6, 4, 1)):
        x = i * PITCH
        split_box(c, x, 0.2, 0.8, 0.46, 4 - i, i)
        c.text((x, -0.07), str(ways), pos="below", color="accent" if i in (0, 4) else "ink")
    c.brace((PITCH - 0.42, 0.5), (3 * PITCH + 0.42, 0.5))
    c.text((2 * PITCH, 0.62), "shared out: 14 of 16 arrangements, the many", pos="above")
    c.path([(0, -0.3), (0, -0.42), (4 * PITCH, -0.42), (4 * PITCH, -0.3)], color="accent", width=0.9)
    c.text((2 * PITCH, -0.45), "all on one side: 2 of 16 arrangements", pos="below", color="accent")
