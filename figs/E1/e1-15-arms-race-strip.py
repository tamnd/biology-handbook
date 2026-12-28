"""E1, Chapter 15, fig:e1-15-arms-race-strip (01-newts-and-garter-snakes.md). One round of selection in both directions,
in the four steps of mech:e1-15-arms-race. The numbers are made up."""

from _e1_15 import CODE, w  # noqa: F401
from bhb.figlib import figure

PANELS = 4           # one panel for each step of mech:e1-15-arms-race

W, H = 2.5, 1.0


def rows(c, newts, snakes):
    """Ten newts as circles over ten snakes as squares; the first of each row are filled."""
    c.view(0, W, 0, H)
    for k in range(10):
        x = 0.2 + 0.232 * k
        c.circle((x, 0.86), 0.078, color="accent" if k < newts else "ink", width=1.0, fill="accent" if k < newts else "white")
        c.polygon([(x - 0.075, 0.46), (x + 0.075, 0.46), (x + 0.075, 0.61), (x - 0.075, 0.61)],
                  color="ink", width=1.0, fill="ink" if k < snakes else "white")


@figure("e1-15-arms-race-strip", size=(w(1), 2.7), panels=PANELS, cols=2,
        alt="Four panels, each with ten circles for newts above ten squares for snakes; a filled sign is a strong one. First 0"
            " circles and 2 squares are filled, then 0 and 9, then 2 and 9, then 9 and 9.")
def arms_race(a, b, d, e):
    rows(a, 0, 2)
    a.circle((0.2, 0.2), 0.078, color="accent", width=1.0, fill="accent")
    a.text((0.32, 0.2), "\\strut newt with much poison", pos="right")
    a.caption = "snakes differ"
    rows(b, 0, 9)
    b.polygon([(0.125, 0.125), (0.275, 0.125), (0.275, 0.275), (0.125, 0.275)], color="ink", width=1.0, fill="ink")
    b.text((0.32, 0.2), "\\strut snake that resists it", pos="right")
    b.caption = "resistance spreads"
    rows(d, 2, 9)
    d.caption = "newts differ"
    rows(e, 9, 9)
    e.caption = "more poison spreads"
