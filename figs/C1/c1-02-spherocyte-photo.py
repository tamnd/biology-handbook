"""C1, Chapter 2, fig:spherocyte-photo. Our own drawing in the style of a stained blood smear, with normal red
cells and smaller round spherocytes. We draw it ourselves: the book cannot yet embed a photograph. Not to scale."""

import numpy as np

from bhb.figlib import HALF, figure, tint
from bhb.figlib import bio

from _c1_02 import CODE  # noqa: F401

STAIN = tint("energy", 0.45)
PALE = tint("energy", 0.82)


@figure("c1-02-spherocyte-photo", size=(HALF, 2.4), aspect="equal",
        alt="A drawing of a stained blood smear. Most red cells are pale in the middle. Several are smaller,"
            " darker and evenly coloured, because they are round.")
def spherocyte_photo(c):
    rng = np.random.default_rng(11)
    placed = []
    while len(placed) < 16:
        p = rng.uniform(-20, 20, 2)
        sphero = rng.uniform() < 0.3
        r = 2.6 if sphero else 4.0
        if all(np.hypot(*(p - q)) > r + rq + 0.6 for q, rq in placed):
            placed.append((p, r))
            if sphero:
                c.circle(p, r, fill=STAIN, color="ink", width=0.5)        # evenly dark, round
            else:
                c.circle(p, r, fill=STAIN, color="ink", width=0.5)
                c.circle(p, 0.55 * r, fill=PALE, color=None)              # the pale middle
    bio.not_to_scale(c, (0, -24))
