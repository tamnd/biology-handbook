"""F9, Chapter 8, fig:f9-08-opening-plate. Five objects of the chapter on a shelf, and a time line to scale."""

from _f9_08 import CODE, bandage, film, helix, thread, tube, w, words  # noqa: F401
from bhb.figlib import figure

YEARS = [1869, 1944, 1952, 1953, 1961]
XS = [2.0, 5.3, 7.9, 10.4, 13.6]
SHELF = 3.6


def at(year):
    return 1.2 + (year - 1860) / 110 * 13.4


@figure("f9-08-opening-plate", size=(w(1), 2.75), aspect="equal",
        alt="Five drawn objects on a shelf, each with a year. 1869, a rolled bandage beside a dish of small round nuclei."
            " 1944, a glass tube with a thread in it. 1952, a square of film with a cross. 1953, a double helix. 1961,"
            " four tubes, one of them red. Below, a time line.")
def opening_plate(c):
    c.view(0, 15.87, 0, 8.25)
    c.segment((0.3, SHELF), (15.57, SHELF), color="ink", width=1.6)
    bandage(c, 1.35, SHELF + 0.98, 0.95)
    c.path([(2.2, SHELF + 0.85), (2.35, SHELF + 0.32), (3.75, SHELF + 0.32), (3.9, SHELF + 0.85)], color="ink",
           width=1.0, fill="white", closed=True)
    for dx, dy in ((2.55, 0.48), (2.85, 0.5), (3.15, 0.46), (3.45, 0.5), (2.7, 0.68), (3.0, 0.7), (3.3, 0.68), (3.6, 0.69)):
        c.circle((dx, SHELF + dy), 0.09, color="ink", width=0.7, fill="muted")
    tube(c, 5.3, SHELF + 0.05, h=3.3, r=0.45, level=0.7)
    thread(c, 5.3, SHELF + 0.55, h=1.6, a=0.2)
    film(c, 7.9, SHELF + 1.3, 2.5)
    helix(c, 10.4, SHELF + 0.12, turns=1.75, r=0.62, pitch=2.1)
    for k in range(4):
        tube(c, 12.5 + 0.74 * k, SHELF + 0.05, h=2.2, r=0.27, level=0.6, fill="accent" if k == 3 else "white")
    c.path([(at(1860), 0.95), (at(1970) + 0.4, 0.95)], color="muted", width=1.2, arrow="->")
    for year in range(1860, 1971, 10):
        c.segment((at(year), 0.85), (at(year), 1.05), color="muted", width=0.8)
    for year in (1860, 1880, 1900, 1920, 1940, 1960):
        words(c, at(year), 0.42, [str(year)])
    for x, year in zip(XS, YEARS):
        words(c, x, SHELF - 0.42, [str(year)], color="ink")
        c.segment((x, SHELF - 0.75), (at(year), 1.1), color="muted", width=0.7)
        c.circle((at(year), 0.95), 0.09, color="accent", width=0.8, fill="accent")
