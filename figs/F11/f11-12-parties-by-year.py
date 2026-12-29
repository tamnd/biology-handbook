"""F11, Chapter 12, fig:parties-by-year. Parties at the end of each year and yearly reports, from data/F11/bwc-parties."""

import csv
from pathlib import Path

from _f11_12 import CODE, tint, w, words  # noqa: F401
from bhb.figlib import figure

DATA = Path(__file__).resolve().parents[2] / "data/F11/bwc-parties/extract"


def rows(name, col):
    with open(DATA / name, encoding="utf-8") as f:
        return [(int(r["year"]), int(r[col])) for r in csv.DictReader(f)]


def at(year, n):
    return 0.52 + (year - 1972) * 0.0765, 0.36 + n * 0.0127


@figure("f11-12-parties-by-year", size=(w(1), 3.1), aspect="equal",
        alt="A line graph from 1972 to 2026. The horizontal axis shows the years, the vertical axis the number "
            "of states from 0 to 200. The upper line, parties, rises in steps: 10 in 1972, 60 in 1975, 109 "
            "in 1990, 141 in 2000, 161 in 2010, 189 in 2025 and 2026. The lower line, yearly reports, "
            "starts at 17 in 1987, stays near 40 around the year 2000, and reaches 122 in 2025. The space "
            "between the lines is marked: parties that sent no report. The second line starts with a dot in "
            "1987.")
def parties_by_year(c):
    parties, reports = rows("by-year.csv", "parties"), rows("returns.csv", "returns")
    top = [p for p in parties if 1987 <= p[0] <= 2025]
    c.path([at(*p) for p in reports] + [at(*p) for p in reversed(top)], closed=True, color=None, fill=tint("series5", 0.88))
    for n in range(0, 201, 50):
        c.segment(at(1972, n), at(2027.5, n), color="ink" if n == 0 else "light", width=1.0 if n == 0 else 0.7)
        c.text((at(1972, n)[0] - 0.05, at(1972, n)[1]), str(n), pos="left", size="footnotesize")
    for year in range(1980, 2021, 10):
        x, y = at(year, 0)
        c.segment((x, y), (x, y - 0.05), color="ink", width=1.0)
        c.text((x, y - 0.14), str(year), pos="center", size="footnotesize")
    c.text((at(1972, 0)[0], 0.22), "1972", pos="center", size="footnotesize")
    c.path([at(*p) for p in parties], color="series5", width=2.0)
    c.path([at(*p) for p in reports], color="series4", width=2.0)
    for series, color in ((parties, "series5"), (reports, "series4")):
        for p in (series[0], series[-1]):
            c.circle(at(*p), 0.035, color=color, width=1.0, fill=color)
    words(c, 0.02, 3.07, "states")
    words(c, *at(1973, 128), "parties", color="series5")
    words(c, *at(1990, 16), "yearly reports", color="series4")
    words(c, *at(1998, 128), ("parties that", "sent no report"))
    words(c, at(2026, 0)[0] + 0.07, at(0, 189)[1], "189")
    words(c, at(2025, 0)[0] + 0.07, at(0, 122)[1], "122")
