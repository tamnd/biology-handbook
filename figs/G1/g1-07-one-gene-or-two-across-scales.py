"""G1, Chapter 7, fig:one-gene-or-two-across-scales. The gene at four scales, from the single base pair up to the

map of the chromosome. The base pair is the muton and recon; a few base pairs make a site; many sites in a line make
one cistron, the functional gene of the complementation test; many cistrons in a row make the genetic map. The same
gene is read at every scale.
"""

from _g1_07 import CODE, cross_mark, tick_mark, w  # noqa: F401
from bhb.figlib import figure


def ladder(c, x, y0, y1, nrungs, mark=None):
    """A short ladder-like strand with two rails from y0 to y1 and `nrungs` rungs. If `mark` is given, the rung at
    that index is drawn in the accent colour."""
    c.segment((x - 0.22, y0), (x - 0.22, y1), color="ink", width=1.0)
    c.segment((x + 0.22, y0), (x + 0.22, y1), color="ink", width=1.0)
    ys = [y0 + (i + 1) * (y1 - y0) / (nrungs + 1) for i in range(nrungs)]
    for i, ry in enumerate(ys):
        col = "accent" if mark == i else "muted"
        c.segment((x - 0.22, ry), (x + 0.22, ry), color=col, width=1.1 if mark == i else 0.8)
    return ys


@figure("g1-07-one-gene-or-two-across-scales", size=(w(1), 3.5), aspect="equal",
        alt="A ladder of four levels, drawn from bottom to top. The lowest level, the base pair, shows a single rung"
            " of a ladder-like strand with a tick, labelled one step in the chain, the muton and recon. The next"
            " level, the site, shows a short run of rungs with one marked, labelled a place that can mutate and"
            " recombine. The next level, the cistron, shows a long bar with many ticks along it and a brace, labelled"
            " one gene, one product, the functional unit. The top level, the map, shows several such bars in a row"
            " along a line, labelled genes along the chromosome. A brace on the right says the same gene, read at"
            " every scale.")
def one_gene_or_two_across_scales(c):
    def label(x, y, title, detail):
        c.text((x, y + 0.24), title, pos="right", size="footnotesize")
        c.text((x, y - 0.24), detail, pos="right", size="footnotesize", color="mutedtext")

    # level 1: the base pair, one rung
    ys = ladder(c, 2.0, 0.65, 1.2, 1)
    tick_mark(c, 2.7, ys[0], s=0.14, color="ink")
    label(3.3, 0.9, "the base pair", "one step: the muton and recon")

    # level 2: the site, a short run of rungs with one marked
    ladder(c, 2.0, 2.25, 3.15, 5, mark=2)
    label(3.3, 2.7, "the site", "a place that mutates and recombines")

    # level 3: the cistron, a long bar with many ticks
    c.rounded_rect(1.0, 4.42, 3.4, 4.58, 0.06, color="ink", width=1.0)
    for k in range(13):
        x = 1.1 + k * 0.19
        c.segment((x, 4.42), (x, 4.58), color="muted", width=0.6)
    c.brace((1.0, 4.34), (3.4, 4.34), "", math=False)
    label(3.7, 4.5, "the cistron", "one gene, one product")

    # level 4: the map, several cistrons in a row
    c.segment((0.9, 6.4), (3.7, 6.4), color="ink", width=1.0)
    for a, b in ((1.0, 1.6), (1.8, 2.4), (2.6, 3.0), (3.2, 3.6)):
        c.rounded_rect(a, 6.33, b, 6.47, 0.05, color="ink", width=0.9, fill="light")
    label(3.9, 6.4, "the map", "genes along the chromosome")

    c.brace((8.6, 0.4), (8.6, 6.9), "the same gene, read at every scale", math=False)
