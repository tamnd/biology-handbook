"""L1, Chapter 10, fig:l1-10-worm-loop (section 3). Four steps of the loop of grouse and worm, with made-up numbers."""

import numpy as np

from _l1_10 import CODE, GUEST, grouse, heather, rect, tint, w  # noqa: F401
from bhb.figlib import figure

PLACES = [(0.30, 1.40), (0.88, 1.40), (0.30, 0.98), (0.88, 0.98), (0.30, 0.56), (0.88, 0.56), (0.59, 0.14)]
STEPS = [([0, 1, 2, 3, 4, 5], 1, 3), ([0, 1, 2, 3, 4, 5, 6], 2, 34), ([0, 3, 4, 5], 4, 26), ([1, 4], 1, 4)]     # places, worms, larvae
NAMES = ["few worms", "larvae on heather", "many worms", "few birds"]
PANELS = 4


@figure("l1-10-worm-loop", size=(w(1), 2.5), panels=PANELS, cols=PANELS, aspect="equal",
        alt="Four pictures of a moor. a: six grouse, each with one worm in a window. b: seven grouse, each with two worms, and many small dots, the larvae, on the heather. c: four grouse, each with four"
            " worms. d: two grouse, each with one worm, and few dots.")
def loop(*panels):
    for k, (c, (places, worms, larvae)) in enumerate(zip(panels, STEPS, strict=True)):
        c.view(0, 1.24, 0, 1.86)
        rect(c, 0.02, 0.02, 1.22, 1.84, fill=tint("plastid", 0.90), color="muted", width=0.6)
        rows = (1.40, 0.98, 0.56, 0.14)
        for r, y in enumerate(rows):
            heather(c, 0.07, 1.19, y - 0.04, seed=r + 1)
        g = np.random.default_rng(5 + k)
        for j in range(larvae):
            c.circle((g.uniform(0.07, 1.17), rows[j % 4] - 0.04 + g.uniform(0.02, 0.09)), 0.014, fill=GUEST, color=None, n=8)
        for j in places:
            grouse(c, *PLACES[j], 0.42, worms=worms, width=0.65, mirror=(j % 3 == 1))
        c.caption = NAMES[k]
