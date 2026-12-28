"""C1, Chapter 13, fig:human-karyotype. The 46 human chromosomes as 23 pairs, ordered by length: pairs 1 to 22, then
the sex pair X and Y. This layout is called a karyotype. Each chromosome is drawn as a joined X of two sister
chromatids, with a few darker bands. The relative lengths follow the published human ideogram, not a figure of a
paper. A drawing of our own, schematic; the pattern is to scale within the figure, but not to the real size of a cell."""

import numpy as np

from _c1_kit import KARYOTYPE, inches, rod
from bhb.figlib import figure
from _c1_13 import CHROMO, pair


BAND = f"{CHROMO}!60!black"   # a darker band of the chromosome

CODE = "C1"

# Relative length of each chromosome, chromosome 1 set to 1.0 (human ideogram). X and Y last.
REL = {
    "1": 1.00, "2": 0.97, "3": 0.80, "4": 0.77, "5": 0.73, "6": 0.69, "7": 0.64, "8": 0.59,
    "9": 0.57, "10": 0.55, "11": 0.54, "12": 0.53, "13": 0.46, "14": 0.43, "15": 0.41, "16": 0.36,
    "17": 0.33, "18": 0.31, "19": 0.24, "20": 0.25, "21": 0.18, "22": 0.19, "X": 0.62, "Y": 0.23,
}
PAIRS = 23
assert 2 * (len(REL) - 2) + 2 == 46 and PAIRS == 23   # 22 autosome pairs make 44, plus X and Y, is 46 in 23 pairs

COLS = 8
HMAX = 1.3        # the half height of the longest chromosome


@figure("c1-13-human-karyotype", size=(4.81, 3.2),
        alt="Forty-six human chromosomes laid out as a karyotype: 23 pairs ordered by length. Pairs 1 to 22 run from "
            "the longest, pair 1, to the short pairs 21 and 22, then the sex pair X and Y. Each chromosome is drawn as "
            "a joined X of two sister chromatids with a few darker bands. The two members of each pair sit side by "
            "side and match in length, except the last pair, where X is long and Y is short.")
def human_karyotype(c):
    inches(c, 4.81, 3.2)
    rows = [("1", "2", "3", "4", "5", "6"), ("7", "8", "9", "10", "11", "12"),
            ("13", "14", "15", "16", "17", "18"), ("19", "20", "21", "22", "X", "Y")]
    foot = (2.42, 1.6, 0.87, 0.24)
    scale = 0.64 / 248                                   # inches for one million base pairs
    for y0, row in zip(foot, rows):
        for k, key in enumerate(row):
            long, waist = KARYOTYPE[key]
            x, high = 0.4 + 0.78 * k, long * scale
            x += {"X": 0.2, "Y": -0.2}.get(key, 0)
            rng = np.random.RandomState(sum(map(ord, key)) * 7)
            cuts = np.sort(rng.uniform(0.04, 0.96, max(4, long // 14)))
            bands = [(a, b) for a, b in zip(cuts[::2], cuts[1::2])]
            for dx in ((-0.13, 0.13) if key not in "XY" else (0,)):   # two of each pair, but one X and one Y
                for s in (-1, 1):                                     # two sister chromatids
                    rod(c, (x + dx + s * 0.04, y0 + high / 2), high, 0.08, waist / long, bands, width=0.5)
                w = y0 + high * (1 - waist / long)
                c.segment((x + dx - 0.035, w), (x + dx + 0.035, w), color=CHROMO, width=1.6)
            c.text((x, y0 - 0.1), key, pos="center", size="footnotesize")
