"""L1, Chapter 15, fig:l1-15-tigers-and-prey. Tigers and hoofed prey at eleven sites in India, after Table 1 of Karanth and
others (2004), with the line of their model. Data: data/L1/tigers-and-prey."""

from _l1_15 import CODE, TIGERS, frame, rows, w  # noqa: F401
from bhb.figlib import figure, tint

SITES = rows(TIGERS, "sites.csv")
assert len(SITES) == 11 and sum(r["fitted"] == "1" for r in SITES) == 9


@figure("l1-15-tigers-and-prey", size=(w(0.92), 3.1), aspect="auto",
        alt="A graph of the tigers on 100 square kilometres, from 0 to 20, against the hoofed prey on each square "
            "kilometre, from 0 to 70. Nine filled dots and two open rings carry upright bars. A straight line from "
            "zero rises to 14 at 70. Most filled dots lie near the line or above it. The leftmost dot, at 5 prey, "
            "lies far above it at 6.7. One open ring, at 58 prey, lies at 16.8 above the line, and the other, at 64 "
            "prey, at 4.9 far below it.")
def tigers_and_prey(c):
    frame(c, (0, 70), (0, 20), "hoofed prey on 1 km$^2$", "tigers on 100 km$^2$", xticks=range(0, 71, 10),
          yticks=range(0, 21, 5))
    c.segment((0, 0), (70, 14), color="accent", width=1.3)
    for r in SITES:
        x, y, e = float(r["prey"]), float(r["tigers"]), float(r["tigers_se"])
        c.segment((x, y - e), (x, y + e), color="ink", width=0.8)
        for v in (y - e, y + e):
            c.segment((x - 0.6, v), (x + 0.6, v), color="ink", width=0.8)
        c.point((x, y), color="ink", hollow=r["fitted"] != "1", r=2.6)
    c.text((33, 6.6), "the model", pos="below right", gap=3, size="footnotesize")
