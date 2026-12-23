"""F2, Chapter 11, fig:two-boxes. Four particles in a split box, and the ways they can fall."""

from _f2_11 import CODE, w  # noqa: F401
from bhb.figlib import figure

# the five splits of four particles: dots on the left of each small box
SPLITS = [(4, "1"), (3, "4"), (2, "6"), (1, "4"), (0, "1")]


def small_box(c, x, y, s, nleft, ntotal=4):
    c.rounded_rect(x, y, x + s, y + s, 0.03, color="ink", width=0.7, fill="white")
    c.segment((x + s / 2, y), (x + s / 2, y + s), color="muted", width=0.5, dash="dashed")
    left_slots = [(0.2, 0.72), (0.38, 0.72), (0.2, 0.3), (0.38, 0.3)]
    right_slots = [(0.62, 0.72), (0.8, 0.72), (0.62, 0.3), (0.8, 0.3)]
    for k in range(nleft):
        fx, fy = left_slots[k]
        c.point((x + fx * s, y + fy * s), color="ink", r=1.6)
    for k in range(ntotal - nleft):
        fx, fy = right_slots[k]
        c.point((x + fx * s, y + fy * s), color="ink", r=1.6)


@figure("f2-11-two-boxes", size=(w(0.9), 3.3), aspect="auto",
        alt="At the top, a single box split by a dashed line into a left half and a right half, with four small"
            " numbered dots spread two in each half. Below it, a row of five small boxes shows the possible splits:"
            " all four dots on the left; three left and one right; two and two; one left and three right; all four"
            " on the right. Under each box is the number of arrangements that give that split: one, four, six, four,"
            " one. A bracket marks the two end boxes, all on one side, as two arrangements out of sixteen. The"
            " middle, even splits, are marked as the many.")
def two_boxes(c):
    # top: the split box with two and two
    bx, by, bs = 4.0, 2.35, 1.0
    c.rounded_rect(bx, by, bx + bs, by + bs, 0.04, color="ink", width=0.9, fill="light")
    c.segment((bx + bs / 2, by), (bx + bs / 2, by + bs), color="muted", width=0.7, dash="dashed")
    for fx, fy in [(0.28, 0.65), (0.28, 0.32), (0.72, 0.65), (0.72, 0.32)]:
        c.point((bx + fx * bs, by + fy * bs), color="ink", r=2.0)
    c.text((bx + bs / 2, by + bs + 0.2), "four particles in a split box", pos="center",
           size="footnotesize", color="ink")
    c.text((bx - 0.15, by + bs / 2), "left", pos="left", size="footnotesize", color="mutedtext")
    c.text((bx + bs + 0.15, by + bs / 2), "right", pos="right", size="footnotesize", color="mutedtext")
    # row of five splits
    s = 0.9
    x0 = 1.15
    gap = 1.5
    ys = 0.85
    for i, (nleft, count) in enumerate(SPLITS):
        x = x0 + i * gap
        small_box(c, x, ys, s, nleft)
        c.text((x + s / 2, ys - 0.22), count, pos="center", size="footnotesize", color="ink")
    c.text((x0 + 2 * gap + s / 2, ys - 0.55), "arrangements per split", pos="center",
           size="footnotesize", color="mutedtext")
    # brackets on the ends: all on one side
    c.text((x0 + s / 2, ys + s + 0.18), "all left", pos="center", size="footnotesize", color="accent")
    c.text((x0 + 4 * gap + s / 2, ys + s + 0.18), "all right", pos="center", size="footnotesize", color="accent")
    c.text((x0 + 2 * gap + s / 2, ys + s + 0.18), "even splits: the many", pos="center",
           size="footnotesize", color="mutedtext")
