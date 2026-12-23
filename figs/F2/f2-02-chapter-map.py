"""F2, Chapter 2, fig:chapter-map. The path of the chapter: six stops, from the table as a puzzle to the table as a
map of electrons and the elements of life. Each stop has a small icon. Not to scale.
"""

import math

from _f2_02 import CODE, w  # noqa: F401
from bhb.figlib import figure


def ico_gaps(c, x, y):
    for i in range(4):
        cx = x - 0.45 + i * 0.3
        fill = "white" if i != 2 else None
        c.polygon([(cx, y + 0.15), (cx + 0.24, y + 0.15), (cx + 0.24, y - 0.15), (cx, y - 0.15)],
                  color="ink" if i != 2 else "muted", width=0.7, fill=fill,
                  dash="solid" if i != 2 else "dashed")


def ico_shells(c, x, y):
    c.circle((x, y), 0.06, color="ink", width=1.0, fill="ink")
    for r in (0.22, 0.4):
        c.circle((x, y), r, color="light", width=0.5)
    for k in range(6):
        a = math.radians(k * 60)
        c.point((x + 0.4 * math.cos(a), y + 0.4 * math.sin(a)), r=1.5)


def ico_orbitals(c, x, y):
    c.circle((x - 0.2, y), 0.18, color="ink", width=0.8)
    for s in (1, -1):
        c.circle((x + 0.25, y + s * 0.16), 0.16, color="ink", width=0.8)


def ico_outer(c, x, y):
    c.circle((x - 0.35, y), 0.14, color="ink", width=0.8)
    c.circle((x + 0.35, y), 0.14, color="ink", width=0.8)
    c.arrow((x - 0.18, y), (x + 0.18, y), color="accent", width=0.9)


def ico_across(c, x, y):
    for i in range(4):
        for j in range(2):
            cx, cy = x - 0.45 + i * 0.3, y + 0.12 - j * 0.24
            c.polygon([(cx, cy + 0.1), (cx + 0.22, cy + 0.1), (cx + 0.22, cy - 0.1), (cx, cy - 0.1)],
                      color="light", width=0.5)
    c.arrow((x - 0.5, y - 0.28), (x + 0.5, y - 0.28), color="accent", width=0.9)


def ico_life(c, x, y):
    from bhb.figlib import tint
    for i in range(4):
        for j in range(2):
            cx, cy = x - 0.45 + i * 0.3, y + 0.12 - j * 0.24
            fill = tint("accent", 0.4) if (i, j) in ((1, 0), (2, 0), (1, 1)) else "white"
            c.polygon([(cx, cy + 0.1), (cx + 0.22, cy + 0.1), (cx + 0.22, cy - 0.1), (cx, cy - 0.1)],
                      color="muted", width=0.5, fill=fill)


STOPS = [
    (1.0, ico_gaps, ["Mendeleev's", "gaps"]),
    (3.0, ico_shells, ["Shells"]),
    (5.0, ico_orbitals, ["Orbitals in", "pictures"]),
    (7.0, ico_outer, ["The outer", "shell"]),
    (9.0, ico_across, ["Across the", "table"]),
    (11.0, ico_life, ["The table", "of life"]),
]


@figure("f2-02-chapter-map", size=(w(0.9), 2.3), aspect="auto",
        alt="A path with six stops, left to right, each with a small icon. Mendeleev's gaps, a row of tiles with one"
            " empty. Shells, rings of dots around a core. Orbitals in pictures, a round cloud and a dumbbell cloud."
            " The outer shell, one electron moving from a metal to a non-metal. Across the table, an arrow sweeping"
            " over the grid. The table of life, a small grid with a few tiles shaded.")
def chapter_map(c):
    c.path([(0.4, 0), (11.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        icon(c, x, 0.9)
        for k, line in enumerate(title):
            c.text((x, -0.35 - 0.36 * k), line, pos="below", size="footnotesize", math=False)
