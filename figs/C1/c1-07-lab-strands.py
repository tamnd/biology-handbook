"""C1, Chapter 7, fig:lab-strands (07-lab.md). A close view of the boundary in the glass: the pale onion liquid below,
the clear spirit above, and at the line between them white cloudy strings of DNA rising and tangling, some caught on a
wooden skewer being pulled up. The clumped DNA of many cells, not one molecule. A drawing of our own, not to scale."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from _c1_07 import DNA, SKIN, tangle


CODE = "C1"
CLOUD = tint(DNA, 0.62)


@figure("c1-07-lab-strands", size=(3.7, 2.45),
        alt="A close view of the boundary in the glass. Below, the pale onion liquid. Above, the clear spirit. At the "
            "line between them, white cloudy strings rise and tangle, some caught on a wooden skewer being pulled up.")
def lab_strands(c):
    inches(c, 3.7, 2.45)
    x0, x1, y = 0.02, 2.2, 1.0
    c.polygon([(x0, 0.02), (x1, 0.02), (x1, y), (x0, y)], fill=tint(SKIN, 0.82), color=None)
    c.polygon([(x0, y), (x1, y), (x1, 2.1), (x0, 2.1)], fill=tint("water", 0.86), color=None)
    c.segment((x0, y), (x1, y), color="muted", width=0.8)
    for x in (x0, x1):
        c.segment((x, 0.02), (x, 2.3), color="muted", width=1.6)
    stick = (np.array([1.72, 2.33]), np.array([1.12, 1.14]))
    c.segment(*stick, color=SKIN, width=3.4)
    # The cloudy strings: they start at the boundary, rise into the spirit and catch on the stick.
    many = []
    for k, a in enumerate(np.linspace(0.3, 1.9, 9)):
        rs = np.random.RandomState(k + 20)
        h = np.linspace(0, 1, 9)
        pull = 1.18 + 0.12 * (k % 3) - a if 1 < k < 8 else 0.1 * (-1) ** k
        many.append(shape.spline(np.stack([a + pull * h ** 1.3 + 0.09 * rs.uniform(-1, 1, 9),
                                           y - 0.03 + (0.62 - 0.05 * (k % 3)) * h + 0.03 * rs.uniform(-1, 1, 9)], axis=1)))
    many.append(shape.thread(shape.place(shape.blob(0.2, 0.17, rough=0), (1.3, 1.45)), np.random.RandomState(5), 2.4, 0.04))
    many.append(shape.thread(shape.place(shape.blob(0.75, 0.07, rough=0), (1.1, 1.05)), np.random.RandomState(6), 3.0, 0.05))
    for pts in many:
        c.polyline(pts, color=tint(DNA, 0.35), width=2.4)
        c.polyline(pts, color="white", width=1.6)
    for q, words in (((1.66, 2.2), "wooden stick"), ((2.1, 1.85), "clear spirit"), ((1.45, 1.42), r"white threads\\of DNA"),
                     ((2.1, 0.5), "onion liquid")):
        h = {"wooden stick": 2.2}.get(words, q[1])
        c.segment(q, (2.36, h), color="muted", width=0.6)
        lines(c, (2.39, h), words, pos="right", align="left")
