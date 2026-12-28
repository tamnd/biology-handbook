"""C1, Chapter 7, fig:pore-cutaway (02-the-envelope-and-its-gates.md). A nuclear pore in two views: face on, a ring of
eight repeated blocks around a central opening; and cut through, spanning both membranes, with fibrils on the cytoplasm
side, a basket on the nucleus side, and a filled central channel, the sieve. About thirty kinds of nucleoporin, many
copies, eightfold symmetry (ori2013, mmegias). The paper's own figures are not copied. A drawing of our own, not to
scale."""

import numpy as np

from _c1_kit import inches
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from _c1_07 import HISTONE, SKIN, sieve, tangle


CODE = "C1"


@figure("c1-07-pore-cutaway", size=(4.55, 2.45), alt="Two views of a nuclear pore. Face on, eight blocks sit in a ring around a central opening. Cut through, "
            "the pore spans the two membranes of the envelope, with fibrils reaching into the cytoplasm above and a "
            "basket hanging into the nucleus below, and the central channel filled with a tangle, the sieve.")
def pore_cutaway(c):
    inches(c, 4.55, 2.45)
    # Left: face on, from the cytoplasm: eight blocks round the opening.
    at = np.array([0.85, 1.25])
    c.circle(at, 0.78, fill=tint(SKIN, 0.86), color=SKIN, width=1.4)
    c.circle(at, 0.7, fill="white", color=None)
    for k in range(8):
        d = np.radians(22.5 + 45 * k)
        block = shape.place(shape.blob(0.155, 0.185, rough=0.04, rs=shape.rng("block"), power=2.6),
                            at + 0.5 * np.array([np.cos(d), np.sin(d)]), 22.5 + 45 * k)
        c.polygon(block, fill=tint(HISTONE, 0.55), color=HISTONE, width=0.9)
    ring = shape.place(shape.blob(0.27, 0.27, rough=0), at)
    for seed in (1, 2):
        c.polyline(shape.thread(ring, np.random.RandomState(seed), 1.6, 0.03, turn=0.7), color=HISTONE, width=0.5)
    c.text((at[0], 0.2), "a ring of eight", pos="center")
    # Right: cut through. The two membranes go over into each other at the pore.
    x, y0, y1, w = 3.0, 1.1, 1.42, 0.36
    c.view(0, 4.43, 0, 2.33)
    for s in (-1, 1):
        t = np.radians(np.linspace(-90, 90, 24))
        r = (y1 - y0) / 2
        end = np.stack([x + s * (w + r - r * np.cos(t)), y0 + r + r * np.sin(t)], axis=1)
        line = np.vstack([[(x + s * 1.02, y0)], end, [(x + s * 1.02, y1)]])
        c.polygon(line, fill=tint(SKIN, 0.86), color=None)
        c.polyline(line, color=SKIN, width=1.8)
        c.rounded_rect(x + s * 0.32 - 0.09, y0 - 0.07, x + s * 0.32 + 0.09, y1 + 0.07, 0.06, fill=tint(HISTONE, 0.55),
                       color=HISTONE, width=0.9)
        # Fibrils above, the staves of the basket below.
        for a, b in ((0.36, 0.44), (0.26, 0.2)):
            c.spline([(x + s * a, y1 + 0.07), (x + s * (a + 0.05), y1 + 0.24), (x + s * b, y1 + 0.42)], color=HISTONE,
                     width=1.4)
        c.spline([(x + s * 0.36, y0 - 0.07), (x + s * 0.34, y0 - 0.28), (x + s * 0.17, y0 - 0.5)], color=HISTONE, width=1.4)
        c.spline([(x + s * 0.24, y0 - 0.07), (x + s * 0.17, y0 - 0.28), (x + s * 0.07, y0 - 0.5)], color=HISTONE, width=1.4)
    c.segment((x - 0.2, y0 - 0.5), (x + 0.2, y0 - 0.5), color=HISTONE, width=2.4)
    c.segment((x - 0.3, y0 - 0.26), (x + 0.3, y0 - 0.26), color=HISTONE, width=0.8)
    sieve(c, x - 0.23, x + 0.23, y0 - 0.02, y1 + 0.02, n=11)
    c.text((x, 2.22), "cytoplasm", pos="center", color="muted")
    c.text((x, 0.2), "nucleus", pos="center", color="muted")
    c.text((x + 0.56, y1 + 0.38), "fibrils", pos="right", gap=0)
    c.text((x + 0.56, y0 - 0.32), "basket", pos="right", gap=0)
    c.segment((x + 0.1, y1 - 0.14), (x - 0.62, y1 + 0.38), color="muted", width=0.6)
    c.text((x - 0.64, y1 + 0.38), "the sieve", pos="left", gap=0)
