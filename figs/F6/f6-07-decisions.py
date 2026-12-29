"""F6, Chapter 7, fig:f6-07-decisions. Each row goes through a check to one of two doors."""

from _f6_07 import GLASS, HOLE, STONE, cells, code, rows, say, sheet, w
from bhb.figlib import figure

W, H = w(1), 2.78


@figure("f6-07-decisions", size=(W, H), aspect="equal",
        alt="Four rows of a table, lines 2 to 5 of the file, wait at a gate with the word check. One arrow leads "
            "up to a box birds with the first three rows. Another leads down to a sheet skipped, which says: line "
            "5, left out, flipper length is NA.")
def decisions(c):
    c.view(0, W, 0, H)
    first = [[str(n + 2), r["Species"].split()[0], r["Flipper Length (mm)"], r["Body Mass (g)"]] for n, r in enumerate(rows()[:4])]
    assert first[3] == ["5", "Adelie", "NA", "NA"] and first[0][2:] == ["181", "3750"]
    say(c, 0.21, 2.10, "line")
    cells(c, 0.02, 1.98, [0.36, 0.62, 0.42, 0.50], 0.30, first, header=False, tinted=((3, 2), (3, 3)))
    # the gate: two posts, a beam and a bar
    x, y = 2.34, 0.92
    for u in (x, x + 0.58):
        c.polygon([(u, y - 0.12), (u + 0.09, y - 0.12), (u + 0.09, y + 0.98), (u, y + 0.98)], fill=STONE, color="ink", width=0.9)
    c.polygon([(x - 0.07, y + 0.98), (x + 0.74, y + 0.98), (x + 0.74, y + 1.24), (x - 0.07, y + 1.24)], fill=GLASS, color="ink", width=1.0)
    say(c, x + 0.335, y + 1.11, "check")
    # one row goes through
    for i in range(3):
        c.polygon([(x + 0.14 + 0.13 * i, y + 0.38), (x + 0.27 + 0.13 * i, y + 0.38), (x + 0.27 + 0.13 * i, y + 0.54), (x + 0.14 + 0.13 * i, y + 0.54)], fill="white", color="ink", width=0.8)
    c.segment((x - 0.12, y - 0.12), (x + 0.79, y - 0.12), color="ink", width=1.2)
    c.arrow((1.96, y + 0.46), (x - 0.04, y + 0.46), width=1.4)
    # the box of birds
    code(c, 4.44, 2.62, "birds")
    cells(c, 3.62, 2.46, [0.66, 0.46, 0.52], 0.30, [r[1:] for r in first[:3]], header=False)
    c.arrow((x + 0.72, y + 0.66), (3.55, 2.02), width=1.4)
    # the sheet of decisions
    code(c, 4.36, 1.24, "skipped")
    sheet(c, 3.40, 0.30, 1.86, 0.80)
    c.polygon([(3.48, 0.40), (5.18, 0.40), (5.18, 0.88), (3.48, 0.88)], fill=HOLE, color=None)
    code(c, 3.52, 0.76, "line 5: left out,", pos="right")
    code(c, 3.52, 0.53, r"flipper length is \textquotedbl{}NA\textquotedbl{}", pos="right")
    c.arrow((x + 0.72, y + 0.26), (3.34, 0.72), width=1.4)
