"""C1, Chapter 7, fig:human-karyotype (04-beads-fibres-and-chromosomes.md). The 46 chromosomes of one human body cell,
each a short banded rod pinched at the centromere, laid out in 23 numbered pairs from largest to smallest, the two sex
chromosomes last. Each is one folded DNA thread, most condensed here, ready for division. A drawing of our own, not a
clinical karyogram, not to scale with the rest of the chapter."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_07 import DNA

CODE = "C1"


def chrom(c, x, ymid, h, cen, w, nbands):
    """One chromosome: a banded rod of height h, pinched at the centromere (cen from the top)."""
    top, bot = ymid + h / 2, ymid - h / 2
    cy = top - cen * h
    c.rounded_rect(x - w / 2, bot, x + w / 2, top, w / 2, fill=tint(DNA, 0.55), color=DNA, width=0.7)
    rng = np.random.RandomState(nbands * 7 + int(h * 10))
    y = bot + 0.12
    while y < top - 0.12:
        step = 0.14 + 0.1 * rng.rand()
        if rng.rand() < 0.5 and abs(y + step / 2 - cy) > 0.12:
            c.rounded_rect(x - w / 2 + 0.02, y, x + w / 2 - 0.02, min(y + step, top - 0.12), 0.04,
                           fill=tint(DNA, 0.1), color=None)
        y += step
    for sx in (-1, 1):                       # the centromere pinch
        c.circle((x + sx * w / 2, cy), 0.11, fill="white", color=None)
    c.rounded_rect(x - w / 2, bot, x + w / 2, top, w / 2, fill=None, color=DNA, width=0.7)


@figure("c1-07-human-karyotype", size=(4.25, 3.0),
        alt="Forty-six chromosomes in twenty-three numbered pairs from largest to smallest, in four rows, with the two "
            "sex chromosomes last. Each is a short rod with light and dark bands, pinched at one point, the centromere.")
def human_karyotype(c):
    rows = [list(range(1, 7)), list(range(7, 13)), list(range(13, 19)), [19, 20, 21, 22, "X", "Y"]]
    ygap, yrow0 = 2.9, 4.2
    heights = {i: 2.3 - 0.07 * i for i in range(1, 23)}
    heights["X"], heights["Y"] = 1.75, 0.95
    cens = {i: 0.3 + 0.2 * ((i * 3) % 5) / 4 for i in range(1, 23)}
    cens["X"], cens["Y"] = 0.4, 0.28
    for r, row in enumerate(rows):
        ymid = yrow0 - r * ygap
        for k, key in enumerate(row):
            gx = (k - (len(row) - 1) / 2) * 2.6
            h = heights[key]
            for sx in (-0.5, 0.5):           # the two of the pair
                chrom(c, gx + sx, ymid, h, cens[key], 0.42, (k + 1) * (r + 2))
            c.text((gx, ymid - 1.35), str(key), pos="below", size="footnotesize")
