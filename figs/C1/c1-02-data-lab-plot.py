"""C1, Chapter 2, fig:data-lab-plot. The longest length of sixteen cells on one line of powers of ten."""

from _c1_kit import inches, lines
import csv
from pathlib import Path

import numpy as np
from _c1_02 import CODE, lg  # noqa: F401
from bhb.figlib import FULL, figure

DATA = Path(__file__).resolve().parents[2] / "data" / "C1" / "cell-sizes" / "extract" / "cell-sizes.csv"
XEXP = [0, 1, 2, 3, 4, 5, 6]
XLAB = [r"1\,\mu\mathrm{m}", r"10\,\mu\mathrm{m}", r"100\,\mu\mathrm{m}", r"1\,\mathrm{mm}", r"1\,\mathrm{cm}",
        r"10\,\mathrm{cm}", r"1\,\mathrm{m}"]
# cell: the short name, its place in inches, its row (1 and 2 above the line, -1 and -2 below it), and how far the
# mark stands above the line. The two cells of 1 m share a point: one stands on the line and one a little below.
PLACES = {
    "bacterium": ("bacterium", 0.32, 1, 0.0),
    "baker's yeast": ("yeast", 0.45, -1, 0.0),
    "mouse red blood cell": ("mouse\\\\red cell", 0.62, 2, 0.0),
    "human red blood cell": ("human\\\\red cell", 0.98, -1, 0.0),
    "elephant red blood cell": ("elephant\\\\red cell", 1.1, 1, 0.0),
    "cancer cell of the bowel": ("cancer\\\\cell", 1.46, 2, 0.0),
    "HeLa cell": ("HeLa\\\\cell", 1.5, -1, 0.0),
    "cheek cell": ("cheek\\\\cell", 1.75, 1, 0.0),
    "human egg": ("human\\\\egg", 1.98, -1, 0.0),
    "onion skin cell": ("onion\\\\cell", 2.12, 1, 0.0),
    "giant sulfur bacterium of Namibia": ("Namibia\\\\bacterium", 2.55, 2, 0.0),
    "frog egg": ("frog\\\\egg", 2.66, -1, 0.0),
    "giant sulfur bacterium of Guadeloupe": ("Guadeloupe\\\\bacterium", 3.25, 1, 0.0),
    "stonewort cell": ("stonewort\\\\cell", 4.02, 1, 0.0),
    "seaweed": ("seaweed", 4.78, 1, 0.0),
    "motor nerve cell": ("nerve\\\\cell", 4.65, -1, -0.12),
}


def marker(c, p, shape):
    """A small sign of the shape of a cell at p: a disc for a ball, a flat bar, a box, an upright rod or thread."""
    dx, dy = 0.05, 0.05
    if shape == "ball":
        c.circle(p, 0.036, color="ink", width=0.6, fill="ink")
    elif shape in ("disc", "flat"):
        c.path([p - (dx, 0), p + (dx, 0)], color="ink", width=2.6)
    elif shape == "box":
        c.polygon([p + (-dx, -dy), p + (dx, -dy), p + (dx, dy), p + (-dx, dy)], color="ink", width=0.8, fill="white")
    else:      # rod or thread
        c.path([p - (0, 0.07), p + (0, 0.07)], color="ink", width=2.0)


@figure("c1-02-data-lab-plot", size=(FULL, 2.9), aspect="auto",
        alt="Sixteen cells as points on a line with powers of ten, from 4 micrometres to 1 metre. Round cells "
            "have one sign and long cells another. Most points stand between 4 and 100 micrometres. The frog "
            "egg cell, the two giant bacteria, the stonewort, the nerve cell and the seaweed stand far to the "
            "right.")
def data_lab_plot(c):
    rows = []
    with open(DATA, encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            rows.append((r["cell"], r["shape"], float(r["length_um"])))
    assert len(rows) == 16 and {r[0] for r in rows} == set(PLACES)
    inches(c, FULL, 2.9)
    y = 1.42

    def at(e):
        return 0.22 + 0.76 * e
    c.path([(0.1, y), (5.12, y)], color="ink", width=0.9, arrow="->")
    for e, lab in zip(XEXP, XLAB):
        c.tick((at(e), y), (0, 1), length=5)
        c.label((at(e), 0.02), lab, pos="above", size="footnotesize", tick=True)
        c.path([(at(e), 0.22), (at(e), 0.7)], color="light", width=0.6, dash="dashed", layer=0)
    c.text((5.12, 2.72), "longest length", pos="left", color="muted")
    for cell, shape, size in rows:
        words, x, row, up = PLACES[cell]
        p = np.array([at(lg(size)), y + up])
        marker(c, p, shape)
        s = 1 if row > 0 else -1
        edge = y + s * (0.36 if abs(row) == 1 else 0.82)        # where the words of the row begin
        knee = y + s * 0.24
        way = [p + (0, 0.07 * s), (p[0], knee), (x, edge)] if abs(row) == 1 else \
            [p + (0, 0.07 * s), (p[0], knee), (x, knee + 0.14 * s), (x, edge)]
        c.path(way, color="muted", width=0.5)
        lines(c, (x, edge + 0.01 * s), words, pos="above" if s > 0 else "below", size="footnotesize")
