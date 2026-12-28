"""C1, Chapter 7, fig:chapter-map (index.md). The path through the chapter: the evidence first, then the three facts of
the nucleus, which meet in the question of how one book is read many ways, and the lab below. A map, not to scale."""

import numpy as np

from _c1_kit import inches, roadmap
from bhb.figlib import figure


CODE = "C1"

# Each box: centre (x, y), its lines of text, its section number. Two short lines keep the boxes narrow so the
# fixed-size labels sit inside them.
BOXES = {
    "cells": ((0.0, 5.0), ("two cells,", "one book"), 1),
    "envelope": ((6.0, 8.4), ("the envelope", "and its gates"), 2),
    "metres": ((6.0, 5.0), ("two metres", "in a box"), 3),
    "beads": ((6.0, 1.6), ("beads, fibres", "and chromosomes"), 4),
    "pages": ((12.4, 5.0), ("the same book,", "different pages"), 5),
    "stops": ((18.4, 5.0), ("where the", "picture stops"), 6),
    "lab": ((6.0, -1.8), ("the lab",), 7),
}
HH = 1.25


@figure("c1-07-chapter-map", size=(4.77, 2.5),
        alt="A path with six stops. Two cells with one book stands alone on the left and splits into three middle "
            "stops, the envelope and its gates, two metres in a box, and beads, fibres and chromosomes. The three join "
            "at the same book read in different ways, and the last stop asks where the picture stops. The lab hangs "
            "below the middle stops.")
def chapter_map(c):
    inches(c, 4.77, 2.5)
    roadmap(c, {
        "cells": (0.5, 1.45, 0.98, r"two cells,\\one book", 1),
        "envelope": (1.98, 2.0, 1.24, r"the envelope\\and its gates", 2),
        "metres": (1.98, 1.3, 1.24, r"two metres\\in a box", 3),
        "beads": (1.98, 0.6, 1.24, r"beads, fibres,\\chromosomes", 4),
        "pages": (3.32, 1.45, 0.9, r"the same\\book read\\in parts", 5),
        "stops": (4.27, 1.45, 0.74, r"where the\\picture\\stops", 6),
        "lab": (0.5, 0.6, 0.98, "the lab", 7),
    }, [("cells", "envelope"), ("cells", "metres"), ("cells", "beads"), ("envelope", "pages"), ("metres", "pages"),
        ("beads", "pages"), ("pages", "stops"), ("beads", "lab", "dashed")], main="pages")
