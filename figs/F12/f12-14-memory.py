"""F12, Chapter 14, fig:f12-14-memory (01-vaccines-the-card-on-the-shelf.md). A likeness of a germ, the one cell that fits, antibodies and memory cells."""

import numpy as np
from _f12_14 import SHADE, antibody, cell, germ, say, w
from bhb.figlib import figure

PANELS = 4
W, H = 2.55, 1.18


def stuck(c, x, y, r, degs, s=0.17):
    """Antibodies that sit on the triangles of a germ."""
    for a in degs:
        t = np.radians(a)
        antibody(c, x + (r * 1.22) * np.cos(t), y + (r * 1.22) * np.sin(t), s, a + 180)


@figure("f12-14-memory", size=(w(1), 2.95), aspect="equal", panels=4, cols=2,
        alt="Four panels. Panel a: a round grey likeness of a germ with small triangles on its outside, and three defence cells with different notches; only one has a notch for triangles. "
            "Panel b: that cell has become six, and the two other kinds are still one each. Panel c: the cells send out small Y-shaped antibodies, and several stick to the triangles of the likeness. "
            "Panel d: a red germ with the same triangles comes in and meets four memory cells and antibodies.")
def draw(a, b, c, d):
    for p, words in zip((a, b, c, d), ("one kind fits", "it multiplies", "antibodies", "years later"), strict=True):
        p.view(0, W, 0, H)
        p.caption = words
    germ(a, 0.45, 0.60, 0.20)
    say(a, 0.45, 0.17, "likeness")
    cell(a, 0.95, 0.60, 0.21, "tri", 180, fill=SHADE)
    cell(a, 1.58, 0.60, 0.21, "square", 180)
    cell(a, 2.20, 0.60, 0.21, "round", 180)
    say(a, 1.58, 0.17, "defence cells")
    for i in range(6):
        cell(b, 0.28 + 0.46 * (i % 3), 0.86 - 0.50 * (i // 3), 0.19, "tri", 180, fill=SHADE)
    cell(b, 1.80, 0.61, 0.19, "square", 180)
    cell(b, 2.28, 0.61, 0.19, "round", 180)
    for y in (0.88, 0.34):
        cell(c, 0.30, y, 0.21, "tri", 0, fill=SHADE)
    for x, y, t in ((0.72, 0.95, 10), (0.82, 0.68, -5), (0.70, 0.42, 0), (1.05, 0.98, -20), (1.02, 0.26, 25), (1.12, 0.60, 0)):
        antibody(c, x, y, 0.17, t)
    germ(c, 1.85, 0.60, 0.22, turn=0)
    stuck(c, 1.85, 0.60, 0.22, (0, 45, 135, 225, 270))
    germ(d, 0.42, 0.62, 0.22, fill=SHADE, color="accent", width=1.4)
    stuck(d, 0.42, 0.62, 0.22, (45, 315, 180))
    d.arrow((0.42, 1.17), (0.42, 0.98), color="accent", width=1.6)
    for x, y in ((1.02, 0.68), (1.48, 0.93), (1.48, 0.45), (1.96, 0.68)):
        cell(d, x, y, 0.20, "tri", 180, fill=SHADE)
    say(d, 0.42, 0.10, "the germ", color="accent")
    say(d, 1.50, 0.10, "memory cells")
