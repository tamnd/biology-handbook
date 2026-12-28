"""C1, Chapter 16, fig:stem-divides. One division of a stem cell, two fates: self-renewal and differentiation.
Schematic, not to scale."""

from _c1_kit import inches
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape

from _c1_16 import COMMIT, MATURE, STEM, cell, core, loop, w

CODE = "C1"


@figure("c1-16-stem-divides", size=(w(0.85), 2.1), alt="A stem cell in the middle divides into two. One daughter is drawn the same as the parent, labelled stays "
            "a stem cell, with a loop arrow for self-renewal. The other daughter starts to change, with a "
            "differentiation arrow to a short chain of cells that grow more specialised and end as one mature working "
            "cell.")
def stem_divides(c):
    inches(c, w(0.85), 2.1)
    up, low = 1.18, 0.42
    a = (0.38, 0.8)
    cell(c, a, 0.29, STEM, "mother")
    cell(c, (1.45, up), 0.29, STEM, "mother")
    loop(c, (1.45, up), 0.29)
    cell(c, (1.45, low), 0.29, COMMIT, "first")
    cell(c, (2.62, low), 0.25, COMMIT, "second")
    c.spline(shape.place(shape.blob(0.3, 0.17, 0.08, shape.rng("work"), power=2.6), (3.8, low)), color=MATURE, width=1.0,
             closed=True, fill=tint(MATURE, 0.8))
    core(c, (3.7, low + 0.01), 0.09, "work")
    c.arrow((0.7, 0.92), (1.11, 1.08), width=1.2)
    c.arrow((0.7, 0.68), (1.11, 0.52), width=1.2)
    c.arrow((1.84, low), (2.27, low), width=1.2)
    c.arrow((2.97, low), (3.4, low), width=1.2)
    c.text((1.68, up + 0.52), "self-renewal", pos="right", color=STEM)
    c.text((1.8, up), "stays a stem cell", pos="right")
    c.text((2.62, low + 0.27), "differentiation", pos="above", color=COMMIT)
    c.text((3.8, low - 0.18), "mature cell", pos="below", color=MATURE)
    c.text((a[0], a[1] - 0.31), "stem cell", pos="below")
