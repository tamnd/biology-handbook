"""F11, Chapter 13, fig:who-decides. Five gates between an idea and a printed paper."""

from _f11_13 import CODE, STONE, box, bracket, gate, hx, mid, paper, w  # noqa: F401
from bhb.figlib import figure

XS = (1.1, 1.99, 2.88, 3.68, 4.38)
NAMES = ("the scientist", "the institution", ("the one", "who pays"), "the work", "the journal")


@figure("f11-13-who-decides", size=(w(1), 2.75), aspect="equal",
        alt="A path from left to right that begins at a light bulb, the idea, and ends at a printed paper. Five gates "
            "stand on it: the scientist, the institution, the one who pays, the work itself drawn as a closed door, "
            "and the journal. The state is a bar above the whole path, which reads: the state sets the rules. Below "
            "the path a wedge grows from left to right. It reads: what a stop costs. Under the first three gates "
            "stands: before the work. Under the last gate stands: after the work.")
def who_decides(c):
    box(c, 0.02, 2.45, 5.27, 2.72, fill=hx("CDD1D8"), width=1.0)
    mid(c, 2.645, 2.585, "the state sets the rules")
    y = 1.62
    c.segment((0.45, y - 0.03), (4.7, y - 0.03), color="muted", width=2.2, arrow="->")
    # the idea: a light bulb
    c.circle((0.27, y + 0.24), 0.16, color="ink", width=1.0, fill=hx("FBF3C8"))
    box(c, 0.2, y - 0.04, 0.34, y + 0.1, fill=STONE, width=0.9)
    c.segment((0.2, y + 0.03), (0.34, y + 0.03), color="ink", width=0.7)
    for dx, dy in ((-0.17, 0.17), (0, 0.24), (0.17, 0.17)):
        c.segment((0.27 + 1.15 * dx, y + 0.24 + 1.15 * dy), (0.27 + 1.5 * dx, y + 0.24 + 1.42 * dy), color="ink", width=1.0)
    mid(c, 0.27, y - 0.3, "the idea")
    for k, x in enumerate(XS):
        gate(c, x, y, 1.0, closed=k == 3)
        mid(c, x, y - 0.3, NAMES[k])
    paper(c, 4.8, y - 0.04, 0.4, 0.54, rows=6)
    mid(c, 5.0, y - 0.3, "the paper")
    bracket(c, 0.72, 3.24, 1.03, 0.07)
    mid(c, 1.98, 0.87, "before the work")
    bracket(c, 4.02, 4.74, 1.03, 0.07)
    mid(c, 4.38, 0.87, "after the work")
    c.path([(0.1, 0.1), (5.24, 0.1), (5.24, 0.64)], closed=True, color="ink", width=0.9, fill=STONE)
    mid(c, 3.9, 0.24, "what a stop costs")
