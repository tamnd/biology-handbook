"""F6, Chapter 6, fig:f6-06-codon-square (05-a-rule-for-every-input.md). The distances of all 64 codons."""

from itertools import product

import numpy as np

from _f6_06 import head, say, w
from bhb.figlib import figure, tint

W, H = w(0.9), 3.60
X0, Y1, SIDE = 0.40, 3.16, 3.10
SHADE = [None, tint("accent", 0.78), tint("accent", 0.42), "accent"]


@figure("f6-06-codon-square", size=(W, H), aspect="equal",
        alt="A square of 64 rows and 64 columns, one for each codon from AAA to TTT in the order of the alphabet. The colour of each small square gives the distance of the two codons, from white for 0 to dark for 3. A white line runs along "
            "the diagonal from the upper left to the lower right, where each codon meets itself. The picture is the same on both sides of the diagonal. Blocks of 16 and blocks of 4 repeat the same pattern in small.")
def codon_square(c):
    c.view(0, W, 0, H)
    words = np.array([list(p) for p in product("ACGT", repeat=3)])
    d = (words[:, None, :] != words[None, :, :]).sum(axis=2)
    s = SIDE / 64
    for v in (1, 2, 3):
        boxes = []
        for i in range(64):
            j = 0
            while j < 64:
                if d[i, j] != v:
                    j += 1
                    continue
                e = j
                while e < 64 and d[i, e] == v:
                    e += 1
                boxes.append([(X0 + j * s, Y1 - i * s), (X0 + e * s, Y1 - i * s), (X0 + e * s, Y1 - (i + 1) * s), (X0 + j * s, Y1 - (i + 1) * s)])
                j = e
        c.shapes(boxes, color=SHADE[v], fill=SHADE[v], width=0.2, spline=False)
    c.path([(X0, Y1), (X0 + SIDE, Y1), (X0 + SIDE, Y1 - SIDE), (X0, Y1 - SIDE)], color="ink", width=0.8, closed=True)
    for i, letter in enumerate("ACGT"):
        u = (i + 0.5) * SIDE / 4
        head(c, X0 + u, Y1 + 0.13, letter)
        head(c, X0 - 0.13, Y1 - u, letter)
    say(c, X0 + SIDE / 2, 3.47, "first letter")
    say(c, 4.13, 2.86, "distance")
    for v in range(4):
        y = 2.52 - 0.30 * v
        c.polygon([(3.88, y - 0.10), (4.08, y - 0.10), (4.08, y + 0.10), (3.88, y + 0.10)], fill=SHADE[v] or "white", color="ink", width=0.7)
        head(c, 4.26, y, str(v))
