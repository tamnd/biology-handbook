"""F2, Chapter 10, fig:opening-plate. Lavoisier's ice calorimeter: a guinea pig and a fire melt the same ice."""

from _f2_10 import CODE, flame, w  # noqa: F401
from bhb.figlib import figure


def ice_pail(c, x):
    # a double-walled pail
    c.rounded_rect(x - 0.95, 1.4, x + 0.95, 3.3, 0.12, color="ink", width=0.9)
    c.rounded_rect(x - 0.78, 1.5, x + 0.78, 3.15, 0.1, color="muted", width=0.7)
    # ice chips, a scatter of small marks
    for dx, dy in [(-0.5, 2.9), (-0.1, 3.0), (0.35, 2.85), (0.6, 2.95), (-0.65, 2.7), (0.1, 2.75)]:
        c.point((x + dx, dy), color="muted", r=1.3)
    # a spout dripping to the jar below
    c.segment((x, 1.4), (x, 1.05), color="ink", width=0.8)


def jar(c, x):
    c.rounded_rect(x - 0.55, 0.2, x + 0.55, 1.0, 0.08, color="ink", width=0.8)
    c.region([(x - 0.47, 0.25), (x + 0.47, 0.25), (x + 0.47, 0.72), (x - 0.47, 0.72)],
             color="muted", k=0.7)


def co2(c, x):
    for dx in (-0.18, 0.0, 0.18):
        c.circle((x + dx, 3.75), 0.12, color="muted", width=0.6)
    c.text((x, 4.1), "CO2", pos="center", size="footnotesize", color="mutedtext")


@figure("f2-10-opening-plate", size=(w(1), 3.3), aspect="auto",
        alt="Two drawings side by side, joined to one row of melted water below. On the left, a guinea pig sits in a"
            " basket inside a double-walled metal pail packed with ice. On the right, a small heap of charcoal burns"
            " in the same kind of ice pail. Both pails drip melted water into a measuring jar below, and both give"
            " off a puff of carbon dioxide at the top. The two jars hold about the same amount of water, showing that"
            " the animal and the fire gave out about the same heat for the same carbon dioxide.")
def opening_plate(c):
    xl, xr = 2.0, 6.0
    for x in (xl, xr):
        ice_pail(c, x)
        jar(c, x)
        co2(c, x)
    # left: a guinea pig, a small body and head
    c.circle((xl + 0.05, 2.1), 0.33, color="ink", width=0.9, fill="white")
    c.circle((xl - 0.35, 2.25), 0.16, color="ink", width=0.9, fill="white")
    c.point((xl - 0.42, 2.3), color="ink", r=1.1)
    c.circle((xl - 0.28, 2.42), 0.06, color="ink", width=0.7)
    # right: a heap of charcoal with a flame
    c.polygon([(xr - 0.4, 1.85), (xr + 0.4, 1.85), (xr + 0.22, 2.15), (xr - 0.22, 2.15)],
              color="ink", width=0.8, fill="muted")
    flame(c, xr, 2.15, s=0.3)
    c.text((xl, 1.05), "a living body", pos="center", size="footnotesize", color="mutedtext")
    c.text((xr, 1.05), "a fire", pos="center", size="footnotesize", color="mutedtext")
    c.text((xl, 0.6), "melted water", pos="below", size="footnotesize", color="mutedtext")
    c.text((xr, 0.6), "melted water", pos="below", size="footnotesize", color="mutedtext")
    c.text((4.0, 0.15), "about the same heat for the same carbon dioxide", pos="center",
           size="footnotesize", color="ink")
