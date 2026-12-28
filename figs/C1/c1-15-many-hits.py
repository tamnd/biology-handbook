"""C1, Chapter 15, fig:many-hits. Cancer needs several faults, one after another. A row of cells gathers a new fault
at each step: it divides faster, skips a checkpoint, then dodges ordered death, and at last a clump breaks away to
spread. Each new fault is marked in the accent colour. Our own schematic, not to scale."""

import math



from _c1_kit import inches, lines
from bhb.figlib import figure

from _c1_15 import KEY, alive, lead, w


@figure("c1-15-many-hits", size=(w(0.85), 2.05),
        alt="A row of cells, left to right, showing faults stacking up. The first cell is normal. An arrow adds one "
            "fault and the cell divides faster, shown as two cells. Another arrow adds a second fault and the cells "
            "skip a checkpoint. A third fault lets them dodge ordered death. A final step shows a growing clump "
            "breaking away to spread. Each new fault is marked in red. A note says each step needs a new fault, so "
            "it takes years.")
def many_hits(c):
    inches(c, w(0.85), 2.05)
    y, r = 1.16, 0.135
    xs = (0.3, 1.18, 2.1, 3.05, 4.0)
    spots = {0: [(0, 0)], 1: [(-1, 0), (1, 0)], 2: [(-1, -0.87), (1, -0.87), (0, 0.87), (2, 0.87)],
             3: [(0, 0), (2, 0), (-2, 0), (-1, 1.73), (1, 1.73), (-1, -1.73), (1, -1.73)], 4: [(-1, 0.87), (1, 0.87), (0, -0.87)]}
    for k, x in enumerate(xs):
        for i, (dx, dy) in enumerate(spots[k]):
            p = (x + dx * r - (0.5 * r if k == 2 else 0), y + dy * r)
            alive(c, p, r, f"{k}{i}")
            for j in range(min(k, 3)):
                t = math.radians(90 + 120 * j)
                far = 0.0 if k == 1 else 0.03
                c.point((p[0] + far * math.cos(t), p[1] + far * math.sin(t)), color=KEY, r=0.95)
    for k, words in enumerate(("normal", r"divide\\faster", r"skip a\\checkpoint", r"dodge\\death", r"break away\\and spread")):
        lines(c, (xs[k], 0.72), words, pos="below")
    gap = ((0.5, 0.86), (1.5, 1.8), (2.42, 2.6), (3.49, 3.67))
    for k, (a, b) in enumerate(gap):
        c.arrow((a, y), (b, y), color=KEY if k < 3 else "ink", width=1.1)
        if k < 3:
            c.text(((a + b) / 2, 1.6), f"fault {k + 1}", pos="above", color=KEY)
            lead(c, ((a + b) / 2, 1.6), ((a + b) / 2, y + 0.06))
    c.arrow((0.1, 0.17), (1.35, 0.17), color="muted")
    c.text((1.42, 0.17), "each step needs a new fault: years", pos="right")
