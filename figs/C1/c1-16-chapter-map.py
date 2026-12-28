"""C1, Chapter 16, fig:chapter-map. The path through the chapter, six stops and the lab. No scale."""


from _c1_kit import inches, roadmap
from bhb.figlib import figure

from _c1_16 import w

CODE = "C1"


@figure("c1-16-chapter-map", size=(w(0.9), 2.4),
        alt="A path with six stops in two rows and a lab below. One egg, many cells leads to the same DNA read "
            "differently, drawn in the accent, then to stem cells. The path drops to potency, then the blood family "
            "tree, then making a stem cell. The lab hangs below the blood family tree.")
def chapter_map(c):
    inches(c, w(0.9), 2.4)
    boxes = {"egg": (0.6, 1.9, 1.1, r"one egg,\\many cells", 1),
             "read": (2.3, 1.9, 1.3, r"the same DNA,\\read differently", 2),
             "stem": (4.0, 1.9, 1.0, "stem cells", 3),
             "pot": (4.0, 1.1, 1.0, "potency", 4),
             "blood": (2.3, 1.1, 1.3, r"the blood\\family tree", 5),
             "make": (0.6, 1.1, 1.1, r"making a\\stem cell", 6),
             "lab": (2.3, 0.25, 1.3, "the lab", 7)}
    roadmap(c, boxes, [("egg", "read"), ("read", "stem"), ("stem", "pot"), ("pot", "blood"), ("blood", "make"),
                       ("blood", "lab", "dashed")], main="blood")
