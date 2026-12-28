"""A1, Chapter 7, fig:a1-07-coil-shapes (04). Eight shells of the coil model, drawn from sims/A1/coil/out/centre.csv."""

import csv

import numpy as np

from _a1_07 import CODE, OUT, SHADE, say, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.40
ROWS = [("flat coil", "2; 0.4; 0"), ("open flat coil", "2; 0.7; 0"), ("nautilus-like", "3; 0.05; 0"), ("ear-shell-like", "20; 0.05; 0.5"),
        ("garden-snail-like", "2; 0.1; 1.5"), ("tower", "1.25; 0.05; 6"), ("loose corkscrew", "1.3; 0.6; 6"), ("clam-like", "10000; 0; 0.3")]
ABOVE = {"flat coil", "open flat coil", "nautilus-like", "ear-shell-like", "clam-like"}


def centres():
    got = {}
    with open(OUT + "centre.csv", encoding="utf-8") as fh:
        for r in csv.DictReader(x for x in fh if not x.startswith("#")):
            got.setdefault(r["shell"], []).append([float(r[k]) for k in ("x", "y", "z", "tube_radius")])
    return {k: np.array(v) for k, v in got.items()}


def draw(c, rows, above, x, y, wide, high):
    """The tube as a chain of balls, painted from the back to the front, in the box round (x, y)."""
    if above:
        px, py, depth = rows[:, 0], rows[:, 1], np.arange(len(rows), dtype=float)
    else:
        px, py, depth = rows[:, 0], -rows[:, 2], -rows[:, 1]
    r = rows[:, 3]
    x0, x1, y0, y1 = (px - r).min(), (px + r).max(), (py - r).min(), (py + r).max()
    s = min(wide / (x1 - x0), high / (y1 - y0))
    X, Y, R = x + s * (px - (x0 + x1) / 2), y + s * (py - (y0 + y1) / 2), s * r
    keep = (R > 0.006) & ((R > 0.05) | (np.arange(len(R)) % 2 == 0))
    order = [k for k in np.argsort(depth, kind="stable") if keep[k]]
    for k in order:
        c.circle((X[k], Y[k]), R[k], n=40, fill=tint("muted", 0.86), color=tint("ink", 0.35), width=0.35)
    c.circle((X[-1], Y[-1]), R[-1], n=60, fill=SHADE, color="accent", width=1.4)


@figure("a1-07-coil-shapes", size=(W, H), aspect="equal",
        alt="Eight model shells in two rows, each with its last opening in red and its three numbers W, D and T. Flat coil 2, 0.4, 0: the turns touch. Open flat coil 2, 0.7, 0: "
            "a gap between the turns. Nautilus-like 3, 0.05, 0: a wide opening and few turns. Ear-shell-like 20, 0.05, 0.5: almost all of the shell is the last turn. "
            "Garden-snail-like 2, 0.1, 1.5: a low cone. Tower 1.25, 0.05, 6: a tall cone with many turns. Loose corkscrew 1.3, 0.6, 6: turns with gaps. "
            "Clam-like 10000, 0, 0.3: a wide bowl with a small tip.")
def shapes(c):
    c.view(0, W, 0, H)
    data = centres()
    for k, (name, words) in enumerate(ROWS):
        x = 0.66 + 1.323 * (k % 4)
        y = 2.72 if k < 4 else 1.02
        draw(c, data[name], name in ABOVE, x, y, 1.12, 1.06)
        say(c, x, y - 0.68, name)
        say(c, x, y - 0.86, words)
