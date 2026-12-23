"""Helpers shared by the figures of G1, Chapter 9, "Three genes at once"."""

import math

from bhb.figlib import tint  # noqa: F401

CODE = "G1"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)

# A mutant allele is a filled dot in the accent colour; a wild-type allele is an open dot.
MUT = "accent"
WILD = "white"


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def chrom(c, x0, x1, y, states, labels=None, r=0.11, bar="ink", width=2.0):
    """A chromosome drawn as a horizontal bar from x0 to x1 at height y, with one locus dot for each state. A True
    state is a filled (mutant) dot, a False state is an open (wild-type) dot. The loci are spread evenly along the
    bar. With `labels` the dots are named below the bar."""
    c.segment((x0, y), (x1, y), color=bar, width=width)
    n = len(states)
    xs = [x0 + (x1 - x0) * (k + 1) / (n + 1) for k in range(n)]
    for k, (xk, st) in enumerate(zip(xs, states)):
        c.circle((xk, y), r, color="ink", width=1.0, fill=(MUT if st else WILD))
        if labels is not None:
            c.text((xk, y - 0.26), labels[k], pos="below", size="footnotesize", math=True)
    return xs


def bar(c, x, y0, y1, width, fill="accent", edge="ink"):
    """A vertical bar from y0 to y1, centred on x."""
    c.polygon([(x - width / 2, y0), (x + width / 2, y0), (x + width / 2, y1), (x - width / 2, y1)],
              fill=fill, color=edge, width=0.8)


def scissors(c, x, y, s=0.14, color="accent"):
    """A small cross that marks where a crossover falls between two chromosomes."""
    c.segment((x - s, y - s), (x + s, y + s), color=color, width=1.3)
    c.segment((x - s, y + s), (x + s, y - s), color=color, width=1.3)


def haldane(d):
    """Haldane's map function: the recombination fraction at map distance d (in Morgans), with no interference."""
    return 0.5 * (1.0 - math.exp(-2.0 * d))


def kosambi(d):
    """Kosambi's map function: the recombination fraction at map distance d (in Morgans), with interference that
    falls with distance."""
    return 0.5 * math.tanh(2.0 * d)
