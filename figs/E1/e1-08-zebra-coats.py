"""E1, Chapter 8, fig:e1-08-zebra-coats (07-the-stripes-of-the-zebra.md). Landings of horse flies in 30 minutes on the
coat and on the bare head, for seven horses under three coats. Data: data/E1/zebra-coats, from Caro and others 2019,
ref caro2019. The head of Tom under the striped coat has no value."""

import csv
from pathlib import Path

from _e1_08 import CODE, w  # noqa: F401
from bhb.figlib import figure

CSV = Path(__file__).resolve().parents[2] / "data" / "E1" / "zebra-coats" / "extract" / "zebra-coats.csv"
PANELS = 2
W, H = 2.55, 2.7
COATS = ["black", "white", "striped"]
X0, Y0, X1, Y1, TOP = 0.42, 0.42, 2.5, 2.32, 140


def table():
    """The rows of the data set as {horse: {coat: row}}."""
    out = {}
    with CSV.open(encoding="utf-8") as f:
        for row in csv.DictReader(line for line in f if not line.startswith("#")):
            out.setdefault(row["horse"], {})[row["coat"]] = row
    return out


def panel(c, column):
    c.view(0, W, 0, H)
    k = (Y1 - Y0) / TOP
    xs = [X0 + (X1 - X0) * (i + 0.5) / 3 for i in range(3)]
    for v in range(0, TOP + 1, 20):
        c.segment((X0, Y0 + k * v), (X1, Y0 + k * v), color="light", width=0.5)
        c.text((X0, Y0 + k * v), str(v), pos="left", size="footnotesize", tick=True)
    c.segment((X0, Y0), (X0, Y1), color="ink", width=0.7)
    c.segment((X0, Y0), (X1, Y0), color="ink", width=0.7)
    for rows in table().values():
        pts = [(x, Y0 + k * float(rows[coat][column])) for x, coat in zip(xs, COATS, strict=True) if rows[coat][column]]
        c.path(pts, color="muted", width=0.8)
        for x, y in pts:
            c.point((x, y), r=2.2, color="accent" if x == xs[2] else "ink", hollow=x == xs[1])
    for x, coat in zip(xs, COATS, strict=True):
        c.text((x, Y0 - 0.15), "\\strut " + coat)
    c.text((X0 - 0.3, Y1 + 0.2), "landings in 30 minutes", pos="right")


@figure("e1-08-zebra-coats", size=(w(1), 3.1), panels=PANELS, cols=2,
        alt="Landings of flies for seven horses under a black, a white and a striped coat. On the coat every line falls"
            " to between 1 and 11 for the striped coat. On the bare head the numbers are lower and one value is missing.")
def zebra_coats(a, b):
    panel(a, "land")
    a.caption = "on the coat"
    panel(b, "land_head")
    b.caption = "on the bare head"
