"""B1, Chapter 15, fig:b1-15-opening-plate (index.md). The dish of September 1928, drawn after the published description."""

import math

import numpy as np

from _b1_15 import AGAR, GREEN, LIGHT, WOOD, lead, say, scatter, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.1
X, Y, R = 2.35, 1.52, 1.34
MOULD = (1.74, 1.78)


@figure("b1-15-opening-plate", size=(W, H), aspect="equal",
        alt="A round glass dish seen from above on a wooden bench, with the light of a window on the bench. A large mould colony with a white edge and a dark green middle "
            "lies at one side of the dish. Far from it stand many round golden colonies of bacteria. The colonies nearer to the mould are smaller and paler, and next to it "
            "there are only faint ghosts of colonies. A glass lid lies beside the dish.")
def plate(c):
    c.view(0, W, 0, H)
    c.polygon([(0, 0), (W, 0), (W, H), (0, H)], fill=WOOD, color=None)
    for x0, y0 in ((2.95, 0.12), (4.12, 0.12), (3.35, 1.62), (4.52, 1.62)):
        c.polygon([(min(W, x0 + a), y0 + b) for a, b in ((0, 0), (1.05, 0), (1.42, 1.36), (0.37, 1.36))], fill=LIGHT, color=None)
    for y in (0.42, 1.12, 1.95, 2.72):
        c.spline([(0, y), (1.3, y + 0.05), (2.9, y - 0.04), (W, y + 0.03)], color=tint("membrane", 0.55), width=0.6)
    c.circle((4.45, 1.00), 0.80, fill="white", color="ink", width=1.0, opacity=0.55)
    c.circle((4.45, 1.00), 0.74, color="muted", width=0.6)
    c.circle((X, Y), R, fill="white", color="ink", width=1.6)
    c.circle((X, Y), R - 0.07, fill=AGAR, color="muted", width=0.8)
    rs = sh.rng("mould", 15)
    for k, (a, fill) in enumerate(((0.50, "white"), (0.42, tint("plastid", 0.62)), (0.33, tint("plastid", 0.28)), (0.20, GREEN))):
        c.polygon(sh.blob(a, a * 0.96, rough=0.035, rs=rs, n=90) + np.array(MOULD), fill=fill, color="muted" if k == 0 else None, width=0.6)
    for k in range(26):
        t = 2 * math.pi * k / 26
        c.segment((MOULD[0] + 0.30 * math.cos(t), MOULD[1] + 0.30 * math.sin(t)), (MOULD[0] + 0.47 * math.cos(t), MOULD[1] + 0.47 * math.sin(t)),
                  color=tint("plastid", 0.55), width=0.4)

    def inside(x, y):
        return math.hypot(x - X, y - Y) < R - 0.18 and math.dist((x, y), MOULD) > 0.62

    for x, y in scatter(74, inside, 0.185, 4, (X - R, X + R, Y - R, Y + R)):
        far = min(1.0, max(0.0, (math.dist((x, y), MOULD) - 0.60) / 0.62))
        if far < 0.28:
            c.circle((x, y), 0.045, color=tint("rna", 0.45), width=0.6)
        else:
            c.circle((x, y), 0.040 + 0.038 * far, fill=tint("rna", 0.34 + 0.50 * (1 - far)), color=tint("rna", 0.10 + 0.5 * (1 - far)), width=0.6)
    say(c, 0.10, 2.86, "the mould", pos="right")
    lead(c, (0.62, 2.74), (1.56, 2.00))
    say(c, 0.10, 0.22, "shadows of colonies", pos="right")
    lead(c, (0.90, 0.36), (1.50, 1.13))
    say(c, W - 0.10, 2.86, "thick colonies", pos="left")
    lead(c, (4.20, 2.74), (3.33, 2.05))
