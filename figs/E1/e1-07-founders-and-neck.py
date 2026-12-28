"""E1, Chapter 7, fig:e1-07-founders-and-neck. A founder effect on three islands and a bottleneck, with made-up
beads."""

from _e1_07 import CODE, DOTTED, FULL, HOLLOW, STRIPED, bead, crowd, sheet, w, words  # noqa: F401
from bhb.figlib import figure, tint

SIZE = (w(1), 3.6)
OLD = {FULL: 0.4, HOLLOW: 0.3, STRIPED: 0.2, DOTTED: 0.1}


def group(c, x, y, kinds, r=0.075):
    for k, kind in enumerate(kinds):
        bead(c, x + (k % 2 - 0.5) * 2.3 * r, y + (0.5 - k // 2) * 2.3 * r, r, kind)


@figure("e1-07-founders-and-neck", size=SIZE, aspect="equal",
        alt="Two rows of drawings. The upper row, marked founders: a large circle with many beads of four fillings,"
            " three arrows to three small groups of four beads each, and beside them three larger circles full of beads."
            " The first island has mostly filled beads, the second mostly striped and hollow ones, the third hollow and"
            " filled ones. The lower row, marked bottleneck: a large circle with many beads of four fillings, an arrow"
            " to a narrow neck with four beads of two fillings, and an arrow to a large circle full of beads of these"
            " two fillings only.")
def founders_and_neck(c):
    wid, hei = sheet(c, *SIZE)
    words(c, 0.02, hei - 0.1, "founders", pos="right")
    crowd(c, 0.72, 2.42, 0.62, OLD, seed=3)
    for y, kinds, share, s in ((3.12, (FULL, STRIPED, FULL, FULL), {FULL: 0.74, STRIPED: 0.26}, 1),
                               (2.42, (STRIPED, HOLLOW, FULL, STRIPED), {STRIPED: 0.5, HOLLOW: 0.27, FULL: 0.23}, 2),
                               (1.72, (HOLLOW, FULL, FULL, HOLLOW), {HOLLOW: 0.5, FULL: 0.5}, 5)):
        dy = y - 2.42
        c.arrow((1.45, 2.42 + 0.35 * dy), (2.4, y - 0.08 * dy), color="ink", width=1.0)
        group(c, 2.68, y, kinds)
        c.arrow((2.98, y), (3.75, y), color="ink", width=1.0)
        crowd(c, 4.22, y, 0.33, share, r=0.05, seed=s)
    c.segment((0.02, 1.32), (wid, 1.32), color="light", width=0.8)
    words(c, 0.02, 1.2, "bottleneck", pos="right")
    crowd(c, 0.72 + 0.35, 0.56, 0.54, OLD, seed=4)
    x = 2.68
    for s in (-1, 1):
        c.path([(x - 0.62, 0.56 + 0.48 * s), (x - 0.3, 0.56 + 0.22 * s), (x + 0.3, 0.56 + 0.22 * s),
                (x + 0.62, 0.56 + 0.48 * s)], color="ink", width=1.3)
    c.arrow((1.7, 0.56), (2.34, 0.56), color="ink", width=1.0)
    group(c, x, 0.56, (FULL, DOTTED, FULL, FULL))
    c.arrow((3.02, 0.56), (3.55, 0.56), color="ink", width=1.0)
    crowd(c, 4.22, 0.56, 0.54, {FULL: 0.72, DOTTED: 0.28}, seed=6)
