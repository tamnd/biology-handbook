"""E1, Chapter 4, fig:e1-04-sim-spread (04-cultures-with-none.md). The share of 20,000 simulated cultures in each class
of counts, for the two worlds. The program reads the output of sims/E1/luria-delbruck."""

import csv
from pathlib import Path

from _e1_04 import CODE, GREY, bar, num, sheet, w, words  # noqa: F401
from bhb.figlib import figure

OUT = Path(__file__).resolve().parents[2] / "sims" / "E1" / "luria-delbruck" / "out" / "distribution.csv"
Y0, TOP = 1.45, 5.1
NAMES = ["0", "1", "2", "4", "8", "16", "32", "64", "128+"]


def shares():
    """The shares of the classes 0, 1, 2 to 3, up to 64 to 127, and of all counts from 128, for each world."""
    lines = [r for r in OUT.read_text().splitlines() if r and not r.startswith("#")]
    growth, contact = [0.0] * 9, [0.0] * 9
    for row in csv.DictReader(lines):
        lo = int(row["from"])
        k = 0 if lo == 0 else min(lo.bit_length(), 8)
        growth[k] += float(row["growth_share"])
        contact[k] += float(row["contact_share"])
    return contact, growth


def y(s):
    return Y0 + (TOP - Y0) * s / 0.8


@figure("e1-04-sim-spread", size=(w(1), 6.5 / 2.54), aspect="equal",
        alt="Two bar charts of simulated cultures with the same upright scale, the share of cultures from 0 to 0.8. The"
            " horizontal axis is the number of resistant cells in classes that double in width: 0, 1, 2 to 3, 4 to 7,"
            " 8 to 15, 16 to 31, 32 to 63, 64 to 127, and 128 or more. The left chart, contact, has all its bars in"
            " the classes from 2 to 31, with the tallest at 8 to 15, and no bar at 0. The right chart, growth, has its"
            " tallest bar at 0, near 0.37, and then bars that shrink slowly to the right and reach the last class.")
def sim_spread(c):
    sheet(c, 13.4, 6.5)
    contact, growth = shares()
    words(c, 0.0, 6.15, "share of the simulated cultures", pos="right")
    for x0, data, hot, name in ((1.0, contact, False, "change on contact"),
                                (7.6, growth, True, "mutation during growth")):
        x1 = x0 + 5.7
        for v in (0, 0.2, 0.4, 0.6, 0.8):
            c.segment((x0, y(v)), (x1, y(v)), color="light" if v else "ink", width=0.6 if v else 1.0)
            num(c, x0 - 0.05, y(v), v, pos="left")
        for i, s in enumerate(data):
            cx = x0 + 0.633 * (i + 0.5)
            if s >= 0.002:
                bar(c, cx, y(0), y(s), 0.5, fill="accent" if hot else GREY)
            num(c, cx, Y0 - 0.05, NAMES[i], pos="below")
        words(c, (x0 + x1) / 2, 5.4, name)
    words(c, 6.7, 0.35, "resistant cells in a culture (the first number of each class)")
