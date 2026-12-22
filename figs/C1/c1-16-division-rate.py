"""C1, Chapter 16, fig:division-rate. How often a blood stem cell divides in four mammals.
The numbers are read from data/C1/blood-lineage/extract/blood-lineage.csv (catlin2011). The bigger the animal, the
longer the gap between divisions. The human bar carries the range the paper gives."""

import csv
from pathlib import Path

from bhb.figlib import figure, physics as ph, tint

import _c1_16 as k

CODE = "C1"

CSV = Path(__file__).resolve().parents[2] / "data" / "C1" / "blood-lineage" / "extract" / "blood-lineage.csv"

ORDER = ("mouse", "cat", "rhesus macaque", "human")


def _read():
    rows = {}
    with open(CSV, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            rows[row["common_name"]] = row
    return rows


@figure("c1-16-division-rate", size=(4.0, 3.2), aspect="auto",
        alt="A bar chart. The weeks between divisions of a blood stem cell rise from the mouse (about two and a half "
            "weeks) to the cat (about eight weeks) to the rhesus macaque (about twenty five weeks) to the human (about "
            "forty weeks). The human bar carries an error bar from twenty five to fifty weeks. The bigger the mammal, "
            "the longer the gap.")
def division_rate(c):
    rows = _read()
    weeks = [float(rows[name]["division_weeks"]) for name in ORDER]
    assert weeks == [2.5, 8.3, 25.0, 40.0], weeks
    human = rows["human"]
    low, high = float(human["low_weeks"]), float(human["high_weeks"])
    assert (low, high) == (25.0, 50.0), (low, high)
    labels = ["mouse", "cat", "macaque", "human"]

    f = ph.Frame(c, (0, 4), (0, 50), box=(0, 0, 4.4, 3.0))
    f.axes("", "", "", "", xticks=[], yticks=(0, 10, 20, 30, 40, 50))
    top = f(0, 50)
    c.text((top[0] + 0.1, top[1] + 0.15), "weeks between divisions", pos="right")
    bw = 0.5
    for i, (w, lab) in enumerate(zip(weeks, labels, strict=True)):
        cx = i + 0.5
        p0, p1 = f(cx - bw / 2, 0), f(cx + bw / 2, w)
        c.path([(p0[0], p0[1]), (p1[0], p0[1]), (p1[0], p1[1]), (p0[0], p1[1])], color=k.STEM, width=1.0,
               closed=True, fill=tint(k.STEM, 0.6))
        c.text((f(cx, 0)[0], f(cx, 0)[1] - 0.12), lab, pos="below")
    lo, hi, mid = f(3.5, low), f(3.5, high), f(3.5, 40.0)
    c.segment((lo[0], lo[1]), (hi[0], hi[1]), color="accent", width=1.2)
    for p in (lo, hi):
        c.segment((p[0] - 0.08, p[1]), (p[0] + 0.08, p[1]), color="accent", width=1.2)
    c.text((hi[0] + 0.12, mid[1]), "range", pos="right", color="accent")
