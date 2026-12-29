"""F6, Chapter 14, fig:f6-14-table-steps (section 4). The five steps of the analysis with their names in Go and in pandas."""

import numpy as np

from _f6_14 import GLASS, cells, code, head, mark, rows, say, w
from bhb.figlib import figure

W, H = w(1), 3.58
GO, PY, MIDDLE = 0.08, 3.72, 2.42


@figure("f6-14-table-steps", size=(W, H), aspect="equal",
        alt="Five steps from top to bottom, with the Go name on the left and the Python name on the right. A table "
            "with 344 rows, the 342 birds with both values, three signs for 151, 68 and 123 birds, the means 3,701 g, "
            "3,733 g and 5,076 g, and a cloud of dots with a line of 49.69 g for each mm.")
def table_steps(c):
    c.view(0, W, 0, H)
    head(c, GO, 3.44, "Go, Chapter 7", pos="right")
    head(c, PY, 3.44, "Python", pos="right")
    data = [r for r in rows() if r["Body Mass (g)"] != "NA" and r["Flipper Length (mm)"] != "NA"]
    x = np.array([float(r["Flipper Length (mm)"]) for r in data])
    y = np.array([float(r["Body Mass (g)"]) for r in data])
    slope, start = np.polyfit(x, y, 1)
    assert len(data) == 342 and round(slope, 2) == 49.69
    tops = [3.02, 2.40, 1.78, 1.16, 0.44]
    names = [("readPenguins", "read_csv"), ("skipped", "dropna"), ("map", "groupby"), ("mean", '"mean"'), ("fitLine", "polyfit")]
    for i, (v, (go, py)) in enumerate(zip(tops, names)):
        if i % 2 == 0:
            c.polygon([(0.0, v - (0.27 if i < 4 else 0.42)), (W, v - (0.27 if i < 4 else 0.42)), (W, v + (0.27 if i < 4 else 0.36)), (0.0, v + (0.27 if i < 4 else 0.36))], fill=GLASS, color=None)
        code(c, GO, v, go, pos="right")
        code(c, PY, v, py, pos="right")
    for v, n, holes in ((tops[0], "344 rows", ((1, 2), (3, 2))), (tops[1], "342 birds", ())):
        cells(c, MIDDLE - 0.80, v + 0.22, [0.17, 0.17, 0.17], 0.11, [["", "", ""]] * 4, tinted=holes, header=False)
        say(c, MIDDLE - 0.12, v, n, pos="right")
    mean = {}
    for j, kind in enumerate(("Adelie", "Chinstrap", "Gentoo")):
        mass = [float(r["Body Mass (g)"]) for r in data if r["Species"].startswith(kind)]
        mean[kind] = round(sum(mass) / len(mass))
        px = MIDDLE - 0.72 + 0.62 * j
        mark(c, px, tops[2], kind, r=0.06)
        say(c, px + 0.09, tops[2], str(len(mass)), pos="right")
        say(c, px + 0.08, tops[3], f"{mean[kind]:,}" + (" g" if j == 2 else ""))
    assert list(mean.values()) == [3701, 3733, 5076]
    u = lambda a: MIDDLE - 0.80 + (a - 170) * 0.72 / 62
    t = lambda b: tops[4] - 0.36 + (b - 2600) * 0.66 / 3800
    for r in data[::3]:
        kind = r["Species"].split()[0]
        mark(c, u(float(r["Flipper Length (mm)"])), t(float(r["Body Mass (g)"])), kind, r=0.018)
    c.segment((u(172), t(start + slope * 172)), (u(231), t(start + slope * 231)), color="ink", width=1.4)
    say(c, MIDDLE + 0.04, tops[4], "49.69 g/mm", pos="right")
