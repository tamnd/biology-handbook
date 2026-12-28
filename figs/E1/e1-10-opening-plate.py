"""E1, Chapter 10, fig:e1-10-opening-plate (index.md). A mother without a mate beside a pair, with their young. Our
own drawing."""

from _e1_10 import CODE, lizard, sheet, w, words  # noqa: F401
from bhb.figlib import figure

YOUNG = [("two middle", "daughter"), ("spots one", "son"), ("front rear", "daughter"), ("back head", "son")]


def family(c, stem, xs, y0, y1):
    """The lines from the parents down to the young."""
    mid = (y0 + y1) / 2
    c.segment((stem, y0), (stem, mid), color="muted", width=0.9)
    c.segment((xs[0], mid), (xs[-1], mid), color="muted", width=0.9)
    for x in xs:
        c.segment((x, mid), (x, y1), color="muted", width=0.9)


@figure("e1-10-opening-plate", size=(w(1), 7.3 / 2.54), aspect="equal",
        alt="Two drawings side by side, seen from above. On the left, one large striped lizard with the word "
            "mother, and below it four small lizards that all carry the same stripes; the words below say all "
            "daughters. On the right, two large lizards, one with stripes and one with spots, with the words "
            "mother and father; below them four small lizards with four different mixtures of stripes and spots, "
            "two of them marked as sons.")
def opening_plate(c):
    sheet(c, 13.4, 7.3)
    left, right = [0.95, 2.4, 3.85, 5.3], [8.1, 9.55, 11.0, 12.45]
    lizard(c, 3.125, 5.55, 1.45, "stripes", width=0.9)
    words(c, 2.35, 6.75, "mother", pos="left")
    family(c, 3.125, left, 3.55, 2.95)
    for x in left:
        lizard(c, x, 1.75, 0.95, "stripes")
    words(c, 3.125, 0.25, "all daughters")
    c.segment((6.7, 0.3), (6.7, 7.0), color="light", width=0.9)
    lizard(c, 9.0, 5.55, 1.45, "stripes", width=0.9)
    lizard(c, 11.55, 5.55, 1.45, "spots", width=0.9)
    words(c, 8.25, 6.75, "mother", pos="left")
    words(c, 12.2, 6.75, "father", pos="right")
    c.segment((9.4, 6.05), (11.15, 6.05), color="muted", width=0.9)
    c.segment((10.275, 6.05), (10.275, 3.5), color="muted", width=0.9)
    family(c, 10.275, right, 3.55, 2.95)
    for x, (skin, name) in zip(right, YOUNG):
        lizard(c, x, 1.75, 0.95, skin)
        words(c, x, 0.25, name)
