"""F11, Chapter 10, fig:sample-and-file. Two roads from a leaf to a product: with the sample, and with the file. The share of
sequences with a country is from [@scholz2022], the fund from [@cbddec162; @califund2025]. The letters are invented.
"""

from _f11_10 import CODE, box, leaf, mid, sheet, store, w, words  # noqa: F401
from bhb.figlib import figure, tint


@figure("f11-10-sample-and-file", size=(w(1), 3.2), aspect="equal",
        alt="Two roads from one leaf on the left to one product on the right. The upper road, the sample, goes through a bag "
            "with a tag, a border gate and a contract. The lower road, the file, goes to a row of letters, G A T T A C "
            "A, to a store named public database, and straight on to the product; it is open to all. From the product "
            "a dashed arrow leads to a dashed box: the Cali Fund, 2025, a payment by large users. A note reads: country "
            "of origin is known for 16 of 100 sequences.")
def sample_and_file(c):
    road = dict(color="ink", width=1.4, arrow="->")
    leaf(c, 0.25, 1.72, 1.0)
    # the product: a bottle
    x = 5.03
    c.path([(x - 0.15, 1.4), (x + 0.15, 1.4), (x + 0.15, 1.82), (x + 0.06, 1.92), (x + 0.06, 2.02), (x - 0.06, 2.02),
            (x - 0.06, 1.92), (x - 0.15, 1.82)], closed=True, color="ink", width=1.0, fill="white")
    box(c, x - 0.075, 2.02, x + 0.075, 2.09, fill="ink", width=0.8)
    box(c, x - 0.15, 1.5, x + 0.15, 1.7, fill=tint("ink", 0.8), width=0.7)
    mid(c, x - 0.03, 1.25, "a product")
    # the upper road
    c.text((0.02, 3.06), "the sample", pos="right", size="small")
    c.segment((0.42, 1.92), (0.98, 2.44), **road)
    y = 2.5
    c.path([(1.08, y - 0.24), (1.46, y - 0.24), (1.42, y + 0.14), (1.12, y + 0.14)], closed=True, color="ink", width=1.0,
           fill="white")
    c.segment((1.12, y + 0.08), (1.42, y + 0.08), color="ink", width=0.8)
    leaf(c, 1.22, y - 0.07, 0.4)
    c.segment((1.42, y + 0.14), (1.55, y + 0.04), color="muted", width=0.8)
    box(c, 1.5, y - 0.1, 1.68, y + 0.04, fill="white", width=0.8)
    c.segment((1.78, y), (2.28, y), **road)
    for gx in (2.42, 2.92):
        box(c, gx - 0.035, y - 0.24, gx + 0.035, y + 0.2, fill=tint("ink", 0.6), width=0.8)
    c.path([(2.455, y + 0.02), (2.885, y + 0.02), (2.885, y + 0.08), (2.455, y + 0.08)], closed=True, color="ink", width=0.8,
           fill="white")
    c.segment((3.03, y), (3.52, y), **road)
    sheet(c, 3.76, y, 1.2)
    c.segment((3.78, y - 0.16), (3.9, y - 0.12), color="ink", width=1.2)
    c.segment((4.02, y), (4.78, 2.05), **road)
    mid(c, 1.34, y - 0.38, "a bag, a tag")
    mid(c, 2.67, y - 0.38, "a permit")
    mid(c, 3.7, y - 0.38, "terms and a share")
    # the lower road
    c.text((0.02, 0.62), "the file", pos="right", size="small")
    y = 1.05
    c.segment((0.42, 1.48), (0.98, 1.14), **road)
    for k, s in enumerate("GATTACA"):
        a = 1.08 + 0.175 * k
        box(c, a, y - 0.1, a + 0.175, y + 0.1, fill="white", width=0.8)
        c.text((a + 0.0875, y), s, pos="center", size="footnotesize")
    c.segment((2.38, y), (2.92, y), **road)
    store(c, 3.25, y, 1.0)
    c.segment((3.57, y + 0.03), (4.78, 1.52), **road)
    mid(c, 3.25, y + 0.36, "public database")
    words(c, 3.66, y - 0.1, "open to all")
    c.segment((x, 1.13), (x, 0.65), color="ink", width=1.1, dash="dashed", arrow="->")
    mid(c, 1.55, 0.36, ("country of origin is known", "for 16 of 100 sequences"), color="mutedtext")
    box(c, 2.95, 0.06, 5.27, 0.6, dash="dashed", width=1.1, fill="white")
    mid(c, 4.11, 0.33, ("the Cali Fund, 2025:", "a payment by large users"))
