"""G1, Chapter 12, fig:deletion-pseudodominance. Pseudodominance from a deletion. In a normal heterozygote the
dominant A masks the recessive a. A deletion that removes the piece carrying A leaves only a, so the recessive
trait shows. When the two chromosomes pair in meiosis the normal one loops out opposite the missing piece.
"""

from _g1_12 import CODE, looped, w  # noqa: F401
from bhb.figlib import figure


HW = 0.11


def vchrom(c, x, y0, y1):
    """A vertical chromosome from y0 up to y1, centred on x."""
    c.rounded_rect(x - HW, y0, x + HW, y1, HW, color="ink", width=1.0, fill="white")


def gene(c, x, y, filled, letter, side="left"):
    """The marked place on a chromosome: a filled dot for A, an open one for a, with its letter beside the bar."""
    c.circle((x, y), 0.075, color="ink", width=1.0, fill="ink" if filled else "white")
    c.text((x + (0.17 if side == "right" else -0.17), y), letter, pos=side, size="footnotesize", math=True)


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
    # top row: the normal heterozygote
    ty = 5.0
    vchrom(c, 1.0, ty - 0.8, ty + 0.8)
    gene(c, 1.0, ty + 0.2, True, "A")
    vchrom(c, 1.6, ty - 0.8, ty + 0.8)
    gene(c, 1.6, ty + 0.2, False, "a", side="right")
    c.text((2.35, ty + 0.4), "shows the", pos="right", size="footnotesize", color="mutedtext")
    c.text((2.35, ty), "dominant A trait", pos="right", size="footnotesize", color="mutedtext")

    # the deletion
    c.arrow((1.3, ty - 1.0), (1.3, 2.75), color="ink", width=1.0)
    c.text((1.55, 3.55), "a deletion", pos="right", size="footnotesize")
    c.text((1.55, 3.17), "removes A", pos="right", size="footnotesize")

    # bottom row: the deletion heterozygote
    by = 1.75
    vchrom(c, 1.0, by - 0.8, by + 0.05)
    vchrom(c, 1.0, by + 0.35, by + 0.8)
    vchrom(c, 1.6, by - 0.8, by + 0.8)
    gene(c, 1.6, by + 0.2, False, "a", side="right")
    c.text((2.35, by + 0.4), "shows the recessive", pos="right", size="footnotesize", color="mutedtext")
    c.text((2.35, by), "a trait: pseudodominance", pos="right", size="footnotesize", color="mutedtext")

    # right: the two chromosomes of the bottom row pair in meiosis; the normal one loops out over the gap
    x, y = 8.6, 3.35
    looped(c, x - 1.35, x - 0.13, x + 0.13, x + 1.35, y, 0.11, r=0.42)
    c.circle((x, y + 1.47 * 0.42 + 0.25), 0.075, color="ink", width=1.0, fill="white")
    c.text((x, y + 1.18), "a", pos="above", size="footnotesize", math=True)
    for x0, x1 in ((x - 1.46, x - 0.14), (x + 0.14, x + 1.46)):
        c.rounded_rect(x0, y - 0.42, x1, y - 0.2, HW, color="ink", width=1.0, fill="white")
    c.text((x + 0.65, y + 0.62), "deletion", pos="right", size="footnotesize")
    c.text((x + 0.65, y + 0.28), "loop", pos="right", size="footnotesize")
    c.text((x, y - 0.6), "pairing in meiosis", pos="below", size="footnotesize", color="mutedtext")
