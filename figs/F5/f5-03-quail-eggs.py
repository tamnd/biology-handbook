"""F5, Chapter 3, fig:f5-03-quail-eggs. The shell of warm quail eggs in air at 12 degrees Celsius: the inner and the outer
part of clutch 1 in the arranged order, and the means of 17 lone eggs. Data of Salek and Zarybnicka (2015), CC BY 4.0,
means in data/F5/quail-eggs/extract. The lines are least-squares lines through the logarithm of the gap."""

import csv
import math
import os

from _f5_03 import CODE, Plot, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two graphs of measured temperatures of eggshells in air at 12 degrees Celsius. Panel a: shell temperature against"
       " minutes. In 34 minutes the dots for the inner part of a group of eight eggs fall from 32 to 20 degrees, and those"
       " for the outer part from 33 to 18. Three dots for lone eggs fall from 31 to 16 in 17 minutes. Dashed lines of the"
       " model run through each set. A dotted line marks the air. Panel b: the gap to the air on a logarithmic axis. The"
       " three sets lie near straight lines, the lone eggs on the steepest.")
AIR = 12.0
EXTRACT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "F5", "quail-eggs", "extract")


def rows(name):
    with open(os.path.join(EXTRACT, name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def sets():
    group = [r for r in rows("clutches.csv") if r["clutch"] == "1" and r["arrangement"] == "arranged"]
    out = {p: [(float(r["time_s"]) / 60, float(r["shell_C"])) for r in group if r["position"] == p]
           for p in ("inner", "outer")}
    out["lone"] = [(float(r["time_s"]) / 60, float(r["shell_C"])) for r in rows("lone-means.csv")]
    return out


def fit(pts):
    """The line through ln(gap): the gap at the start and g per minute."""
    n = len(pts)
    mt = sum(t for t, _ in pts) / n
    my = sum(math.log(v - AIR) for _, v in pts) / n
    g = -sum((t - mt) * (math.log(v - AIR) - my) for t, v in pts) / sum((t - mt) ** 2 for t, _ in pts)
    return math.exp(my + g * mt), g


@figure("f5-03-quail-eggs", size=(w(1), 3.0), panels=2, cols=2, alt=ALT)
def eggs(a, b):
    data = sets()
    assert len(data["inner"]) == len(data["outer"]) == 28 and len(data["lone"]) == 3
    law = {k: fit(v) for k, v in data.items()}
    assert [round(law[k][1], 3) for k in ("inner", "outer", "lone")] == [0.027, 0.040, 0.089]
    col = {"inner": "series1", "outer": "series2", "lone": "ink"}
    for c in (a, b):
        c.view(0, 2.52, 0, 2.52)
    box = (0.38, 2.02, 0.42, 2.1)
    p = Plot(a, box, (0, 36), (10, 35))
    p.frame((0, 10, 20, 30), (10, 15, 20, 25, 30, 35), "minutes", "shell, °C")
    p.level(AIR, dash="dotted", width=1.0)
    q = Plot(b, box, (0, 36), (3, 30), log=True)
    q.frame((0, 10, 20, 30), (3, 5, 10, 20, 30), "minutes", "gap, °C")
    for k, pts in data.items():
        u0, g = law[k]
        end = 18.5 if k == "lone" else 35
        p.draw(lambda t: AIR + u0 * math.exp(-g * t), 0, end, color=col[k], width=0.9, dash="dashed")
        q.draw(lambda t: u0 * math.exp(-g * t), 0, end, color=col[k], width=0.9, dash="dashed")
        for t, v in pts:
            r = 2.0 if k == "lone" else 1.3
            a.point(p.at(t, v), color=col[k], r=r)
            b.point(q.at(t, v - AIR), color=col[k], r=r)
    for c, g, places in ((a, p, {"inner": (35.6, 20.9), "outer": (35.6, 17.6), "air": (35.6, 12.0), "lone": (18.4, 14.6)}),
                         (b, q, {"inner": (35.6, 8.8), "outer": (35.6, 5.3), "lone": (19.0, 3.7)})):
        for k, (t, v) in places.items():
            c.text(g.at(t, v), "\\strut " + k, pos="right", gap=1.5, color=col.get(k, "mutedtext"))
    a.caption = "temperature"
    b.caption = "gap, logarithmic axis"
