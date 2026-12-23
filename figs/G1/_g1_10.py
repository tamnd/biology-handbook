"""Helpers shared by the figures of G1, Chapter 10, "Tetrads"."""

from bhb.figlib import tint

CODE = "G1"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def spore(c, x, y, allele, r=0.22):
    """One ascospore, a small oval. A dark spore (the first allele) is filled; a pale spore (the other) is left open."""
    fill = "accent" if allele == "A" else "white"
    c.circle((x, y), r, color="ink", width=0.9, fill=fill)


def ascus(c, x, y0, order, r=0.22, gap=0.52, pair_gap=0.14):
    """A vertical ascus: a capsule holding the spores of `order` stacked from the top down. `order` is a string of
    A and a letters. Spores are grouped in pairs (the extra mitosis doubles each meiotic product), with a small gap
    between pairs so the four products read clearly."""
    n = len(order)
    ys = []
    y = y0
    for i in range(n):
        ys.append(y)
        y -= gap
        if i % 2 == 1 and i != n - 1:
            y -= pair_gap
    top, bot = ys[0] + r + 0.16, ys[-1] - r - 0.16
    c.rounded_rect(x - r - 0.14, bot, x + r + 0.14, top, r + 0.14, color="muted", width=1.0)
    for yi, a in zip(ys, order):
        spore(c, x, yi, a, r=r)
    return ys


def chromatids(c, x, y, top_allele, crossed, s=1.0):
    """A small sketch of one pair of homologues at the start of meiosis: two sister chromatids each, with the
    centromere as a dot and the gene's allele as a mark near the far end. When `crossed` is true a short cross mark
    shows a crossover between the gene and the centromere on the inner chromatids."""
    dx = 0.30 * s
    length = 1.1 * s
    bot = top_allele
    other = "a" if top_allele == "A" else "A"
    for side, allele in ((-1, top_allele), (1, other)):
        cx = x + side * 0.55 * s
        for k in (-1, 1):
            xx = cx + k * dx * 0.5
            c.segment((xx, y - length / 2), (xx, y + length / 2), color="ink", width=1.1)
        # centromere dot joining the two sisters, near the bottom
        c.circle((cx, y - length / 2 + 0.12 * s), 0.07 * s, color="ink", width=0.8, fill="ink")
        # the allele mark near the top of each sister
        fill = "accent" if allele == "A" else "white"
        for k in (-1, 1):
            xx = cx + k * dx * 0.5
            c.circle((xx, y + length / 2 - 0.12 * s), 0.07 * s, color="ink", width=0.8, fill=fill)
    if crossed:
        xm = x
        c.segment((xm - 0.12 * s, y + 0.02 * s), (xm + 0.12 * s, y + 0.20 * s), color="ink", width=1.3)
        c.segment((xm - 0.12 * s, y + 0.20 * s), (xm + 0.12 * s, y + 0.02 * s), color="ink", width=1.3)


def four_spore_cluster(c, x, y, alleles_a, alleles_b, r=0.19, d=0.26):
    """A yeast tetrad: four spores in a round ascus, each marked for two genes. `alleles_a` and `alleles_b` are
    four-letter strings for gene A and gene B. Gene A is the upper mark (filled or open), gene B the lower mark."""
    c.circle((x, y), 0.72, color="muted", width=1.0)
    spots = [(x - d, y + d), (x + d, y + d), (x - d, y - d), (x + d, y - d)]
    for (sx, sy), a, b in zip(spots, alleles_a, alleles_b):
        c.circle((sx, sy), r, color="ink", width=0.8, fill="white")
        fa = "accent" if a == "A" else "white"
        fb = "ink" if b == "B" else "white"
        c.circle((sx, sy + 0.07), 0.055, color="ink", width=0.7, fill=fa)
        c.rounded_rect(sx - 0.055, sy - 0.12, sx + 0.055, sy - 0.02, 0.025, color="ink", width=0.7, fill=fb)
