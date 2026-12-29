"""F5, Chapter 12, fig:f5-12-yeast-messages. The variance divided by the mean for messages counted in single yeast
cells, from data/F5/yeast-message-counts."""

import csv
import os

from _f5_12 import CODE, HERE, plot, sheet, w, words  # noqa: F401
from bhb.figlib import figure

SIZE = (w(0.9), 2.9)
TABLE = os.path.join(HERE, "..", "..", "data", "F5", "yeast-message-counts", "extract", "yeast-message-counts.csv")


@figure("f5-12-yeast-messages", size=SIZE, aspect="equal",
        alt="A graph of the variance divided by the mean against the mean number of messages in a cell. A dashed line at 1 has the words one at a time. Six filled dots for the steady genes lie near the line, with means from 2.5 to 4.4. Four open squares for the galactose genes lie far above it, with means from 7.6 to 10.6.")
def yeast_messages(c):
    wid, hei = sheet(c, *SIZE)
    f = plot(c, (0, 12), (0, 15), (0.4, 0.42, wid - 0.16, hei - 0.34), (0, 2, 4, 6, 8, 10, 12), (0, 5, 10, 15),
             "mean number of messages in a cell", "variance divided by the mean")
    c.segment(f(0, 1), f(12, 1), color="muted", width=0.9, dash="dashed")
    words(c, f(12, 1)[0], f(0, 1)[1] + 0.13, "one at a time", pos="left")
    with open(TABLE, encoding="utf-8") as h:
        rows = list(csv.DictReader(h))
    assert len(rows) == 10
    for row in rows:
        m, s = float(row["mean"]), float(row["sd"])
        x, y = f(m, s * s / m)
        if row["group"] == "steady":
            c.point((x, y), color="ink", r=2.2)
        else:
            q = 0.042
            c.polygon([(x - q, y - q), (x + q, y - q), (x + q, y + q), (x - q, y + q)], fill="white", color="accent",
                      width=1.3)
    words(c, *f(3.4, 2.7), "steady genes")
    words(c, *f(5.0, 11.2), "galactose genes")
