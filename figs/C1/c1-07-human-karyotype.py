"""C1, Chapter 7, fig:human-karyotype (04-beads-fibres-and-chromosomes.md). The 46 chromosomes of one human body cell,
each a short banded rod pinched at the centromere, laid out in 23 numbered pairs from largest to smallest, the two sex
chromosomes last. Each is one folded DNA thread, most condensed here, ready for division. A drawing of our own, not a
clinical karyogram, not to scale with the rest of the chapter."""

import numpy as np

from _c1_kit import KARYOTYPE, inches, rod
from bhb.figlib import figure


CODE = "C1"


@figure("c1-07-human-karyotype", size=(4.5, 3.1),
        alt="Forty-six chromosomes in twenty-three numbered pairs from largest to smallest, in four rows, with the two "
            "sex chromosomes last. Each is a short rod with light and dark bands, pinched at one point, the centromere.")
def human_karyotype(c):
    inches(c, 4.5, 3.1)
    rows = [("1", "2", "3", "4", "5", "6"), ("7", "8", "9", "10", "11", "12"),
            ("13", "14", "15", "16", "17", "18"), ("19", "20", "21", "22", "X", "Y")]
    foot = (2.35, 1.55, 0.85, 0.24)
    scale = 0.62 / 248                                   # inches for one million base pairs
    for y0, row in zip(foot, rows):
        for k, key in enumerate(row):
            long, waist = KARYOTYPE[key]
            x, high = 0.36 + 0.73 * k, long * scale
            if key == "X":
                x += 0.2
            if key == "Y":
                x -= 0.2
            rng = np.random.RandomState(sum(map(ord, key)) * 7)
            cuts = np.sort(rng.uniform(0.04, 0.96, max(4, long // 14)))
            bands = [(a, b) for a, b in zip(cuts[::2], cuts[1::2])]
            for dx in ((-0.1, 0.1) if key not in "XY" else (0,)):   # two of each pair, but one X and one Y
                rod(c, (x + dx, y0 + high / 2), high, 0.12, waist / long, bands)
            c.text((x, y0 - 0.1), key, pos="center", size="footnotesize")
