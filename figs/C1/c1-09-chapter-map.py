"""C1, Chapter 9, fig:chapter-map (index.md). The path of the chapter: the common currency leads to the two stations,
the mitochondrion and the chloroplast, which both arrive at their bacterial past, and from there to the wider scales.
The lab hangs below. A map, not to scale."""

import numpy as np

from _c1_kit import inches, roadmap
from bhb.figlib import figure
from _c1_09 import DNA, chloroplast, mito, numbers


CODE = "C1"


@figure("c1-09-chapter-map", size=(4.8, 2.75),
        alt="A path with six stops. The common currency leads to two parallel stops, the mitochondrion and the "
            "chloroplast. Both arrive at once free bacteria, which holds a ring of DNA. From there the path goes to "
            "across scales. The lab hangs below the once free bacteria stop. Section numbers 1 to 6 and 5 for the "
            "lab.")
def chapter_map(c):
    inches(c, 4.8, 2.75)
    roadmap(c, {"atp": (0.65, 1.3, 1.2, r"common\\currency", 1), "mito": (1.7, 2.15, 1.5, "mitochondrion", 2),
                "chloro": (1.7, 0.45, 1.5, "chloroplast", 3), "free": (2.68, 1.3, 1.25, r"once free\\bacteria", 4),
                "lab": (3.05, 0.45, 0.9, "yeast lab", 5), "scales": (4.1, 1.3, 1.0, r"across\\scales", 6)},
            [("atp", "mito"), ("atp", "chloro"), ("mito", "free"), ("chloro", "free"), ("free", "scales"),
             ("free", "lab", "dashed")], main="atp")
