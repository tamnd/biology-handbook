"""F3, Chapter 7, fig:f3-07-two-arrows. A full head for a pair of electrons, a fish-hook for one electron."""

from _f3_kit import CODE, ball, dots, fish, inch, lines, push  # noqa: F401
from bhb.figlib import figure


@figure("f3-07-two-arrows", size=(4.75, 2.4),
        alt="Two arrows drawn large, side by side. On the left a curved arrow with a full arrowhead of two barbs,"
            " labelled full head, one pair of electrons, used for most reactions. On the right a curved arrow with"
            " a half arrowhead of one barb, a fish-hook, labelled half head, one electron, used for radicals in"
            " Chapter 14. Below each arrow is a small picture: under the full arrow a bond splits into a lone pair"
            " that goes wholly to one atom; under the fish-hook a bond splits into one electron to each atom.")
def two_arrows(c):
    inch(c)
    for x, top, note in ((1.05, "full head|one pair of electrons", "most reactions"), (3.65, "half head|one electron", "radicals, Chapter 14")):
        lines(c, (x, 1.12), top, pos="center")
        c.text((x, -1.1), note, pos="center", color="muted")
    push(c, (0.6, 0.45), (1.5, 0.45), bend=0.24, width=1.8)
    fish(c, (3.2, 0.45), (4.1, 0.45), bend=0.24, width=1.8)
    for x in (0.52, 3.12):
        c.segment((x - 0.2, -0.2), (x + 0.2, -0.2), width=1.3)
        ball(c, (x - 0.32, -0.2), 0.12, "A")
        ball(c, (x + 0.32, -0.2), 0.12, "B", fill="dna", k=0.75)
        c.arrow((x + 0.55, -0.2), (x + 0.85, -0.2), width=1.0)
        ball(c, (x + 1.05, -0.2), 0.12, "A")
        ball(c, (x + 1.55, -0.2), 0.12, "B", fill="dna", k=0.75)
    push(c, (0.54, -0.16), (0.82, -0.05), bend=0.09)
    dots(c, (1.86, -0.2), 0, "accent")
    c.text((1.32, -0.6), "the pair goes with B", pos="center")
    fish(c, (3.14, -0.16), (3.41, -0.05), bend=0.09)
    fish(c, (3.1, -0.16), (2.83, -0.05), bend=-0.09)
    dots(c, (4.35, -0.2), 0, "accent", single=True)
    dots(c, (4.49, -0.2), 180, "accent", single=True)
    c.text((3.9, -0.6), "one electron for each", pos="center")
