"""F2, Chapter 12, fig:opening-plate. The same milk, warm and cold, after one day: the warm one has soured."""

from _f2_12 import CODE, w  # noqa: F401
from bhb.figlib import figure


def glass(c, x, curdled):
    # a tall glass with milk in it
    c.path([(x - 0.55, 3.3), (x - 0.45, 1.4), (x + 0.45, 1.4), (x + 0.55, 3.3)], color="ink", width=1.0)
    c.region([(x - 0.5, 1.45), (x + 0.5, 1.45), (x + 0.52, 3.0), (x - 0.52, 3.0)], color="muted", k=0.5)
    if curdled:
        for dx, dy in [(-0.25, 2.6), (0.1, 2.75), (0.28, 2.4), (-0.1, 2.3), (0.0, 2.9), (-0.35, 2.85)]:
            c.circle((x + dx, dy), 0.12, color="ink", width=0.7, fill="white")


def thermometer(c, x, hot):
    yb = 1.5
    c.segment((x, yb), (x, yb + 1.3), color="ink", width=0.9)
    c.circle((x, yb), 0.12, fill="accent" if hot else "muted", color="ink", width=0.7)
    fill = yb + (1.1 if hot else 0.35)
    c.segment((x, yb), (x, fill), color="accent" if hot else "muted", width=1.4)


@figure("f2-12-opening-plate", size=(w(1), 3.5), aspect="auto",
        alt="Two glasses of milk side by side above a clock dial. The left glass stands in a warm kitchen at about 25"
            " degrees Celsius; after one day its milk has curdled into lumps and the label reads soured. The right"
            " glass stands in a cold fridge at about 4 degrees Celsius; after the same one day its milk is still"
            " smooth and fresh, and a note says it keeps for about five days. A thermometer stands by each glass. The"
            " clock shows that the only difference is the temperature, not the time.")
def opening_plate(c):
    xl, xr = 2.0, 6.0
    # left: warm kitchen, soured
    glass(c, xl, curdled=True)
    thermometer(c, xl + 0.95, hot=True)
    c.text((xl, 3.65), "warm kitchen", pos="center", size="footnotesize", color="ink")
    c.text((xl + 0.95, 2.95), r"25 °C", pos="right", size="footnotesize", color="accent", math=False)
    c.text((xl, 1.15), "soured after one day", pos="center", size="footnotesize", color="accent")
    # right: cold fridge, fresh
    glass(c, xr, curdled=False)
    thermometer(c, xr + 0.95, hot=False)
    c.text((xr, 3.65), "cold fridge", pos="center", size="footnotesize", color="ink")
    c.text((xr + 0.95, 2.95), r"4 °C", pos="right", size="footnotesize", color="mutedtext", math=False)
    c.text((xr, 1.15), "fresh, keeps about five days", pos="center", size="footnotesize", color="mutedtext")
    # the clock below: one day for both
    c.circle((4.0, 0.6), 0.45, color="ink", width=0.9, fill="white")
    c.segment((4.0, 0.6), (4.0, 0.95), color="ink", width=0.9)
    c.segment((4.0, 0.6), (4.25, 0.6), color="ink", width=0.8)
    c.text((4.0, -0.05), "same one day, only the temperature differs", pos="center", size="footnotesize", color="ink")
