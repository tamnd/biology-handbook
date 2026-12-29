"""F6, Chapter 6, fig:f6-06-triangle (05-a-rule-for-every-input.md). Three codons and the ways between them."""

import numpy as np

from _f6_06 import head, tile, w
from bhb.figlib import figure

W, H = w(0.8), 2.42
AT = {"ATG": (0.75, 0.80), "ACG": (1.78, 2.14), "GCT": (3.47, 0.80)}


def differ(x, y):
    return sum(a != b for a, b in zip(x, y, strict=True))


@figure("f6-06-triangle", size=(W, H), aspect="equal",
        alt="A triangle with a word of three letters at each corner: ATG at the lower left, ACG at the top, GCT at the lower right. The number of changed places stands on each side: 1 between ATG and ACG, 2 between ACG and GCT, 3 "
            "between ATG and GCT. The direct side is drawn thick. Under the triangle stands 3 is at most 1 + 2.")
def triangle(c):
    c.view(0, W, 0, H)
    for x, y in (("ATG", "ACG"), ("ACG", "GCT"), ("ATG", "GCT")):
        direct = (x, y) == ("ATG", "GCT")
        p, q = np.array(AT[x]), np.array(AT[y])
        c.segment(p, q, width=3.0 if direct else 1.2)
        c.circle((p + q) / 2, 0.145, fill="white", width=1.6 if direct else 1.0)
        head(c, *((p + q) / 2), str(differ(x, y)))
    for word, (x, y) in AT.items():
        c.rounded_rect(x - 0.49, y - 0.19, x + 0.49, y + 0.19, 0.06, fill="white", color="ink", width=0.9)
        for i, letter in enumerate(word):
            tile(c, x + 0.30 * (i - 1), y, letter, 0.26)
    head(c, W / 2 - 0.02, 0.24, "3 is at most 1 + 2")
