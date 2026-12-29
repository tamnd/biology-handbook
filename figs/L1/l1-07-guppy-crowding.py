"""L1, Chapter 7, fig:l1-07-guppy-crowding (01-four-streams-of-guppies.md). The young per female and the survival of the
females in the emptiest, the middle and the fullest third of the months of four streams, from data/L1/trinidad-guppies."""

import os

import numpy as np

from _l1_07 import CODE, DATA, frame, rows, w  # noqa: F401
from bhb.figlib import figure

FOLDER = os.path.join(DATA, "trinidad-guppies", "extract")
STYLE = {"Caigual": ("series1", "solid", False), "Lower Lalaja": ("series2", "dashed", False),
         "Taylor": ("series3", "solid", True), "Upper Lalaja": ("series4", "dotted", False)}


def thirds():
    """For each stream the means of the three thirds: fish per square metre, young per female, survival."""
    out = {}
    for name in STYLE:
        t = [(float(r["fish_per_m2"]), float(r["recruits_per_female"]), float(r["female_survival"]))
             for r in rows(FOLDER, "months.csv") if r["stream"] == name]
        t.sort()
        k = len(t) // 3
        out[name] = [np.mean(part, axis=0) for part in (t[:k], t[k:-k], t[-k:])]
    return out


@figure("l1-07-guppy-crowding", size=(w(1), 2.7), panels=2, cols=2, aspect="auto",
        alt="Two graphs with the number of fish per square metre from 0 to 9 along the bottom. Each has four lines of three dots, one"
            " line for each stream. Panel a, young for each female in a month: all four lines fall, for example in Taylor from 0.92 at"
            " 1.8 fish per square metre to 0.30 at 8.5. Panel b, share of the females alive a month later: all four lines run almost"
            " level between 0.77 and 0.89.")
def crowding(p1, p2):
    data = thirds()
    for p, col, name in ((p1, 1, "young per female"), (p2, 2, "share alive")):
        frame(p, (0, 9), (0, 1), "fish per m²", name, xticks=(0, 3, 6, 9), yticks=(0, 0.5, 1),
              xticklabels=("0", "3", "6", "9"), yticklabels=("0", "0.5", "1"))
        for stream, (colour, dash, hollow) in STYLE.items():
            pts = [(m[0], m[col]) for m in data[stream]]
            p.path(pts, color=colour, width=1.2, dash=dash)
            for q in pts:
                p.point(q, color=colour, r=2.4, hollow=hollow)
    for k, (stream, (colour, dash, hollow)) in enumerate(STYLE.items()):
        y = 0.55 - 0.135 * k
        p2.path([(2.6, y), (4.0, y)], color=colour, width=1.2, dash=dash)
        p2.point((3.3, y), color=colour, r=2.4, hollow=hollow)
        p2.text((4.2, y), stream, pos="right", size="footnotesize")
    p1.caption = "new young in a month"
    p2.caption = "females a month later"
