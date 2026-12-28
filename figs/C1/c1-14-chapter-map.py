"""C1, Chapter 14, fig:chapter-map. The path of the chapter. Our own schematic drawing, not to scale.

Two sources of mixing, the pairing with its swap and the independent line-up, meet before the chapter turns to error.
"""

from _c1_kit import inches, roadmap
from bhb.figlib import figure
from _c1_14 import w

ALT = ("A path. Two of each leads to two divisions after one copy, which is set beside mitosis. From there"
       " two parallel stops, the pairing with crossing over and the independent lining-up, join at why every"
       " egg and sperm differs. The path ends at when halving goes wrong. A dashed arrow leads from the"
       " independent lining-up to the lab.")


@figure("c1-14-chapter-map", size=(w(0.9), 2.75), alt=ALT)
def chapter_map(c):
    inches(c, w(0.9), 2.75)
    boxes = {"two": (0.45, 1.4, 0.8, r"two of\\each", 1),
             "div": (1.7, 1.4, 1.2, r"two divisions\\after one copy", 2),
             "mit": (1.7, 2.2, 1.0, "mitosis", "Ch 13"),
             "pair": (3.0, 2.05, 1.04, r"pairing and\\crossing over", "3, 4"),
             "own": (3.0, 0.8, 1.04, r"every pair\\on its own", 5),
             "why": (4.2, 1.4, 0.86, r"why eggs\\differ", 5),
             "wrong": (4.2, 0.25, 0.86, r"when halving\\goes wrong", 6),
             "lab": (1.7, 0.25, 1.2, r"build it\\yourself", 7)}
    roadmap(c, boxes, [("two", "div"), ("div", "mit", "dashed"), ("div", "pair"), ("div", "own"), ("pair", "why"),
                       ("own", "why"), ("why", "wrong"), ("own", "lab", "dashed")], main="div")
