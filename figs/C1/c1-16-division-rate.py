"""C1, Chapter 16, fig:division-rate. How often a blood stem cell divides in four mammals.
The numbers are read from data/C1/blood-lineage/extract/blood-lineage.csv (catlin2011). The bigger the animal, the
longer the gap between divisions. The human bar carries the range the paper gives."""

from _c1_kit import plot_in
import csv
from pathlib import Path

from bhb.figlib import figure, tint

from _c1_16 import STEM, w

CODE = "C1"

CSV = Path(__file__).resolve().parents[2] / "data" / "C1" / "blood-lineage" / "extract" / "blood-lineage.csv"

ORDER = ("mouse", "cat", "rhesus macaque", "human")


def _read():
    rows = {}
    with open(CSV, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            rows[row["common_name"]] = row
    return rows


@figure("c1-16-division-rate", size=(w(0.8), 2.9), alt="A bar chart. The weeks between divisions of a blood stem cell rise from the mouse (about two and a half "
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
    f = plot_in(c, w(0.8), 2.9, (0, 4), (0, 50), y="weeks between divisions", foot=0.3, xticks=[],
                yticks=(0, 10, 20, 30, 40, 50))
    for i, (v, name) in enumerate(zip(weeks, ("mouse", "cat", "macaque", "human"), strict=True)):
        x = i + 0.5
        c.polygon([f(x - 0.25, 0), f(x + 0.25, 0), f(x + 0.25, v), f(x - 0.25, v)], color=STEM, width=0.9, fill=tint(STEM, 0.65))
        c.text(f(x, 0), name, pos="below")
        if name != "human":
            c.text(f(x, v), f"{v:g}", pos="above")
    for a, b in ((f(3.5, low), f(3.5, high)), (f(3.43, low), f(3.57, low)), (f(3.43, high), f(3.57, high))):
        c.segment(a, b, color="accent", width=1.2)
    c.text(f(3.25, 40), "40", pos="left", gap=3)
    c.text(f(3.5, 50), "range 25 to 50", pos="above", color="accent")
