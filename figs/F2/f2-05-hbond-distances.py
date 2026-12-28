"""F2, Chapter 5, fig:hbond-distances. A dot plot of the 32 Watson-Crick hydrogen-bond lengths measured in Protein
Data Bank entry 1BNA, split into two rows by the atoms at each end (N-N and N-O). A line marks the mean."""

import csv

from _f2_05 import CODE, w
from bhb.figlib import figure

from pathlib import Path

import numpy as np

DATA = Path(__file__).resolve().parents[2] / "data" / "F2" / "dna-h-bonds" / "extract" / "dna-h-bonds.csv"


def X(nm):
    """Inches along the axis, from 0.25 to 0.34 nm."""
    return (nm - 0.25) / 0.09 * 3.4


@figure("f2-05-hbond-distances", size=(w(0.8), 2.0),
        alt="A dot plot of 32 hydrogen-bond lengths measured in entry 1BNA. The horizontal axis is length in"
            " nanometres from 0.25 to 0.34. The dots are split into two rows by bond type: nitrogen to nitrogen, and"
            " nitrogen to oxygen. Both rows cluster near 0.28 nanometres. A vertical line marks the mean at about"
            " 0.28 nanometres.")
def hbond_distances(c):
    rows = list(csv.DictReader(open(DATA, encoding="utf-8")))
    nm = [float(r["length_nm"]) for r in rows]
    c.segment((0, 0), (3.4, 0), width=1.0)
    for k in range(10):
        c.segment((X(0.25 + k / 100), 0), (X(0.25 + k / 100), -0.05), width=0.8)
        if k % 2:
            c.text((X(0.25 + k / 100), -0.06), f"{0.25 + k / 100:.2f}", pos="below", gap=1)
    c.text((1.7, -0.25), "bond length / nm", pos="below")
    rng = np.random.default_rng(3)
    for name, y in (("N-N", 1.0), ("N-O", 0.42)):
        c.text((-0.08, y), name.replace("-", "\u2013"), pos="left")
        for v, r in zip(nm, rows):
            if r["bond_type"] == name:
                c.point((X(v), y + rng.uniform(-0.13, 0.13)), r=1.8)
    mean = sum(nm) / len(nm)
    c.segment((X(mean), 0), (X(mean), 1.3), color="accent", width=1.2, dash="dashed")
    c.text((X(mean), 1.3), f"mean {mean:.3f} nm", pos="above", color="accent", gap=1)
