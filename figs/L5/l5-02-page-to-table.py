"""L5, Chapter 2, fig:l5-02-page-to-table (06-from-page-to-table.md). Page 14 of the notebook and its rows in the table, with
one row of page 15. Made up."""

from _l5_02 import CODE, LINE, PAPER, lines, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.1
COLS = [("page", 0.05, 0.38), ("date", 0.43, 0.85), ("start", 1.28, 0.47), ("min", 1.75, 0.35), ("place", 2.1, 0.68), ("kind", 2.78, 1.0),
        ("n", 3.78, 0.32), ("sure", 4.1, 0.62)]
ROWS = [["14", "2026-03-14", "06:30", "10", "Corner 1", "tree sparrow", "4", "sure"],
        ["14", "2026-03-14", "06:30", "10", "Corner 1", "pigeon", "7", "sure"],
        ["14", "2026-03-14", "06:30", "10", "Corner 1", "cat", "0", "sure"],
        ["14", "2026-03-14", "06:30", "10", "Corner 1", "dove", "1", "unsure"],
        ["15", "2026-03-15", "06:31", "10", "Corner 1", "cat", "NA", ""]]


@figure("l5-02-page-to-table", size=(W, H), aspect="equal",
        alt="Above, a small notebook page 14 with a head and a foot. Head: When 2026-03-14, 06:30 to 06:40; Where Corner 1. Foot: tree"
            " sparrow 4, pigeon 7, cat 0. Arrows lead from the head and the foot down to a table. The table has the columns page,"
            " date, start, min, place, kind, n and sure. Rows: page 14, tree sparrow 4 sure; pigeon 7 sure; cat 0 sure; dove 1"
            " unsure. The last row is page 15, cat, NA. A note says: one row for each kind at each visit; the head is in every row.")
def page_to_table(c):
    c.view(0, W, 0, H)
    c.polygon([(0.05, 1.86), (3.3, 1.86), (3.3, H - 0.04), (0.05, H - 0.04)], fill=PAPER, color="ink", width=0.9)
    c.segment((0.05, 2.4), (3.3, 2.4), color="muted", width=0.7)
    c.text((0.13, 2.9), "\\strut When", pos="right", color="mutedtext")
    c.text((0.66, 2.9), "\\strut 2026-03-14, 06:30 to 06:40", pos="right")
    c.text((0.13, 2.9 - LINE), "\\strut Where", pos="right", color="mutedtext")
    c.text((0.66, 2.9 - LINE), "\\strut Corner 1, bench by the wall", pos="right")
    c.text((0.13, 2.9 - 2 * LINE), "\\strut ...", pos="right", color="mutedtext")
    c.text((0.13, 2.22), "\\strut tree sparrow \\textbf{4}", pos="right")
    c.text((1.35, 2.22), "\\strut pigeon \\textbf{7}", pos="right")
    c.text((2.45, 2.22), "\\strut cat \\textbf{0}", pos="right")
    c.text((0.13, 2.22 - LINE), "\\strut page 14", pos="right")
    lines(c, 3.5, 2.86, ["one row for", "each kind at", "each visit;", "the head is", "in every row"], pos="right", color="accent")
    c.path([(1.12, 1.84), (1.12, 1.52)], color="accent", width=1.3, arrow="->")
    c.path([(2.9, 1.84), (3.2, 1.52)], color="accent", width=1.3, arrow="->")
    top, h = 1.46, 0.225
    x0, x1 = COLS[0][1], COLS[-1][1] + COLS[-1][2] + 0.5
    c.polygon([(x0, top - h), (x1, top - h), (x1, top), (x0, top)], fill=tint("ink", 0.85), color=None)
    for name, x, _ in COLS:
        c.text((x + 0.05, top - h / 2), "\\strut " + name, pos="right", color="mutedtext")
    for r, row in enumerate(ROWS):
        y = top - h * (r + 1)
        if r == 2:
            c.polygon([(x0, y - h), (x1, y - h), (x1, y), (x0, y)], fill=tint("accent", 0.87), color=None)
        c.segment((x0, y), (x1, y), color="muted", width=0.6)
        for (name, x, _), one in zip(COLS, row):
            if one:
                c.text((x + 0.05, y - h / 2), "\\strut " + one, pos="right")
    c.segment((x0, top - h * 6), (x1, top - h * 6), color="muted", width=0.6)
