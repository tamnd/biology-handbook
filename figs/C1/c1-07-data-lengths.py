"""C1, Chapter 7, fig:data-lengths (07-lab.md). The DNA thread length of one set of chromosomes, on a line of powers
of ten from 1 mm to 100 m. E. coli near 1.6 mm, yeast near 4 mm, the worm C. elegans near 33 mm, rice near 132 mm,
human near 1.0 m, and the fork fern near 55 m. Lengths are genome size (one set) times 0.34 nm, read from numbers.yaml.
The fern holds about fifty times the human length, so DNA amount does not track complexity. A chart of our own."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_07 import DNA, SKIN, read_genomes, thread_length_m

CODE = "C1"

_g = read_genomes()
MM = {k: thread_length_m(v) * 1000 for k, v in _g.items()}
assert abs(MM["ecoli-genome"] - 1.58) < 0.05            # blattner1997
assert abs(MM["yeast-genome"] - 4.1) < 0.1              # goffeau1996
assert abs(MM["worm-genome"] - 33.0) < 0.5              # celegans1998
assert abs(MM["rice-genome"] - 132.0) < 1.0             # irgsp2005
assert abs(MM["human-genome"] - 1038.7) < 2.0           # nurk2022, about 1.04 m
assert abs(MM["largest-known-genome"] - 54553.0) < 50.0  # fernandez2024, about 54.6 m

POINTS = [
    ("ecoli-genome", r"\textit{E. coli}", "1.6 mm", 1),
    ("yeast-genome", "yeast", "4 mm", 0),
    ("worm-genome", r"\textit{C. elegans}", "33 mm", 1),
    ("rice-genome", "rice", "132 mm", 0),
    ("human-genome", "human", "1.0 m", 1),
    ("largest-known-genome", "fern", "55 m", 0),
]


def logx(mm):
    return np.log10(mm) * 4.2 - 10.5


def person(c, x, y, s):
    c.circle((x, y + 0.9 * s), 0.22 * s, color="muted", width=0.8)
    c.segment((x, y + 0.68 * s), (x, y + 0.2 * s), color="muted", width=0.8)
    c.segment((x, y + 0.55 * s), (x - 0.25 * s, y + 0.35 * s), color="muted", width=0.8)
    c.segment((x, y + 0.55 * s), (x + 0.25 * s, y + 0.35 * s), color="muted", width=0.8)
    c.segment((x, y + 0.2 * s), (x - 0.2 * s, y), color="muted", width=0.8)
    c.segment((x, y + 0.2 * s), (x + 0.2 * s, y), color="muted", width=0.8)


@figure("c1-07-data-lengths", size=(4.7, 2.5),
        alt="A line of powers of ten from one millimetre to one hundred metres. Six points: E. coli near 1.6 mm, "
            "yeast near 4 mm, the worm C. elegans near 33 mm, rice near 132 mm, human near 1.0 m marked with a faint "
            "human figure, and the fork fern near 55 m. The fern is about fifty times the human length.")
def data_lengths(c):
    c.segment((-11.0, 0), (11.0, 0), color="ink", width=1.0)
    for p, lab in ((0, "1 mm"), (1, "1 cm"), (2, "10 cm"), (3, "1 m"), (4, "10 m"), (5, "100 m")):
        x = p * 4.2 - 10.5
        c.segment((x, -0.18), (x, 0.18), color="ink", width=0.9)
        c.text((x, -0.35), lab, pos="below", color="muted", size="footnotesize")
    for key, name, val, up in POINTS:
        x = logx(MM[key])
        c.point((x, 0), color=DNA, r=3.0)
        hi = 2.3 if up else 1.25
        c.segment((x, 0.15), (x, hi - 0.35), color="muted", width=0.5)
        if key == "human-genome":
            person(c, x - 0.9, 0.5, 0.8)
        c.text((x, hi), name, pos="above")
        c.text((x, hi - 0.55), val, pos="above", color="muted", size="footnotesize")
