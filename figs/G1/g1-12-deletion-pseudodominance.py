"""G1, Chapter 12, fig:deletion-pseudodominance. Pseudodominance from a deletion. In a normal heterozygote the
dominant A masks the recessive a. A deletion that removes the piece carrying A leaves only a, so the recessive
trait shows. When the two chromosomes pair in meiosis the normal one loops out opposite the missing piece.
"""

from _g1_12 import CODE, w  # noqa: F401
from bhb.figlib import figure

HW = 0.1


def vchrom(c, x, y, top, bot, colour="ink"):
    """A vertical chromosome from y+bot to y+top, centred on x."""
    c.rounded_rect(x - HW, y + bot, x + HW, y + top, HW, color=colour, width=1.0, fill="white")


def gapped(c, x, y, top, bot, gy, colour="ink"):
    """A vertical chromosome with a gap (a missing segment) centred at height gy."""
    vchrom(c, x, y, top, gy + 0.14, colour=colour)
    vchrom(c, x, y, gy - 0.14, bot, colour=colour)


def dot(c, x, y, filled, letter):
    c.circle((x, y), 0.07, color="ink", width=0.9, fill="ink" if filled else "white")
    c.text((x + 0.26, y), letter, pos="right", size="footnotesize",
           color="ink")


@figure("g1-12-deletion-pseudodominance", size=(w(1), 3.6), aspect="equal",
        alt="Two rows. The top row shows a normal heterozygote: two chromosomes side by side, one carrying a filled"
            " dot labelled A at a marked place and one carrying an open dot labelled a at the same place, with the"
            " note shows the dominant A trait. The bottom row shows a deletion heterozygote: the chromosome that"
            " carried A has a gap where that place should be, drawn as a missing segment, while the other chromosome"
            " still carries the open dot a; the note reads shows the recessive a trait, pseudodominance. An arrow"
            " from the top row to the bottom row is labelled a deletion removes A. To the right, the two chromosomes"
            " of the bottom row are shown pairing in meiosis, with the normal one buckling out into a small loop"
            " opposite the gap, labelled deletion loop.")
def deletion_pseudodominance(c):
    # top row: normal heterozygote
    ty = 5.0
    vchrom(c, 1.0, ty, 0.8, -0.8)
    dot(c, 1.0, ty + 0.2, True, "A")
    vchrom(c, 1.8, ty, 0.8, -0.8)
    dot(c, 1.8, ty + 0.2, False, "a")
    c.text((3.1, ty + 0.1), "shows the", pos="right", size="footnotesize", color="mutedtext")
    c.text((3.1, ty - 0.25), "dominant A trait", pos="right", size="footnotesize", color="mutedtext")

    # arrow down
    c.arrow((1.4, ty - 1.1), (1.4, 3.1), color="ink", width=1.0)
    c.text((1.75, 3.5), "a deletion", pos="right", size="footnotesize")
    c.text((1.75, 3.15), "removes A", pos="right", size="footnotesize")

    # bottom row: deletion heterozygote
    by = 1.6
    gapped(c, 1.0, by, 0.8, -0.8, by + 0.2)
    c.text((1.0, by + 0.2), "", pos="center", size="footnotesize")
    vchrom(c, 1.8, by, 0.8, -0.8)
    dot(c, 1.8, by + 0.2, False, "a")
    c.text((3.1, by + 0.1), "shows the recessive", pos="right", size="footnotesize", color="mutedtext")
    c.text((3.1, by - 0.25), "a trait: pseudodominance", pos="right", size="footnotesize", color="mutedtext")

    # right: the pair in meiosis, with a deletion loop
    px = 8.3
    vchrom(c, px + 0.25, 3.0, 1.2, -1.2)          # normal chromosome
    dot(c, px + 0.25, 3.0 + 0.3, False, "a")
    gapped(c, px - 0.25, 3.0, 1.2, -1.2, 3.0 + 0.3)  # deleted chromosome
    # the loop: the normal chromosome bulges out opposite the gap
    c.spline([(px + 0.33, 3.0 + 0.44), (px + 0.72, 3.0 + 0.3), (px + 0.72, 3.0 + 0.16),
              (px + 0.33, 3.0 + 0.04)], color="ink", width=1.0)
    c.text((px + 0.95, 3.0 + 0.3), "deletion", pos="right", size="footnotesize")
    c.text((px + 0.95, 3.0 - 0.02), "loop", pos="right", size="footnotesize")
    c.text((px, 1.5), "pairing in meiosis", pos="below", size="footnotesize", color="mutedtext")
