"""C1, Chapter 3, fig:genome-ruler. Six genomes on a ruler of powers of ten, from the data set cell-plans."""

from _c1_kit import inches
import csv
import math
import os

from bhb.figlib import WIDE, figure

import _c1_03 as k

CODE = "C1"

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
TABLE = os.path.join(ROOT, "data", "C1", "cell-plans", "extract", "cell-plans.csv")

# The six that the text names, with the words it uses for the size, the key of the source,
# the row of the words and their side: the rows fall to the right, so no words cross a stem.
SHOW = [
    ("mycoplasmoides-genitalium", "Mycoplasma 580,070", k.BACTERIA, 6, "right"),
    ("haloferax-volcanii", "Haloferax 4.01 million", k.ARCHAEA, 5, "right"),
    ("escherichia-coli", "E. coli 4,639,221", k.BACTERIA, 4, "right"),
    ("saccharomyces-cerevisiae", "yeast 12 million", k.EUKARYA, 3, "right"),
    ("homo-sapiens", "human 3.055 billion", k.EUKARYA, 1, "left"),
    ("tmesipteris-oblanceolata", "fork fern 160 billion", k.EUKARYA, 2, "left"),
]
EXPECT = {"mycoplasmoides-genitalium": 580070, "haloferax-volcanii": 4013450, "escherichia-coli": 4639221,
          "saccharomyces-cerevisiae": 12068000, "homo-sapiens": 3055000000, "tmesipteris-oblanceolata": 160450000000}


def read_genomes():
    with open(TABLE, newline="", encoding="utf-8") as fh:
        rows = {r["organism"]: int(r["genome_bp"]) for r in csv.DictReader(fh)}
    for key, bp in EXPECT.items():
        assert rows[key] == bp, (key, rows[key], bp)
    return rows


@figure("c1-03-genome-ruler", size=(4.75, 2.7), alt="A horizontal ruler in powers of ten from one hundred thousand to one trillion base pairs. The three "
            "prokaryotes, Mycoplasma, Haloferax and E. coli, cluster near the left. The eukaryotes, yeast, human and a "
            "fork fern, spread far to the right, up to 160 billion base pairs.")
def genome_ruler(c):
    rows = read_genomes()
    inches(c, 4.75, 2.7)
    lo, hi = 5, 12
    X0, STEP, FOOT, ROW = 0.15, 0.6, 0.55, 0.24
    c.segment((X0 - 0.1, FOOT), (X0 + STEP * (hi - lo) + 0.2, FOOT), color="ink", width=0.6, arrow="->")
    for e in range(lo, hi + 1):
        x = X0 + STEP * (e - lo)
        c.segment((x, FOOT), (x, FOOT - 0.06), color="ink", width=0.5)
        c.label((x, FOOT - 0.06), rf"10^{{{e}}}", pos="below", size="footnotesize", tick=True)
    c.text((X0 + STEP * (hi - lo) + 0.2, 0.0), "base pairs", pos="above left", color="muted", gap=0)
    for key, words, colour, row, pos in SHOW:
        x, y = X0 + STEP * (math.log10(rows[key]) - lo), FOOT + ROW * row
        c.segment((x, FOOT), (x, y), color=colour, width=0.6, dash="dashed")
        if colour == k.EUKARYA:
            c.point((x, y), color=colour, r=2.6)
        else:
            s = 0.04
            c.polygon([(x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s, y + s)], color=colour, width=1.0, fill=colour)
        c.text((x, y), words, pos=pos, color=colour, gap=5)
    top = FOOT + ROW * 6 + 0.17
    c.brace((X0 + STEP * 0.6, top), (X0 + STEP * 1.8, top), "prokaryotes", color="muted", math=False)
    c.brace((X0 + STEP * 1.95, top), (X0 + STEP * 6.4, top), "eukaryotes", color="muted", math=False)
