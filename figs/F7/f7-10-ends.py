"""F7, Chapter 10, fig:f7-10-ends. Pieces that fit by cut ends and by overlaps, in letters."""

from _f7_10 import BLUE, CODE, ORANGE, card, gene, inch, lines, say  # noqa: F401
from bhb.figlib import figure, tint

PAIR = dict(zip("ACGT", "TGCA", strict=True))
P = 0.128  # inches from letter to letter


def strand(c, x, y, word, color="ink", up=True, back=None):
    """Letters in a row on a bar of colour; the first one stands at x."""
    if not word:
        return
    n = len(word)
    c.polygon([(x - P / 2, y - 0.08), (x + (n - 0.5) * P, y - 0.08), (x + (n - 0.5) * P, y + 0.08), (x - P / 2, y + 0.08)], fill=back or tint(color, 0.82), color=None)
    c.segment((x - P / 2, y + (0.08 if up else -0.08)), (x + (n - 0.5) * P, y + (0.08 if up else -0.08)), color=color, width=1.2)
    for k, ch in enumerate(word):
        if ch != " ":
            c.label((x + k * P, y), rf"\mathsf{{{ch}}}", pos="center", tick=True)


def other(word):
    return "".join(PAIR[ch] for ch in word)


def duplex(c, x, y, top, low, color, start_low=0):
    """Two strands; low is given as the letters that stand under the top one, from the place start_low."""
    strand(c, x, y + 0.08, top, color)
    strand(c, x + start_low * P, y - 0.08, low, color, up=False)


@figure(
    "f7-10-ends",
    size=(5.29, 3.55),
    panels=2,
    alt=(
        "Two panels. a, cut ends: a grey piece of double DNA ends in the loose letters TTAA of its lower strand, and a blue piece starts with the loose letters AATT of its upper strand. "
        "Pushed together, the loose letters pair and the gap is closed. Below, a ring line with a blue arrow to the right and one with a blue arrow to the left: with the same end on both sides, both ways fit. "
        "b, overlaps: a grey piece ends with the letters GCTTAC, marked in orange, and a blue piece starts with the same letters. One strand is taken back at each end, and the loose letters of the two pieces pair. "
        "Below, a line with one blue arrow to the right: with a different overlap on each side, one way fits."
    ))
def ends(a, b):
    a.caption, b.caption = "cut ends", "overlaps"
    for c in (a, b):
        inch(c, 2.55, 3.1)
        c.text((0.03, 3.0), r"\strut two pieces", pos="right", gap=0)
        c.text((0.03, 0.62), r"\strut what fits", pos="right", gap=0)
    # a: EcoRI ends
    a.text((0.03, 1.78), r"\strut joined", pos="right", gap=0)
    left, right = "CATG", "AATTCTGA"
    duplex(a, 0.2, 2.6, left, other(left + "AATT"), "muted")
    duplex(a, 1.42, 2.6, right, other(right[4:]), BLUE, start_low=4)
    duplex(a, 0.42, 1.4, left, other(left + "AATT"), "muted")
    duplex(a, 0.42 + 4 * P + 0.012, 1.4, right, other(right[4:]), BLUE, start_low=4)
    for y, d in ((0.36, 1), (0.12, -1)):
        a.segment((0.3, y), (2.25, y), color="muted", width=2.4)
        m = 1.275
        a.polygon([(m - d * 0.45, y + 0.06), (m + d * 0.28, y + 0.06), (m + d * 0.28, y + 0.12), (m + d * 0.47, y), (m + d * 0.28, y - 0.12), (m + d * 0.28, y - 0.06), (m - d * 0.45, y - 0.06)], fill=tint(BLUE, 0.45), color=BLUE, width=1.0)
    # b: overlaps
    b.text((0.03, 2.2), r"\strut one strand taken back", pos="right", gap=0)
    b.text((0.03, 1.36), r"\strut joined", pos="right", gap=0)
    lap = "GCTTAC"
    one, two = "TG", "CC"

    def marked(c, x, y, word, lo, hi, color, up):
        """A strand with the letters from lo to hi in orange."""
        for k0, k1, col in ((0, lo, color), (lo, hi, ORANGE), (hi, len(word), color)):
            strand(c, x + k0 * P, y, word[k0:k1], col, up)

    y = 2.7
    marked(b, 0.1, y + 0.08, one + lap, 2, 8, "muted", True)
    marked(b, 0.1, y - 0.08, other(one + lap), 2, 8, "muted", False)
    marked(b, 1.42, y + 0.08, lap + two, 0, 6, BLUE, True)
    marked(b, 1.42, y - 0.08, other(lap + two), 0, 6, BLUE, False)
    y = 1.86
    # an enzyme eats from the front end (5') of a strand, so the back ends (3') stay long
    marked(b, 0.1, y + 0.08, one + lap, 2, 8, "muted", True)
    strand(b, 0.1, y - 0.08, other(one), "muted", False)
    strand(b, 1.42 + 6 * P, y + 0.08, two, BLUE, True)
    marked(b, 1.42, y - 0.08, other(lap + two), 0, 6, BLUE, False)
    y, x = 1.02, 0.66
    marked(b, x, y + 0.08, one + lap, 2, 8, "muted", True)
    strand(b, x, y - 0.08, other(one), "muted", False)
    strand(b, x + 8 * P, y + 0.08, two, BLUE, True)
    marked(b, x + 2 * P, y - 0.08, other(lap + two), 0, 6, BLUE, False)
    y, m = 0.3, 1.275
    b.segment((0.3, y), (2.25, y), color="muted", width=2.4)
    b.polygon([(m - 0.45, y + 0.06), (m + 0.28, y + 0.06), (m + 0.28, y + 0.12), (m + 0.47, y), (m + 0.28, y - 0.12), (m + 0.28, y - 0.06), (m - 0.45, y - 0.06)], fill=tint(BLUE, 0.45), color=BLUE, width=1.0)
