"""C1, Chapter 1, fig:cell-theory-timeline. The cell theory on a line of years, from the first sight of a cell to the

rule that every cell comes from a cell.
"""

from _c1_01 import CODE, w  # noqa: F401
from bhb.figlib import figure

Y0, Y1 = 1660, 1860


def xof(year):
    return (year - Y0) / (Y1 - Y0) * 12.0


# year, label, two-line title, anchor x for the label, side, accent
MARKS = [
    (1665, "1665", ["Hooke names", "the cell"], 0.4, "above", False),
    (1677, "1677", ["Leeuwenhoek's", "little animals"], 1.3, "below", False),
    (1831, "1831", ["Brown sees", "the nucleus"], 5.3, "above", False),
    (1838, "1838", ["Schleiden:", "plants"], 4.7, "below", False),
    (1839, "1839", ["Schwann:", "animals"], 8.0, "above", False),
    (1856, "1855 to 1858", ["Virchow: every", "cell from a cell"], 8.7, "below", True),
]
assert [m[0] for m in MARKS] == sorted(m[0] for m in MARKS)


@figure("c1-01-cell-theory-timeline", size=(w(0.95), 2.6), aspect="auto",
        alt="A line of years from 1660 to 1860 with six marks, each joined by a thin line to a label. 1665 Hooke names"
            " the cell. 1677 Leeuwenhoek's little animals. 1831 Brown sees the nucleus. 1838 Schleiden, plants. 1839"
            " Schwann, animals. 1855 to 1858 Virchow, every cell from a cell, the last mark, in the accent colour.")
def cell_theory_timeline(c):
    c.path([(-0.3, 0), (12.3, 0)], color="ink", width=1.0, arrow="->")
    for year in range(1660, 1861, 40):
        c.tick((xof(year), 0), (0, 1), length=3.0, color="muted")
        c.text((xof(year), -0.05), str(year), pos="below", size="footnotesize", color="mutedtext")
    for yr, label, title, ax, side, accent in MARKS:
        x = xof(yr)
        col = "accent" if accent else "ink"
        sign = 1 if side == "above" else -1
        c.point((x, 0), color=col, r=2.4)
        c.segment((x, sign * 0.06), (ax, sign * 0.5), color="muted", width=0.5)
        c.text((ax, sign * 0.55), label, pos=side, size="footnotesize", color=col)
        for k, line in enumerate(title):
            c.text((ax, sign * (1.05 + 0.5 * k)), line, pos=side, size="footnotesize")
