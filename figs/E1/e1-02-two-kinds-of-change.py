"""E1, Chapter 2, fig:e1-02-two-kinds-of-change. A change of each body against a change of the shares. A drawing of two
ideas, not of measured animals."""

from _e1_02 import CODE, giraffe, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("e1-02-two-kinds-of-change", size=(w(1), 3.5), aspect="equal",
        alt="Two rows of drawn giraffes, each row with three generations of four animals. In the top row, labelled each"
            " body changes, all four animals of a generation have the same neck, and all necks are longer in the second"
            " generation and longer again in the third. In the bottom row, labelled the shares change, the first"
            " generation has one long-necked animal, drawn in red, and three short-necked ones, the second has two"
            " long-necked animals, and the third has three. The neck lengths of the two forms stay the same.")
def two_kinds(c):
    c.view(0, 15.87, 0, 10.5)
    grey = tint("ink", 0.75)
    xs = (0.75, 6.05, 11.35)
    for g, x0 in enumerate(xs):
        for k in range(4):
            giraffe(c, x0 + 1.12 * k, 6.35, 0.9, neck=(0.55, 1.05, 1.55)[g], fill=grey)
            long = k < g + 1
            giraffe(c, x0 + 1.12 * k, 1.35, 0.9, neck=1.55 if long else 0.55, fill="accent" if long else grey)
        c.text((x0 + 1.7, 0.55), f"generation {g + 1}", pos="center", size="footnotesize")
        if g < 2:
            for y in (7.0, 2.0):
                c.arrow((x0 + 4.2, y), (x0 + 4.75, y), color="muted", width=1.1)
    c.text((0.2, 10.0), "each body changes", pos="right", size="footnotesize", color="ink")
    c.text((0.2, 5.0), "the shares change", pos="right", size="footnotesize", color="ink")
    c.segment((0.2, 5.65), (15.6, 5.65), color="light", width=0.9)
