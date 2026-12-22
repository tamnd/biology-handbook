"""C1, Chapter 2, fig:data-lab-plot. The longest length of sixteen cells on one line of powers of ten."""

import csv
from pathlib import Path

import numpy as np

from bhb.figlib import FULL, figure
from bhb.figlib import physics as ph

from _c1_02 import CODE, KEY, lg  # noqa: F401

DATA = Path(__file__).resolve().parents[2] / "data" / "C1" / "cell-sizes" / "extract" / "cell-sizes.csv"
XEXP = [0, 1, 2, 3, 4, 5, 6]
XLAB = [r"1\,\mu\mathrm{m}", r"10\,\mu\mathrm{m}", r"100\,\mu\mathrm{m}", r"1\,\mathrm{mm}", r"1\,\mathrm{cm}",
        r"10\,\mathrm{cm}", r"1\,\mathrm{m}"]
# shorter names for the crowded line
SHORT = {"cancer cell of the bowel": "cancer cell", "giant sulfur bacterium of Namibia": "Namibia bacterium",
         "giant sulfur bacterium of Guadeloupe": "Guadeloupe bacterium", "motor nerve cell": "nerve cell",
         "baker's yeast": "yeast", "mouse red blood cell": "mouse red cell",
         "human red blood cell": "human red cell", "elephant red blood cell": "elephant red cell",
         "onion skin cell": "onion cell", "giant sulfur bacterium": "giant bacterium"}


def marker(c, p, shape):
    """A small sign of the shape of a cell at the drawing point p: ball, flat, rod or thread, box."""
    dx, dy = 0.08, 0.11
    if shape == "ball":
        c.point(p, color="ink", r=2.2)
    elif shape in ("disc", "flat"):
        c.path([p - (dx, 0), p + (dx, 0)], color="ink", width=2.6)
    elif shape == "box":
        c.polygon([p + (-dx, -dy), p + (dx, -dy), p + (dx, dy), p + (-dx, dy)], color="ink", width=0.8)
    else:      # rod or thread
        c.path([p - (0, dy), p + (0, dy)], color="ink", width=2.0)


def spread(xs, gap, lo, hi):
    """Shift label positions apart to at least `gap`, keep their order, hold them inside (lo, hi)."""
    out = list(xs)
    for i in range(1, len(out)):
        out[i] = max(out[i], out[i - 1] + gap)
    if out[-1] > hi:
        shift = out[-1] - hi
        out = [x - shift for x in out]
    out[0] = max(out[0], lo)
    for i in range(1, len(out)):
        out[i] = max(out[i], out[i - 1] + gap)
    return out


@figure("c1-02-data-lab-plot", size=(FULL, 3.2), aspect="auto",
        alt="Sixteen cells as points on a line with powers of ten, from 4 micrometres to 1 metre. Round cells "
            "have one sign and long cells another. Most points stand between 4 and 100 micrometres. The frog "
            "egg cell, the two giant bacteria, the stonewort, the nerve cell and the seaweed stand far to the "
            "right.")
def data_lab_plot(c):
    rows = []
    with open(DATA, encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            rows.append((r["cell"], r["shape"], float(r["length_um"])))
    assert len(rows) == 16
    rows.sort(key=lambda t: t[2])
    f = ph.Frame(c, (0, 6), (-3.1, 3.1))
    c.path([f(-0.15, 0), f(6.35, 0)], color="ink", width=0.9, arrow="->")
    for e, lab in zip(XEXP, XLAB):
        c.tick(f(e, 0), (0, 1))
        c.label(f(e, 0), lab, pos="below", size="footnotesize", gap=2.4, tick=True)
    c.label(f(6.35, 0), "longest length", pos="below right", gap=7, math=False)
    # the two cells of 1 m share a point: shift one up and one down
    nudges, ymark = {}, {}
    ones = [name for name, _, L in rows if L >= 1e6]
    for i, name in enumerate(ones):
        nudges[name] = 0.33 if i == 0 else -0.33
    # four tiers: above and below the line, each with an inner and an outer row
    slots = [[], [], [], []]        # above-inner, below-inner, above-outer, below-outer
    for i, (name, shape, L) in enumerate(rows):
        x = lg(L)
        marker(c, f(x, nudges.get(name, 0.0)), shape)
        slots[(i % 2) + 2 * ((i // 2) % 2)].append((x, SHORT.get(name, name)))
    tiers = {0: (1.15, 1), 1: (-1.15, -1), 2: (2.35, 1), 3: (-2.35, -1)}
    for s, group in enumerate(slots):
        ylab, side = tiers[s]
        xs = spread([x for x, _ in group], 1.5, 0.1, 5.9)
        for (x0, name), nx in zip(group, xs):
            c.path([f(x0, side * 0.16), f(nx, ylab - side * 0.33)], color="muted", width=0.4)
            c.text(f(nx, ylab), name, pos="center", size="scriptsize")
