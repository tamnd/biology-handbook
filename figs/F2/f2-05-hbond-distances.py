"""F2, Chapter 5, fig:hbond-distances. A dot plot of the 32 Watson-Crick hydrogen-bond lengths measured in Protein
Data Bank entry 1BNA, split into two rows by the atoms at each end (N-N and N-O). A line marks the mean."""

import csv
from pathlib import Path

import numpy as np

from _f2_05 import CODE, w  # noqa: F401
from bhb.figlib import figure

DATA = Path(__file__).resolve().parents[2] / "data" / "F2" / "dna-h-bonds" / "extract" / "dna-h-bonds.csv"
X0, X1 = 0.25, 0.34


def X(nm):
    return (nm - X0) / (X1 - X0) * 10.0


@figure("f2-05-hbond-distances", size=(w(0.8), 2.6), aspect="auto",
        alt="A dot plot of 32 hydrogen-bond lengths measured in entry 1BNA. The horizontal axis is length in"
            " nanometres from 0.25 to 0.34. The dots are split into two rows by bond type: nitrogen to nitrogen, and"
            " nitrogen to oxygen. Both rows cluster near 0.28 nanometres. A vertical line marks the mean near 0.28"
            " nanometres.")
def hbond_distances(c):
    rows = list(csv.DictReader(open(DATA, encoding="utf-8")))
    nm = [float(r["length_nm"]) for r in rows]
    bt = [r["bond_type"] for r in rows]

    # axis
    c.segment((0, -0.3), (10, -0.3), color="ink", width=1.0)
    for v in (0.26, 0.28, 0.30, 0.32, 0.34):
        c.segment((X(v), -0.42), (X(v), -0.3), color="ink", width=0.8)
        c.text((X(v), -0.5), f"{v:.2f}", pos="below", size="footnotesize", color="mutedtext")
    c.text((5, -1.0), "bond length / nm", pos="below", size="footnotesize", color="mutedtext")

    rng = np.random.default_rng(3)
    rowy = {"N-N": 1.6, "N-O": 0.4}
    for row_name, lab in (("N-N", "N\u2013N"), ("N-O", "N\u2013O")):
        y0 = rowy[row_name]
        c.text((-0.4, y0), lab, pos="left", size="footnotesize", color="mutedtext")
        for v, b in zip(nm, bt):
            if b == row_name:
                c.point((X(v), y0 + rng.uniform(-0.18, 0.18)), color="dna", r=1.8)

    mean = sum(nm) / len(nm)
    c.segment((X(mean), -0.3), (X(mean), 2.1), color="accent", width=1.2, dash="dashed")
    c.text((X(mean), 2.15), f"mean {mean:.3f} nm", pos="above", size="footnotesize", color="accent")
