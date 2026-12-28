"""C1, Chapter 7, fig:opening-plate (index.md). A nerve cell and a liver cell at one scale, each with its nucleus drawn
large and open. The same coil of DNA thread is in both nuclei; different loops glow in the read colour. A drawing of
our own. Not to scale between the cell and the enlarged nucleus."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import FULL, figure, tint
from bhb.figlib.bio import shape
from _c1_07 import DNA, READ, SKIN, tangle


CODE = "C1"


def nucleus(c, at, r, lit):
    """A round nucleus with the thread in it, the same thread each time; the short stretches in `lit` glow."""
    c.circle(at, r, fill="white", color=SKIN, width=1.6)
    pts = tangle(c, at, 0.9 * r, 22, 11, width=0.7, step=0.03)
    for i in lit:
        c.polyline(pts[i:i + 26], color=tint(READ, 0.7), width=4.4)
        c.polyline(pts[i:i + 26], color=READ, width=2.0)


@figure("c1-07-opening-plate", size=(FULL, 2.55),
        alt="A nerve cell with a round body and one long thin arm, beside a plump block liver cell, at one scale. Each "
            "cell holds a large round nucleus with the same coil of DNA thread. Different short loops glow red in the "
            "two cells.")
def opening_plate(c):
    inches(c, FULL, 2.55)
    soft = tint("ink", 0.92)
    # Left: a nerve cell: a round body with branches, and one long thin arm that leaves the figure.
    at = np.array([1.75, 1.15])
    arms = []
    for deg, long, bend in ((62, 0.62, 12), (112, 0.6, -14), (150, 0.8, 10), (20, 0.62, -10), (-35, 0.6, 12), (-80, 0.42, 8)):
        h = np.linspace(0, 1, 14)
        d = np.radians(deg + bend * h)
        line = at + np.stack([(0.62 + long * h) * np.cos(d), (0.62 + long * h) * np.sin(d)], axis=1)
        arms.append(shape.tube(line, np.linspace(0.2, 0.035, 14)))
    h = np.linspace(0, 1, 30)
    arms.append(shape.tube(np.stack([at[0] - 0.5 - 1.6 * h, at[1] - 0.4 - 0.42 * h - 0.05 * np.sin(9 * h)], axis=1),
                           np.maximum(0.2 * (1 - 4 * h), 0.06)))
    cell = shape.union([shape.place(shape.blob(0.78, 0.76, rough=0.02, rs=shape.rng("nerve")), at)] + arms, 0.012, blend=2.5)
    c.view(0, FULL - 0.12, 0, 2.43)
    c.polygon(cell, fill=soft, color="ink", width=1.2)
    nucleus(c, at, 0.6, (60, 330, 560))
    # Right: a liver cell, a plump block.
    at = np.array([4.18, 1.15])
    block = shape.soften(shape.resample([(-0.86, -0.62), (0.1, -0.78), (0.86, -0.6), (0.9, 0.5), (0.05, 0.78), (-0.84, 0.66)],
                                        n=120, closed=True), 6)
    c.polygon(shape.place(block, at), fill=soft, color="ink", width=1.2)
    nucleus(c, at, 0.6, (180, 440, 650))
    c.text((1.75, 0.1), "nerve cell", pos="center")
    c.text((4.18, 0.1), "liver cell", pos="center")
    lines(c, (2.98, 2.2), r"the same thread,\\other loops read", color=READ)
