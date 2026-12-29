"""F11, Chapter 13, fig:summary. The problem, the debate and the answers in three columns."""

from _f11_13 import CODE, box, gate, hand, hx, mid, paper, stone, w  # noqa: F401
from bhb.figlib import figure

COL = [0.86, 2.645, 4.43]


@figure("f11-13-summary", size=(w(1), 2.75), aspect="equal",
        alt="Three columns. First column, the problem: a sheet of paper with one arrow to a hand that helps and one "
            "arrow to a hand that harms; below it the words one result, two uses. Second column, the debate: a balance "
            "with a stone on each side; the left stone reads learn in time, the right stone reads nobody unasked; "
            "below stands facts and values. Third column, the answers: three gates in a row, the scientist, the "
            "institution, the one who pays, and the words ask before the start.")
def summary(c):
    for x, head, foot in zip(COL, ("the problem", "the debate", "the answers"),
                             ("one result, two uses", "facts and values", "ask before the start")):
        box(c, x - 0.84, 0.03, x + 0.84, 2.71, fill="white", color="muted", width=0.8)
        box(c, x - 0.84, 2.41, x + 0.84, 2.71, fill=hx("CDD1D8"), color="muted", width=0.8)
        mid(c, x, 2.56, head)
        mid(c, x, 0.2, foot)
    # the problem
    x = COL[0]
    paper(c, x - 0.23, 1.62, 0.46, 0.62, rows=6)
    for d, name in ((-1, "helps"), (1, "harms")):
        c.segment((x + d * 0.17, 1.54), (x + d * 0.4, 1.24), color="ink", width=1.4, arrow="->")
        hand(c, x + d * 0.46, 0.94, 0.95, face=d, fill="white" if d < 0 else hx("9AA1AB"))
        mid(c, x + d * 0.46, 0.56, name)
    # the debate
    x = COL[1]
    c.path([(x - 0.22, 0.42), (x + 0.22, 0.42), (x, 0.62)], closed=True, color="ink", width=1.0, fill=hx("E3D8C6"))
    c.segment((x, 0.55), (x, 2.12), color="ink", width=2.0)
    c.segment((x - 0.44, 2.05), (x + 0.44, 2.05), color="ink", width=2.0)
    c.circle((x, 2.12), 0.05, color="ink", width=0.9, fill="white")
    for d, lines in ((-1, ("learn", "in time")), (1, ("nobody", "unasked"))):
        m = x + d * 0.44
        for e in (-1, 1):
            c.segment((m, 2.05), (m + e * 0.34, 1.02), color="muted", width=0.8)
        stone(c, m - 0.31, 1.07, m + 0.31, 1.52, "value", 0.06)
        mid(c, m, 1.295, lines)
        c.path([(m - 0.38, 1.03), (m + 0.38, 1.03), (m + 0.26, 0.93), (m - 0.26, 0.93)], closed=True, color="ink",
               width=1.0, fill=hx("E3D8C6"))
    # the answers: three gates, one above the other, on one way
    x = COL[2]
    c.segment((x - 0.52, 0.42), (x - 0.52, 2.3), color="muted", width=1.6)
    for k, lines in enumerate(("the scientist", "the institution", "the one who pays")):
        h = 1.78 - 0.62 * k
        gate(c, x - 0.52, h, 0.74)
        c.text((x - 0.3, h + 0.2), lines, pos="right", size="footnotesize")
