"""L1, Chapter 11, fig:l1-11-rice-web (01-a-web-in-a-rice-field.md). The web of a young rice field after Radermacher and
others (2020): three things at the bottom, midges and planthoppers in the middle, three spiders at the top."""

import numpy as np

from _l1_11 import CODE, algae, hopper, larva, letter, midge, rice, say, spider, straw, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.6


def sheet(c, x, y, s):
    """A flat sheet of silk with the small spider that sits under it."""
    t = np.linspace(-0.5, 0.5, 9)
    for v in (0.0, 0.05, 0.10):
        c.path([(x + u * s, y + (v - 0.10 * (1 - (2 * u) ** 2)) * s) for u in t], color="muted", width=0.6)
    for u in t[::2]:
        c.segment((x + u * s, y - 0.10 * (1 - (2 * u) ** 2) * s), (x + u * s * 0.9, y + 0.20 * s), color="muted", width=0.5)


@figure("l1-11-rice-web", size=(W, H), aspect="equal",
        alt="A food web in a rice field. At the bottom old straw (D), algae (P) and a rice plant (P). In the middle a midge larva and a grown midge (H), and a planthopper on the rice (H)."
            " At the top three spiders (C). Arrows lead from straw and algae to the larva, from rice to the planthopper, and from midge and planthopper to each spider.")
def rice_web(c):
    c.view(0, W, 0, H)
    # the bottom of the web
    straw(c, 0.90, 0.60, 0.95)
    algae(c, 2.30, 0.60, 0.78)
    rice(c, 4.25, 0.34, 0.92, stems=8)
    for x, words in ((0.90, "old straw"), (2.30, "algae"), (4.25, "rice plant")):
        say(c, x, 0.14, words)
    letter(c, 0.18, 0.62, "D")
    letter(c, 2.86, 0.62, "P")
    letter(c, 3.62, 0.62, "P")
    # the middle
    larva(c, 1.52, 1.66, 0.62)
    midge(c, 2.72, 1.92, 0.66)
    hopper(c, 4.27, 1.72, 0.58)
    say(c, 0.66, 1.60, "midge larva")
    letter(c, 0.66, 1.84, "H")
    say(c, 2.80, 1.45, "grown midge")
    letter(c, 3.28, 1.72, "H")
    say(c, 4.86, 1.46, "planthopper")
    letter(c, 4.86, 1.72, "H")
    # the top
    sheet(c, 0.98, 3.02, 0.95)
    spider(c, 0.98, 2.84, 0.36, width=0.7)
    spider(c, 2.66, 2.96, 0.64)
    spider(c, 4.32, 2.96, 0.56, thin=True, angle=90)
    for x, words in ((0.98, "small web spider"), (2.66, "wolf spider"), (4.32, "long-jawed spider")):
        say(c, x, 3.47, words)
    for x in (0.30, 2.14, 3.88):
        letter(c, x, 3.08, "C")
    # who eats whom
    kw = dict(color="ink", width=1.1)
    c.arrow((0.98, 0.90), (1.36, 1.50), **kw)
    c.arrow((2.12, 0.92), (1.66, 1.50), **kw)
    c.arrow((4.26, 1.30), (4.26, 1.52), **kw)
    for a, b in (((2.54, 2.12), (1.28, 2.72)), ((2.68, 2.14), (2.66, 2.62)), ((2.88, 2.12), (4.08, 2.72))):
        c.arrow(a, b, **kw)
    for a, b in (((4.00, 1.88), (1.36, 2.86)), ((4.16, 1.92), (2.94, 2.70)), ((4.30, 1.92), (4.32, 2.52))):
        c.arrow(a, b, **kw)
    c.arrow((1.90, 1.72), (2.34, 1.86), color="muted", width=1.1, dash="dotted")
