"""C1, Chapter 3, fig:genome-ruler. Six genomes on a ruler of powers of ten, from the data set cell-plans."""

import csv
import math
import os

from bhb.figlib import WIDE, figure

import _c1_03 as k

CODE = "C1"

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
TABLE = os.path.join(ROOT, "data", "C1", "cell-plans", "extract", "cell-plans.csv")

# The six that the text names, with the words it uses for the size, the key of the source,
# the height of the stem and the side the words sit on, so that no two labels touch.
SHOW = [
    ("mycoplasmoides-genitalium", "Mycoplasma 580,070", k.BACTERIA, 1.0, "above left"),
    ("haloferax-volcanii", "Haloferax 4.01 million", k.ARCHAEA, 2.6, "above left"),
    ("escherichia-coli", "E. coli 4,639,221", k.BACTERIA, 2.0, "above right"),
    ("saccharomyces-cerevisiae", "yeast 12 million", k.EUKARYA, 1.5, "above right"),
    ("homo-sapiens", "human 3.055 billion", k.EUKARYA, 1.0, "above left"),
    ("tmesipteris-oblanceolata", "fork fern 160 billion", k.EUKARYA, 1.7, "above right"),
]
EXPECT = {"mycoplasmoides-genitalium": 580070, "haloferax-volcanii": 4013450, "escherichia-coli": 4639221,
          "saccharomyces-cerevisiae": 12068000, "homo-sapiens": 3055000000, "tmesipteris-oblanceolata": 160450000000}


def read_genomes():
    with open(TABLE, newline="", encoding="utf-8") as fh:
        rows = {r["organism"]: int(r["genome_bp"]) for r in csv.DictReader(fh)}
    for key, bp in EXPECT.items():
        assert rows[key] == bp, (key, rows[key], bp)
    return rows


@figure("c1-03-genome-ruler", size=(WIDE, 2.4), aspect="auto",
        alt="A horizontal ruler in powers of ten from one hundred thousand to one trillion base pairs. The three "
            "prokaryotes, Mycoplasma, Haloferax and E. coli, cluster near the left. The eukaryotes, yeast, human and a "
            "fork fern, spread far to the right, up to 160 billion base pairs.")
def genome_ruler(c):
    rows = read_genomes()
    lo, hi = 5, 12
    for e in range(lo, hi + 1):
        x = e - lo
        c.segment((x, 0), (x, -0.2), color="ink", width=0.5)
        c.label((x, -0.2), rf"10^{{{e}}}", pos="below", size="footnotesize", tick=True)
    c.segment((-0.3, 0), (hi - lo + 0.3, 0), color="ink", width=0.6, arrow="->")
    c.text((hi - lo + 0.3, 0), "base pairs", pos="below right", color="muted")
    for key, words, colour, stem, pos in SHOW:
        x = math.log10(rows[key]) - lo
        square = colour in (k.BACTERIA, k.ARCHAEA)
        c.segment((x, 0), (x, stem), color=colour, width=0.6, dash="dashed")
        if square:
            s = 0.1
            c.polygon([(x - s, stem - s), (x + s, stem - s), (x + s, stem + s), (x - s, stem + s)],
                      color=colour, width=1.0, fill=colour)
        else:
            c.point((x, stem), color=colour, r=2.6)
        c.text((x, stem), words, pos=pos, color=colour)
    c.brace((1.9, 3.2), (0.6, 3.2), "prokaryotes", color="muted", math=False)
    c.brace((2.0, 3.2), (6.3, 3.2), "eukaryotes", color="muted", math=False)
