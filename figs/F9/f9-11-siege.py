"""F9, Chapter 11, fig:f9-11-siege (Section 5). Where the seeds went; the widths of the bands follow the numbers."""

from _f9_11 import GOLD, STRAW, WOOD, door, rect, w, words
from bhb.figlib import figure, tint

U = 0.0265      # units of height for 1,000 samples
TOP, X0, X1 = 7.75, 0.4, 2.2


def band(c, y1, thick, x, fill):
    """A band from the bar to the right that ends in an arrow head."""
    y0, m, hh = y1 - thick, y1 - thick / 2, max(thick / 2 + 0.18, 0.4)
    c.polygon([(X1, y0), (x, y0), (x, m - hh), (x + 0.6, m), (x, m + hh), (x, y1), (X1, y1)], fill=fill, color="ink", width=0.7)


@figure("f9-11-siege", size=(w(1), 2.75), aspect="equal",
        alt="At left a tall bar, about 250,000 samples in 1941. Bands leave it, with widths that follow the numbers: 20,000 "
            "in hand luggage, 100,000 in a railway wagon, which come back, and 40,000 packets by air in March 1942. At "
            "right a row of 16 closed doors, the locked rooms in the city.")
def siege(c):
    c.view(0, 15.87, 0, 8.25)
    ht = 250 * U
    f1, f2, f3 = tint(GOLD, 0.35), tint(GOLD, 0.6), tint(STRAW, 0.3)
    # hand luggage
    y = TOP
    band(c, y, 20 * U, 4.3, f1)
    words(c, 5.0, y - 10 * U, ["20,000 in hand luggage,", "summer 1941"], pos="right", color="ink")
    y -= 20 * U + 0.7
    # packets by air
    band(c, y, 40 * U, 4.3, f3)
    words(c, 5.0, y - 20 * U, ["40,000 packets by air,", "March 1942"], pos="right", color="ink")
    y -= 40 * U + 0.7
    # the wagon: out and back
    t, x2 = 100 * U, 3.5
    ylow = y - t
    c.polygon([(X1, ylow), (x2, ylow), (x2, y), (X1, y)], fill=f2, color="ink", width=0.7)
    ax = x2 + 0.55
    c.path([(x2 + 0.15, y - 0.45), (ax + 0.35, y - 0.45), (ax + 0.35, ylow + 0.45), (x2 + 0.15, ylow + 0.45)], color="accent", width=1.6, arrow="->")
    words(c, 5.0, y - t / 2, ["100,000 in a wagon;", "never left the city,", "came back in 1942"], pos="right", color="ink")
    # the bar
    rect(c, X0, TOP - ht, X1, TOP, fill=tint(WOOD, 0.45), width=1.0)
    words(c, (X0 + X1) / 2, TOP - ht / 2, ["250,000", "samples"], color="ink")
    # the rooms
    for k in range(16):
        door(c, 11.35 + 1.12 * (k % 4), 5.95 - 1.42 * (k // 4), 0.62, 1.08)
    words(c, 13.03, 0.95, ["16 locked rooms", "in the city"], color="ink")
    c.path([((X0 + X1) / 2, TOP - ht - 0.05), ((X0 + X1) / 2, 0.55), (10.4, 0.55)], color="ink", width=1.1, arrow="->")
    words(c, 5.9, 0.12 + 0.75, ["all that stayed"])
