"""F11, Chapter 12, fig:opening-plate. Three capitals and one text. The words are from the treaty of 1972, Article I."""

from _f11_12 import CODE, bent, book, box, hx, mid, pen, table, w  # noqa: F401
from bhb.figlib import figure

PLACES = [(0.8, "London"), (2.645, "Moscow"), (4.49, "Washington")]


@figure("f11-12-opening-plate", size=(w(1), 3.1), aspect="equal",
        alt="Three tables side by side, with the names London, Moscow and Washington below them. On each "
            "table lies an open book, with a pen beside it. Above the tables hangs one large page that "
            "reads: 10 April 1972. Never in any circumstances. Three thin lines run from the page to the "
            "three books.")
def opening_plate(c):
    for x, _ in PLACES:
        bent(c, [(2.645 + (x - 2.645) * 0.45, 1.95), (x - 0.08, 1.02)])
    box(c, 1.4, 1.95, 3.89, 3.05, fill="white", width=1.4)
    mid(c, 2.645, 2.78, "10 April 1972")
    c.segment((1.65, 2.6), (3.64, 2.6), color="muted", width=0.8)
    mid(c, 2.645, 2.3, ("Never in any", "circumstances"))
    for x, name in PLACES:
        table(c, x, 0.68, 1.5)
        book(c, x - 0.08, 0.68, 1.1)
        pen(c, x + 0.44, 0.68, 1.1)
        mid(c, x, 0.1, name)
    c.segment((0.0, 0.26), (5.29, 0.26), color="muted", width=0.8)
