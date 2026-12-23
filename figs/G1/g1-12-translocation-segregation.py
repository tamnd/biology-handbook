"""G1, Chapter 12, fig:translocation-segregation. A reciprocal translocation heterozygote in meiosis. The four
shared chromosomes pair in a cross. Alternate sharing gives balanced sex cells with a whole set each; adjacent
sharing gives unbalanced ones with a duplication and a deletion. The two ways occur about equally, so about half
the offspring fail: half-sterility.
"""

from _g1_12 import CODE, tick, w  # noqa: F401
from bhb.figlib import figure, tint

DARK = tint("ink", 0.45)
LITE = tint("accent", 0.4)
HW = 0.1


def hpiece(c, x0, x1, y, fill, hw=HW):
    c.rounded_rect(x0, y - hw, x1, y + hw, min(hw, 0.08), color="ink", width=0.9, fill=fill)


def vpiece(c, x, y0, y1, fill, hw=HW):
    c.rounded_rect(x - hw, y0, x + hw, y1, min(hw, 0.08), color="ink", width=0.9, fill=fill)


def two_h(c, x0, xm, x1, y, left, right):
    """A horizontal bar split at xm: left stretch filled `left`, right stretch filled `right`."""
    hpiece(c, x0, xm, y, left)
    hpiece(c, xm, x1, y, right)


@figure("g1-12-translocation-segregation", size=(w(1), 3.5), aspect="equal",
        alt="Three parts. On the left, two normal chromosomes drawn as a long bar and a short bar of different"
            " shades, beside the two translocated chromosomes, each a long-short bar that is part one shade and part"
            " the other, showing the swapped pieces. In the middle, the four chromosomes meet in a cross-shaped"
            " figure with the break point at the centre and one arm reaching to each chromosome, labelled cross of"
            " four in meiosis. On the right, two outcomes stacked. The top outcome, labelled alternate, balanced,"
            " shows the two across-the-cross chromosomes going to one pole and the other two to the other pole, each"
            " marked with a tick as a full set. The bottom outcome, labelled adjacent, unbalanced, shows two"
            " neighbours going to one pole, each pole marked with a cross as carrying a duplication and a deletion."
            " A line reads: about half the sex cells are balanced and half are not, so half the offspring fail.")
def translocation_segregation(c):
    # --- left: the four chromosomes
    c.text((1.1, 7.4), "the four chromosomes", pos="above", size="footnotesize", color="mutedtext")
    hpiece(c, 0.4, 1.8, 6.8, DARK)                       # normal long
    hpiece(c, 0.4, 1.1, 6.3, LITE)                       # normal short
    two_h(c, 0.4, 1.4, 1.8, 5.6, DARK, LITE)             # translocated long-short
    two_h(c, 0.4, 0.9, 1.3, 5.1, LITE, DARK)             # translocated short-long

    # --- middle: the cross of four
    cx, cy = 4.2, 6.2
    vpiece(c, cx, cy + 0.15, cy + 1.2, DARK)             # up arm
    vpiece(c, cx, cy - 1.2, cy - 0.15, LITE)             # down arm
    hpiece(c, cx - 1.2, cx - 0.15, cy, LITE)             # left arm
    hpiece(c, cx + 0.15, cx + 1.2, cy, DARK)             # right arm
    c.circle((cx, cy), 0.07, color="ink", width=0.9, fill="white")
    c.text((cx, cy - 1.4), "cross of four in meiosis", pos="below", size="footnotesize")

    # --- right: the two ways of sharing out
    rx = 7.4
    # alternate, balanced
    ay = 7.0
    hpiece(c, rx, rx + 0.9, ay, DARK)
    hpiece(c, rx, rx + 0.6, ay - 0.3, LITE)
    tick(c, rx + 1.15, ay - 0.15, ok=True)
    two_h(c, rx + 1.7, rx + 2.3, rx + 2.6, ay, DARK, LITE)
    two_h(c, rx + 1.7, rx + 2.1, rx + 2.5, ay - 0.3, LITE, DARK)
    tick(c, rx + 2.85, ay - 0.15, ok=True)
    c.text((rx + 1.3, ay + 0.45), "alternate: balanced, a whole set each pole",
           pos="above", size="footnotesize")

    # adjacent, unbalanced
    by = 5.3
    hpiece(c, rx, rx + 0.9, by, DARK)
    two_h(c, rx, rx + 0.6, rx + 1.0, by - 0.3, LITE, DARK)
    tick(c, rx + 1.25, by - 0.15, ok=False)
    hpiece(c, rx + 1.7, rx + 2.3, by, LITE)
    two_h(c, rx + 1.7, rx + 2.4, rx + 2.8, by - 0.3, DARK, LITE)
    tick(c, rx + 3.05, by - 0.15, ok=False)
    c.text((rx + 1.3, by + 0.45), "adjacent: unbalanced, a duplication and a deletion",
           pos="above", size="footnotesize")

    c.text((5.0, 4.0), "about half the sex cells are balanced and half are not,",
           pos="below", size="footnotesize", color="mutedtext")
    c.text((5.0, 3.65), "so about half the offspring fail", pos="below", size="footnotesize", color="mutedtext")
