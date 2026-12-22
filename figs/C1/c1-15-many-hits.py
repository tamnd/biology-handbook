"""C1, Chapter 15, fig:many-hits. Cancer needs several faults, one after another. A row of cells gathers a new fault
at each step: it divides faster, skips a checkpoint, then dodges ordered death, and at last a clump breaks away to
spread. Each new fault is marked in the accent colour. Our own schematic, not to scale."""

import numpy as np

from bhb.figlib import figure

from _c1_15 import CODE, KEY, living_cell  # noqa: F401
from bhb.figlib import bio


def clump(c, at, m, faults, r=0.52, seed=0):
    """A group of m cells near `at`, each carrying `faults` fault marks (small accent dots on the nucleus)."""
    cx, cy = at
    rng = np.random.default_rng(seed)
    if m == 1:
        spots = [(cx, cy)]
    else:
        ang = np.linspace(0, 2 * np.pi, m, endpoint=False)
        spots = [(cx + 0.75 * r * np.cos(t), cy + 0.75 * r * np.sin(t)) for t in ang]
    for sx, sy in spots:
        living_cell(c, (sx, sy), r)
        for k in range(faults):
            a = 0.6 + k * 2.1
            c.point((sx + 0.22 * r * np.cos(a), sy + 0.22 * r * np.sin(a)), color=KEY, r=1.8)


@figure("c1-15-many-hits", size=(4.5, 2.3),
        alt="A row of cells, left to right, showing faults stacking up. The first cell is normal. An arrow adds one "
            "fault and the cell divides faster, shown as two cells. Another arrow adds a second fault and the cells "
            "skip a checkpoint. A third fault lets them dodge ordered death. A final step shows a growing clump "
            "breaking away to spread. Each new fault is marked in red. A note says each step needs a new fault, so "
            "it takes years.")
def many_hits(c):
    y = 0.0
    xs = [0.9, 3.4, 5.9, 8.4]
    clump(c, (xs[0], y), 1, 0)
    clump(c, (xs[1], y), 2, 1, seed=1)
    clump(c, (xs[2], y), 3, 2, seed=2)
    clump(c, (xs[3], y), 5, 3, seed=3)
    labels = ["normal", "divide faster", "skip checkpoint", "dodge death"]
    for x, t in zip(xs, labels):
        c.text((x, -1.1), t, pos="below")
    faultlab = ["fault 1", "fault 2", "fault 3"]
    for i in range(3):
        mid = (xs[i] + xs[i + 1]) / 2
        c.arrow((xs[i] + 0.75, y + 0.15), (xs[i + 1] - 0.9, y + 0.15), color="ink", width=0.9)
        c.text((mid, y + 0.55), faultlab[i], pos="above", color=KEY)
    # a piece breaks away to spread
    c.arrow((xs[3] + 0.9, y + 0.3), (xs[3] + 2.0, y + 1.0), color=KEY, width=1.1)
    living_cell(c, (xs[3] + 2.4, y + 1.2), 0.5)
    c.point((xs[3] + 2.4, y + 1.2), color=KEY, r=1.8)
    c.text((xs[3] + 2.4, y + 0.5), "breaks away", pos="below", color=KEY)
    c.text((5.0, 2.1), "each step needs a new fault, so it takes years", pos="center")
    bio.not_to_scale(c, (0.9, -1.9), pos="below")
