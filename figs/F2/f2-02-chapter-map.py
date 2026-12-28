"""F2, Chapter 2, fig:chapter-map. The path of the chapter: six stops, from the table as a puzzle to the table as a
map of electrons and the elements of life. Each stop has a small icon. Not to scale.
"""

import math

from _f2_02 import p_orbital, w
from _f2_kit import chapter_map as stops
from bhb.figlib import figure, tint


def tile(c, x, y, s=0.36, **kw):
    c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], width=0.6, **kw)


def gaps(c, color):
    for i in range(4):
        gap = i == 2
        tile(c, -0.86 + 0.44 * i, -0.18, fill=None if gap else tint("ink", 0.7), dash="dashed" if gap else "solid")


def shells(c, color):
    c.point((0, 0), r=2.4)
    for r, n in ((0.45, 2), (0.9, 6)):
        c.circle((0, 0), r, color="muted", width=0.5)
        for k in range(n):
            a = math.radians(90 + 360 * k / n)
            c.point((r * math.cos(a), r * math.sin(a)), r=1.3)


def orbitals(c, color):
    c.circle((-0.55, 0), 0.4, width=0.8, fill=tint("ink", 0.8))
    p_orbital(c, 0.5, 0, 0, 1, lobe=0.3, width=0.8, fill=tint("ink", 0.8))


def outer(c, color):
    for x in (-0.6, 0.6):
        c.circle((x, 0), 0.32, width=0.8)
    c.point((-0.28, 0), r=1.4)
    c.arrow((-0.2, 0.45), (0.3, 0.45), width=0.8)


def across(c, color):
    for i in range(4):
        for j in range(2):
            tile(c, -0.8 + 0.4 * i, -0.1 + 0.4 * j, color="muted")
    c.arrow((-0.8, -0.45), (0.85, -0.45), width=0.9)


def life(c, color):
    for i in range(4):
        for j in range(2):
            on = (i, j) in ((1, 1), (2, 1), (1, 0))
            tile(c, -0.8 + 0.4 * i, -0.4 + 0.4 * j, color="muted", fill=tint("accent", 0.4) if on else None)


@figure("f2-02-chapter-map", size=(w(1), 1.6),
        alt="A path with six stops, left to right, each with a small icon. Mendeleev's gaps, a table with an empty"
            " square. Shells, rings of dots around a core. Orbitals in pictures, a round cloud and a dumbbell cloud."
            " The outer shell, one electron moving from a metal to a non-metal. Across the table, an arrow sweeping"
            " over the grid. The table of life, the coloured grid of the opening plate.")
def chapter_map(c):
    stops(c, [(r"Mendeleev's\\gaps", gaps), ("Shells", shells), (r"Orbitals\\in pictures", orbitals),
              (r"The outer\\shell", outer), (r"Across\\the table", across), (r"The table\\of life", life)])
