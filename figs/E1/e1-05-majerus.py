"""E1, Chapter 5, fig:e1-05-majerus. The share of released moths gone four hours after sunrise in Majerus's experiment,
for the pale and the dark form in each year and in all years together. Counts of Cook, Grant, Saccheri and Mallet 2012,
Table 2, given there as numbers of moths released and eaten."""

from _e1_05 import CODE, frame, slab, w  # noqa: F401
from bhb.figlib import figure, tint

YEARS = ["2002", "2003", "2004", "2005", "2006", "2007"]
PALE = [0.229, 0.279, 0.170, 0.218, 0.187, 0.198, 0.213]
DARK = [0.307, 0.293, 0.321, 0.310, 0.176, 0.286, 0.292]
RELEASED = [101, 82, 53, 58, 34, 14, 342]       # dark moths


@figure("e1-05-majerus", size=(w(0.9), 3.1), aspect="auto",
        alt="A bar chart with a pair of bars for each year from 2002 to 2007 and a pair for all years together. Up: the"
            " share of moths gone after the morning, from 0 to 0.4. Pale moths against dark moths: 2002, 0.23 and 0.31;"
            " 2003, 0.28 and 0.29; 2004, 0.17 and 0.32; 2005, 0.22 and 0.31; 2006, 0.19 and 0.18; 2007, 0.20 and 0.29;"
            " all years, 0.21 and 0.29. The number of dark moths stands under each pair and falls from 101 in 2002 to"
            " 14 in 2007.")
def majerus(c):
    frame(c, (0, 8), (0, 0.4), "", "share of the moths gone", yticks=(0, 0.1, 0.2, 0.3, 0.4), over=(0.0, 0.06))
    for k, (p, d, n) in enumerate(zip(PALE, DARK, RELEASED)):
        x = 0.6 + k + (0.4 if k == 6 else 0)
        slab(c, x - 0.34, x, 0, p, tint("ink", 0.88))
        slab(c, x, x + 0.34, 0, d, tint("ink", 0.25))
        if k < 6:
            c.label((x, 0), YEARS[k], pos="below", gap=5)
        else:
            c.text((x, 0), "all", pos="below", gap=5)
        c.label((x, 0), str(n), pos="below", gap=20, color="mutedtext")
    c.text((0, 0), "dark moths", pos="below left", gap=20, color="mutedtext")
    for x, fill, name in ((3.1, 0.88, "pale form"), (5.5, 0.25, "dark form")):
        slab(c, x, x + 0.26, 0.39, 0.414, tint("ink", fill))
        c.text((x + 0.26, 0.402), name, pos="right", gap=4)
