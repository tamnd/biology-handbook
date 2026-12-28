"""C1, Chapter 15, fig:chapter-map. The path of the chapter: death on purpose, the body keeps the count, how a cell
takes itself apart, and then a heavy crossing arrow to cells that do not stop. Death across the scales hangs below.
No scale."""


from _c1_kit import inches, roadmap
from bhb.figlib import figure
from _c1_15 import w


@figure("c1-15-chapter-map", size=(w(0.9), 1.75), alt="A path with four stops. Death on purpose leads to the body keeps the count, which leads to how a"
            " cell takes itself apart. An arrow then crosses to cells that do not stop. A box for across the"
            " scales hangs below the path.")
def chapter_map(c):
    inches(c, w(0.9), 1.75)
    boxes = {"purpose": (0.5, 1.2, 0.9, r"death on\\purpose", 1),
             "count": (1.72, 1.2, 1.02, r"the body\\keeps count", 2),
             "apart": (2.99, 1.2, 1.0, r"a cell takes\\itself apart", 3),
             "nonstop": (4.17, 1.2, 0.88, r"cells that\\do not stop", 4),
             "scales": (2.99, 0.28, 1.0, r"death across\\the scales", 5)}
    roadmap(c, boxes, [("purpose", "count"), ("count", "apart"), ("apart", "nonstop"), ("apart", "scales")], main="nonstop")
