"""L1, Chapter 16, fig:l1-16-lake-304. Chlorophyll in Lake 304 from 1968 to 1973, read by hand from Schindler (1974)."""

import datetime
import os

from _l1_16 import CODE, ROOT, frame, rows, w  # noqa: F401
from bhb.figlib import figure, tint

DATA = os.path.join(ROOT, "data", "L1", "lake-304-chlorophyll", "extract")
DAYS = [(int(y), int(m), int(d), v) for y, m, d, v in rows(DATA, "chlorophyll.csv")]


def when(y, m, d):
    return y + (datetime.date(y, m, d) - datetime.date(y, 1, 1)).days / 365.25


@figure("l1-16-lake-304", size=(w(1), 2.75), aspect="auto",
        alt="Chlorophyll in Lake 304 against time from 1968 to 1973. Dots for single days lie mostly below 15 until the spring of"
            " 1971. A shaded band covers 1971 and 1972, with phosphorus. In it the dots rise to 48 and later to 115. In 1973 they"
            " lie mostly below 16. Bars show the summer means 5, 6, 5, 26, 31 and 10.")
def lake_304(c):
    c.polygon([(1971, 0), (1973, 0), (1973, 124), (1971, 124)], fill=tint("accent", 0.86), color=None)
    for year in range(1968, 1974):
        vals = [v for y, m, d, v in DAYS if y == year and 6 <= m <= 9]
        mean = sum(vals) / len(vals)
        c.polygon([(when(year, 6, 1), 0), (when(year, 10, 1), 0), (when(year, 10, 1), mean), (when(year, 6, 1), mean)], fill=tint("ink", 0.78),
                  color="ink", width=0.7)
    for y, m, d, v in DAYS:
        c.point((when(y, m, d), v), color="accent", r=1.5)
    frame(c, (1968, 1974), (0, 120), xname="year", yname="chlorophyll, millionths of a gram in a litre",
          xticks=[y + 0.5 for y in range(1968, 1974)], xticklabels=[str(y) for y in range(1968, 1974)], yticks=(0, 40, 80, 120), over=(0.02, 0.06))
    c.text((1971.05, 112), "with phosphorus", pos="right", gap=2, size="footnotesize")
    c.text((1973.5, 62), "without", pos="center", size="footnotesize")
    c.text((1973.5, 51), "again", pos="center", size="footnotesize")
