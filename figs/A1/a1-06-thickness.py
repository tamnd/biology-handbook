"""A1, Chapter 6, fig:a1-06-thickness (03-the-limit-put-to-a-test.md). The mean thickness of 52 planarians against their length, from
data/A1/planarian-size, and the greatest thickness of the model, 0.86 mm."""

import csv
from pathlib import Path

from _a1_06 import say, w
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(1), 2.95
DATA = Path(__file__).resolve().parents[2] / "data" / "A1" / "planarian-size" / "extract" / "planarian-size.csv"


@figure("a1-06-thickness", size=(W, H), aspect="equal",
        alt="A plot of thickness in millimetres, from 0 to 1, against length in millimetres, from 0 to 22, with 52 points. Short worms of 2 to 5 millimetres lie between "
            "0.03 and 0.21 millimetres. The points rise to the right and level off between 0.4 and 0.53 millimetres for worms longer than 14.9 millimetres. A straight "
            "dashed line at 0.86 millimetres runs above all the points and is marked as the greatest thickness of the model.")
def thickness(c):
    c.view(0, W, 0, H)
    f = ph.Frame(c, (0, 22), (0, 1), box=(0.52, 0.52, W - 0.25, H - 0.36))
    f.axes("", "", xticks=(0, 5, 10, 15, 20), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1), xticklabels=("0", "5", "10", "15", "20"),
           yticklabels=("0", "0.2", "0.4", "0.6", "0.8", "1"), grid=False, over=(0.12, 0.10))
    c.segment(f(0, 0.86), f(22, 0.86), color="accent", width=1.6, dash="dashed")
    say(c, f(0.4, 0)[0], f(0, 0.86)[1] - 0.13, "greatest thickness of the model, 0.86 mm", pos="right", color="accent")
    with DATA.open() as h:
        rows = [(float(r["length_mm"]), float(r["thickness_mm"])) for r in csv.DictReader(h)]
    assert len(rows) == 52
    for x, y in rows:
        c.point(f(x, y), r=1.9)
    say(c, f(11, 0)[0], 0.19, "length of the worm in mm")
    say(c, 0.02, H - 0.10, "thickness in mm", pos="right")
