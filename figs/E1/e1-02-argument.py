"""E1, Chapter 2, fig:e1-02-argument. The three premises and the conclusion, and where the struggle for existence
stands."""

from _e1_02 import CODE, box, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("e1-02-argument", size=(w(1), 3.1), aspect="equal",
        alt="A diagram of the argument. On the left, two boxes, more young than can live and limits of food and room,"
            " lead by arrows to a box named struggle for existence. This box and a box that says the trait changes the"
            " chance lead to the third premise, unequal success. Three boxes in a column carry the premises: 1 variation,"
            " 2 inheritance, 3 unequal success. Three arrows run from them to one red box on the right: the share of the"
            " form that leaves more young rises.")
def argument(c):
    c.view(0, 15.87, 0, 9.3)
    s = 0.52
    xp, wp = 9.6, 3.1
    ys = (7.9, 5.6, 3.3)
    for y, lines in zip(ys, (["1 variation"], ["2 inheritance"], ["3 unequal", "success"])):
        box(c, xp, y, wp, 1.35, lines, s, color="ink", width=1.2)
    box(c, 14.0, 5.6, 3.3, 3.0, ["the share of the", "form that leaves", "more young", "rises"], s, color="accent",
        fill=tint("accent", 0.85), width=1.4)
    c.arrow((xp + wp / 2, 7.7), (12.3, 6.7), color="accent", width=1.4)
    c.arrow((xp + wp / 2, 5.6), (12.3, 5.6), color="accent", width=1.4)
    c.arrow((xp + wp / 2, 3.5), (12.3, 4.5), color="accent", width=1.4)
    box(c, 1.75, 5.0, 3.2, 1.3, ["more young", "than can live"], s)
    box(c, 1.75, 2.6, 3.2, 1.3, ["limits of food", "and room"], s)
    box(c, 5.75, 3.8, 2.7, 1.3, ["struggle for", "existence"], s)
    c.arrow((3.38, 4.75), (4.37, 4.15), color="muted", width=1.1)
    c.arrow((3.38, 2.85), (4.37, 3.45), color="muted", width=1.1)
    c.arrow((7.12, 3.75), (8.02, 3.45), color="muted", width=1.1)
    box(c, 6.6, 1.0, 4.4, 1.3, ["the trait changes", "the chance"], s)
    c.arrow((8.1, 1.68), (8.75, 2.6), color="muted", width=1.1)
