"""C1, Chapter 2, fig:onion-photo. Our own drawing of onion skin under a light microscope: long boxes like bricks,
each with a nucleus. We draw it ourselves: the book cannot yet embed a photograph. The true scale is not known to
us, so the drawing has no scale bar. Not to scale."""

import numpy as np

from bhb.figlib import HALF, figure, tint
from bhb.figlib import bio

from _c1_02 import CODE, DNA, MEMBRANE  # noqa: F401

CELL = tint(MEMBRANE, 0.86)


@figure("c1-02-onion-photo", size=(HALF, 2.4), aspect="equal",
        alt="A drawing of living onion skin under a light microscope: long boxes side by side like bricks, with"
            " thin clear walls and a small round nucleus in many of them.")
def onion_photo(c):
    rng = np.random.default_rng(2)
    h = 6.0
    for row in range(5):
        y = row * h
        offset = (row % 2) * 8.0        # bricks, each row shifted
        for col in range(4):
            x0 = -26 + col * 15 + offset - 8
            x1 = x0 + 14.2
            if x1 < -26 or x0 > 26:
                continue
            c.polygon([(x0, y), (x1, y), (x1, y + h - 0.8), (x0, y + h - 0.8)],
                      color="muted", width=0.7, fill=CELL)
            if rng.uniform() < 0.7:     # a nucleus in many of them
                c.circle((x0 + rng.uniform(3, 7), y + h / 2), 1.3, fill=tint(DNA, 0.4), color="ink", width=0.4)
    bio.not_to_scale(c, (0, -4))
