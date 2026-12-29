"""L1, Chapter 14, fig:l1-14-edge-deaths. The deaths of trees at three distances from an edge (Laurance and co-workers, 1998), and what these rates mean over
years."""

from _l1_14 import CODE, frame, slab, w, words  # noqa: F401
from bhb.figlib import figure, tint

RATES = [("within 60 m", 4.01, 0.0), ("60 to 100 m", 2.40, 0.4), ("interior", 1.27, 0.75)]


@figure("l1-14-edge-deaths", size=(w(0.95), 2.6), panels=2, aspect="free", ratios=(1.0, 1.4),
        alt="Two panels. Panel a is a bar chart of the trees that die in a year, in percent: 4.01 within 60 "
            "metres of an edge, 2.40 from 60 to 100 metres, and 1.27 in the interior. Panel b shows three curves "
            "of the number of trees left of 100, against years from 0 to 50, for the same three death rates and "
            "with no new trees. After 17 years about 50 of 100 are left near the edge, 66 in the middle band and "
            "80 in the interior.")
def edge_deaths(a, b):
    frame(a, (0, 5), (0, 3), "trees that die in a year (percent)", "", xticks=(0, 1, 2, 3, 4), yticks=(), over=(0.03, 0.0))
    for k, (name, rate, pale) in enumerate(RATES):
        y = 2.05 - k
        slab(a, 0, rate, y, y + 0.42, tint("accent", pale) if pale else "accent", width=0.7)
        words(a, 0, y + 0.42, name, pos="above right", gap=1.5)
        words(a, rate, y + 0.21, f"{rate:.2f}", pos="right", gap=3)
    a.caption = "deaths in a year"
    frame(b, (0, 50), (0, 100), "years after the cut", "trees left of 100", xticks=(0, 10, 20, 30, 40, 50),
          yticks=(0, 50, 100), over=(0.03, 0.04))
    for (name, rate, _), dash in zip(RATES, ("solid", "dashed", "dotted")):
        b.path([(t, 100 * (1 - rate / 100) ** t) for t in range(51)], color="accent", width=1.5, dash=dash)
        words(b, 50, 100 * (1 - rate / 100) ** 50, name, pos="right", gap=4)
    b.caption = "the same rates for 50 years"
