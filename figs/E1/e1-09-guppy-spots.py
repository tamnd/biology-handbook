"""E1, Chapter 9, fig:e1-09-guppy-spots (06-costs-and-limits.md). Spots on male guppies in greenhouse ponds over 20 months.
Data: read from the graph in Endler 1980."""

from _e1_09 import CODE, frame, guppy, sheet, w, words  # noqa: F401
from bhb.figlib import figure

START = [(0, 10.1), (6, 11.8)]
LINES = {"harmless": [(6, 11.8), (11, 13.1), (20, 13.1)], "none": [(6, 11.8), (11, 12.4), (20, 13.2)],
         "hunter": [(6, 11.8), (11, 10.5), (20, 9.35)]}


@figure("e1-09-guppy-spots", size=(w(1), 7.9 / 2.54), aspect="equal",
        alt="A graph of spots for each male against months, 0 to 20. One line rises from 10.1 to 11.8 at month 6, where hunters"
            " are added. Then the lines of the ponds with a harmless fish and without a hunter rise to about 13, and the line of"
            " the ponds with the dangerous hunter falls to 9.4. On the right two guppies, one with many spots and one with few.")
def spots(c):
    sheet(c, 13.4, 7.9)
    f = frame(c, (0, 21), (8, 14), (1.0, 1.25, 8.9, 6.7), [0, 5, 10, 15, 20], [8, 9, 10, 11, 12, 13, 14], "months", "spots for each male")
    c.path([f(*p) for p in START], color="ink", width=1.6)
    c.path([f(*p) for p in LINES["harmless"]], color="ink", width=1.6)
    c.path([f(*p) for p in LINES["none"]], color="ink", width=1.4, dash="dashed")
    c.path([f(*p) for p in LINES["hunter"]], color="accent", width=1.9)
    for p in START:
        c.point(f(*p), r=2.4, color="ink")
    for p in LINES["harmless"][1:]:
        c.point(f(*p), r=2.4, color="ink")
    for p in LINES["none"][1:]:
        c.point(f(*p), r=2.4, color="ink", hollow=True)
    for p in LINES["hunter"][1:]:
        c.point(f(*p), r=2.8, color="accent")
    x, y = f(6, 11.8)
    c.arrow((x, y - 1.75), (x, y - 0.2), width=1.1)
    words(c, x, y - 2.05, "hunters added")
    words(c, 9.15, 6.3, "no hunter (dashed)", pos="right")
    words(c, 9.15, 5.55, "harmless fish", pos="right")
    guppy(c, 11.0, 4.65, 2.6, 13)
    words(c, 9.15, 2.55, "dangerous hunter", pos="right")
    guppy(c, 11.0, 1.7, 2.6, 9)
