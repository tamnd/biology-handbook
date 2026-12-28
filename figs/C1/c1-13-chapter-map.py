"""C1, Chapter 13, fig:chapter-map. The path through the chapter drawn as a loop, because the cell cycle is a loop.
An entry box leads in; five stops run clockwise around the loop and the last returns to the first; the lab hangs below
on a short stalk. A map, not to scale."""

import numpy as np

from _c1_kit import inches, roadmap
from bhb.figlib import figure


CODE = "C1"


@figure("c1-13-chapter-map", size=(4.81, 2.75),
        alt="A map of seven boxes, five of them joined in a loop. The first stop, a full set for each, leads into"
            " the loop. On the loop are the cell cycle, the stages of mitosis, the spindle and the checkpoints."
            " The loop closes at two cells from one, which returns to the start. A dashed arrow leads from the"
            " last stop to the lab.")
def chapter_map(c):
    inches(c, 4.81, 2.75)
    boxes = {"set": (0.68, 2.15, 1.2, r"a full set\\for each", 1),
             "cycle": (2.35, 2.15, 1.2, r"the cell\\cycle", 2),
             "stages": (4.02, 2.15, 1.2, r"the stages\\of mitosis", 3),
             "spindle": (4.02, 1.2, 1.2, "the spindle", 4),
             "checks": (4.02, 0.25, 1.2, r"the\\checkpoints", 5),
             "two": (2.35, 0.25, 1.2, r"two cells\\from one", 6),
             "lab": (0.68, 0.25, 1.2, r"measure in\\a root tip", 7)}
    roadmap(c, boxes, [("set", "cycle"), ("cycle", "stages"), ("stages", "spindle"), ("spindle", "checks"),
                       ("checks", "two"), ("two", "cycle"), ("two", "lab", "dashed")], main="cycle")
