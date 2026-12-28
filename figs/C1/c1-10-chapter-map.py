"""C1, Chapter 10, fig:chapter-map (index.md). The path of the chapter. No scale."""

import numpy as np

from _c1_kit import inches, roadmap
from bhb.figlib import figure, tint


CODE = "C1"

W, H = 4.8, 2.9


def box(c, cx, cy, w, h, title, num, accent=False):
    col = "accent" if accent else "ink"
    c.rounded_rect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 0.08,
                   fill=tint(col, 0.9 if accent else 0.96), color=col, width=1.0)
    c.text((cx, cy + 0.14), title, pos="center", color=col)
    if num:
        c.label((cx - w / 2 + 0.16, cy + h / 2 - 0.12), num, pos="center", color="muted", size="footnotesize")


@figure("c1-10-chapter-map", size=(4.75, 1.6), alt="Boxes on a path. The chase leads to the three kinds of thread. From the threads the path splits into two "
            "branches that both rejoin at the chase: an upper branch through motors that walk and moving things "
            "inside, and a lower branch through how a cell crawls. The lab hangs below the thread box.")
def chapter_map(c):
    inches(c, 4.75, 1.6)
    boxes = {1: (0.52, 1.08, 0.96, r"the chase", ""), 2: (1.72, 1.08, 1.0, r"three\\threads", 2), 3: (2.92, 1.08, 0.96, r"motors\\walk", 3),
             4: (4.08, 1.08, 1.0, r"moving\\inside", 4), 5: (2.36, 0.25, 1.1, r"a cell crawls", 5), 6: (0.98, 0.25, 0.9, r"the lab", 6),
             7: (4.08, 0.25, 1.0, r"the chase", "")}
    roadmap(c, boxes, [(1, 2), (2, 3), (3, 4), (4, 7), (2, 5), (5, 7), (2, 6, "dashed")], main=2)
