"""C1, Chapter 1, fig:cell-theory-timeline. The cell theory on a line of years, from the first sight of a cell to the

rule that every cell comes from a cell.
"""

from _c1_kit import inches, lines
from _c1_01 import CODE, w  # noqa: F401
from bhb.figlib import figure

Y0, Y1 = 1660, 1860


def xof(year):
    return 0.25 + (year - Y0) / (Y1 - Y0) * 4.3


# year, label, two-line title, the place of the label in inches, side, accent
MARKS = [
    (1665, "1665", "Hooke names\\\\the cell", 0.55, "above", False),
    (1677, "1677", "Leeuwenhoek's\\\\little animals", 0.7, "below", False),
    (1831, "1831", "Brown sees\\\\the nucleus", 3.1, "above", False),
    (1838, "1838", "Schleiden:\\\\plants", 3.0, "below", False),
    (1839, "1839", "Schwann:\\\\animals", 4.13, "above", False),
    (1856, "1855 to 1858", "Virchow: every\\\\cell from a cell", 4.3, "below", True),
]
assert [m[0] for m in MARKS] == sorted(m[0] for m in MARKS)


@figure("c1-01-cell-theory-timeline", size=(w(0.95), 2.1), alt="A line of years from 1660 to 1860 with six marks. 1665 Hooke names the cell. 1677 Leeuwenhoek's"
            " little animals. 1831 Brown describes the nucleus. 1838 Schleiden, plants are made of cells. 1839"
            " Schwann, animals too. 1855 to 1858 Virchow, every cell from a cell.")
def cell_theory_timeline(c):
    inches(c, w(0.95), 2.1)
    y = 1.0
    c.path([(0.05, y), (4.85, y)], color="ink", width=1.0, arrow="->")
    for year in range(1660, 1861, 40):
        c.tick((xof(year), y), (0, 1), length=3.0, color="muted")
        if year < 1860:                                 # the mark of Virchow stands beside the last tick
            c.text((xof(year), y - 0.03), str(year), pos="below", size="footnotesize", color="mutedtext")
    for yr, label, title, ax, side, accent in MARKS:
        x = xof(yr)
        col = "accent" if accent else "ink"
        s = 1 if side == "above" else -1
        c.point((x, y), color=col, r=2.4)
        c.polyline([(x, y + 0.06 * s), (x, y + 0.24 * s), (ax, y + 0.38 * s)], color="muted", width=0.5)
        rows = [label, title] if s < 0 else [label, title]
        lines(c, (ax, y + 0.4 * s), "\\\\".join(rows), pos=side, color=col)
