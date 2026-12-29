"""F9, Chapter 6, fig:f9-06-opening-plate. The two flasks of Pasteur's lecture of 1864, after his words. Not to scale."""

from _f9_06 import BROTH, CLOUD, CODE, bulb, life, specks, tube, w, words  # noqa: F401
from bhb.figlib import figure


@figure("f9-06-opening-plate", size=(w(1), 3.1), aspect="equal",
        alt="Two round glass flasks on one table hold the same broth and are open to the air. The left flask has a short"
            " straight neck. Dust falls into it and its broth is dark and cloudy. The right flask has a long thin neck that"
            " bends down and up again. The dust lies in the lowest bend, and the broth is clear.")
def opening_plate(c):
    c.view(0, 15.87, 0, 9.3)
    c.segment((0.6, 1.0), (15.2, 1.0), color="ink", width=1.6)
    r = 1.75
    for x in (3.6, 9.2):
        c.polygon([(x - 0.75, 1.0), (x + 0.75, 1.0), (x + 0.6, 1.3), (x - 0.6, 1.3)], fill="light", color="ink", width=0.9)
    bulb(c, 3.6, 2.95, r, 0.15, fill=CLOUD)
    life(c, 3.6, 2.95, r, 0.15, 60, 4)
    tube(c, [(3.6, 4.6), (3.6, 5.3), (3.6, 6.1)], 0.34)
    specks(c, 3.42, 3.78, 4.0, 6.0, 7, 3, color="accent")
    specks(c, 1.6, 5.6, 6.5, 8.6, 26, 8, color="accent")
    bulb(c, 9.2, 2.95, r, 0.15, fill=BROTH)
    neck = [(9.2, 4.6), (9.2, 5.5), (9.5, 6.55), (10.5, 6.9), (11.3, 6.2), (11.75, 5.0), (12.45, 4.35), (13.2, 4.8), (13.6, 5.8)]
    tube(c, neck, 0.2)
    specks(c, 12.2, 12.72, 4.22, 4.4, 5, 2, color="accent")
    specks(c, 13.24, 13.34, 5.0, 5.08, 1, 6, color="accent")
    specks(c, 11.9, 15.2, 6.4, 8.6, 22, 5, color="accent")
    words(c, 3.6, 0.45, ["cloudy, full of life"], color="ink")
    words(c, 9.2, 0.45, ["clear for years"], color="ink")
    words(c, 8.4, 8.35, ["the same air,", "the same dust"], 0.5)
    c.segment((12.45, 3.3), (12.45, 3.95), color="muted", width=0.8)
    words(c, 12.45, 2.75, ["the dust", "stops here"], 0.5)
