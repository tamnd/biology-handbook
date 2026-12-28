"""G1, Chapter 12, fig:translocation-segregation. A reciprocal translocation heterozygote in meiosis. The four
shared chromosomes pair in a cross. Alternate sharing gives balanced sex cells with a whole set each; adjacent
sharing gives unbalanced ones with a duplication and a deletion. The two ways occur about equally, so about half
the offspring fail: half-sterility.
"""

from _g1_12 import CODE, cross_of_four, tick, w  # noqa: F401
from bhb.figlib import figure, tint

DARK = tint("ink", 0.45)
LITE = tint("accent", 0.4)
HW = 0.1


def hpiece(c, x0, x1, y, fill, hw=HW):
    c.rounded_rect(x0, y - hw, x1, y + hw, min(hw, 0.08), color="ink", width=0.9, fill=fill)


def two_h(c, x0, xm, x1, y, left, right):
    """A horizontal bar split at xm: left stretch filled `left`, right stretch filled `right`."""
    hpiece(c, x0, xm, y, left)
    hpiece(c, xm, x1, y, right)


@figure("g1-12-translocation-segregation", size=(w(1), 3.5), aspect="equal",
        alt="Three parts. On the left, two normal chromosomes drawn as a long bar and a short bar of different"
            " shades, beside the two translocated chromosomes, each a long-short bar that is part one shade and"
            " part the other, showing the swapped pieces. In the middle, the four chromosomes meet in a"
            " cross-shaped figure with the break point at the centre, each bent there so that it lies along two"
            " arms, labelled cross of four in meiosis. On the right, two outcomes stacked. The top outcome,"
            " labelled alternate, balanced, shows the two across-the-cross chromosomes going to one pole and the"
            " other two to the other pole, each marked with a tick as a full set. The bottom outcome, labelled"
            " adjacent, unbalanced, shows two neighbours going to one pole, each pole marked with a cross as"
            " carrying a duplication and a deletion. A line reads: about half the sex cells are balanced and"
            " half are not, so about half the offspring fail.")
def translocation_segregation(c):
    # --- left: the four chromosomes; the dark ones break at 1.0 of 1.5, the light ones at 0.5 of 1.0
    c.text((0.4, 7.35), "the four", pos="right", size="footnotesize", color="mutedtext")
    c.text((0.4, 6.97), "chromosomes", pos="right", size="footnotesize", color="mutedtext")
    hpiece(c, 0.4, 1.9, 6.45, DARK)                       # normal long
    hpiece(c, 0.4, 1.4, 6.05, LITE)                       # normal short
    two_h(c, 0.4, 1.4, 1.9, 5.45, DARK, LITE)             # translocated: long piece of the dark, end of the light
    two_h(c, 0.4, 0.9, 1.4, 5.05, LITE, DARK)             # translocated: piece of the light, end of the dark

    # --- middle: the cross of four, the arms as long as the pieces
    cx, cy = 3.95, 5.8
    cross_of_four(c, cx, cy, (1.5, 0.75, 0.75, 0.75), HW, 0.125, DARK, LITE)
    c.text((cx, 4.75), "cross of four", pos="below", size="footnotesize")
    c.text((cx, 4.37), "in meiosis", pos="below", size="footnotesize")

    # --- right: the two ways of sharing out
    rx, second = 6.1, 2.9
    # alternate, balanced
    ay = 6.45
    c.text((rx, ay + 0.9), "alternate: balanced,", pos="right", size="footnotesize")
    c.text((rx, ay + 0.52), "a whole set each pole", pos="right", size="footnotesize")
    hpiece(c, rx, rx + 1.5, ay, DARK)
    hpiece(c, rx, rx + 1.0, ay - 0.35, LITE)
    tick(c, rx + 1.9, ay - 0.17, ok=True, s=0.14)
    two_h(c, rx + second, rx + second + 1.0, rx + second + 1.5, ay, DARK, LITE)
    two_h(c, rx + second, rx + second + 0.5, rx + second + 1.0, ay - 0.35, LITE, DARK)
    tick(c, rx + second + 1.9, ay - 0.17, ok=True, s=0.14)

    # adjacent, unbalanced
    by = 4.45
    c.text((rx, by + 0.9), "adjacent: unbalanced,", pos="right", size="footnotesize")
    c.text((rx, by + 0.52), "a duplication and a deletion", pos="right", size="footnotesize")
    hpiece(c, rx, rx + 1.5, by, DARK)
    two_h(c, rx, rx + 0.5, rx + 1.0, by - 0.35, LITE, DARK)
    tick(c, rx + 1.9, by - 0.17, ok=False, s=0.12)
    hpiece(c, rx + second, rx + second + 1.0, by, LITE)
    two_h(c, rx + second, rx + second + 1.0, rx + second + 1.5, by - 0.35, DARK, LITE)
    tick(c, rx + second + 1.9, by - 0.17, ok=False, s=0.12)

    c.segment((2.35, 3.9), (2.35, 7.6), color="light", width=0.8)
    c.segment((5.6, 3.9), (5.6, 7.6), color="light", width=0.8)
    c.text((5.6, 3.5), "about half the sex cells are balanced and half are not,",
           pos="below", size="footnotesize", color="mutedtext")
    c.text((5.6, 3.08), "so about half the offspring fail", pos="below", size="footnotesize", color="mutedtext")
