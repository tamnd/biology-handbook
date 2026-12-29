"""F7, Chapter 12, fig:f7-12-cut-and-repair. One cut by Cas9 and two ways of the cell to mend it."""

from _f7_12 import CODE, WARN, blob, inch, lines, say, stripes  # noqa: F401
from bhb.figlib import figure


ROW = 0.115  # half the distance of the two strands


def strands(c, x0, x1, y, color="series1", lost=(), new=()):
    """Two strands with one rung for each letter."""
    n = round((x1 - x0) / 0.085)
    for s in (-1, 1):
        c.segment((x0, y + s * ROW), (x1, y + s * ROW), color=color, width=2.0)
    for k in range(n):
        x = x0 + (k + 0.5) * (x1 - x0) / n
        c.segment((x, y - ROW), (x, y + ROW), color="series2" if k in new else "muted", width=2.6 if k in new else 0.9)


@figure(
    "f7-12-cut-and-repair",
    size=(5.29, 3.5),
    alt=(
        "At the top, Cas9 with its guide RNA sits on a stretch of DNA and has cut both strands. Two arrows lead "
        "down. On the left the ends are joined again and two letters are missing, marked in orange. On the right "
        "a loose piece with matching ends serves as a pattern, and a planned change stands in the DNA."
    ))
def cut_and_repair(c):
    inch(c)
    m, top = 2.6, 1.55
    blob(c, m, top + 0.02, 0.62, WARN, seed=4, bump=0.1)
    strands(c, m - 1.75, m - 0.03, top)
    strands(c, m + 0.03, m + 1.75, top)
    c.polyline([(m - 0.1, top + 0.24), (m + 0.02, top + 0.02), (m - 0.02, top - 0.02), (m + 0.1, top - 0.24)], color="series2", width=1.8)
    c.spline([(m - 0.52, top + 0.2), (m - 0.2, top + 0.24), (m - 0.05, top + 0.42), (m + 0.12, top + 0.5), (m + 0.3, top + 0.4)], color="ink", width=2.0)
    lines(c, (m + 0.92, top + 0.52), "guide RNA", pos="right", align="left", gap=0)
    c.segment((m + 0.33, top + 0.42), (m + 0.9, top + 0.52), color="muted", width=0.7)
    say(c, m - 0.92, top + 0.52, "Cas9", pos="left", gap=0)
    c.segment((m - 0.9, top + 0.52), (m - 0.48, top + 0.4), color="muted", width=0.7)
    say(c, m - 1.8, top, "DNA", pos="left", gap=0)
    for s in (-1, 1):
        c.arrow((m + s * 0.55, top - 0.7), (m + s * 1.05, top - 1.02), color="muted", width=1.4)
    x = 1.25
    say(c, x, 0.36, "the ends are joined")
    y = -0.12
    for a, b in ((x - 1.1, x - 0.085), (x + 0.085, x + 1.1)):
        strands(c, a, b, y)
    for s in (-1, 1):
        c.segment((x - 0.085, y + s * ROW), (x + 0.085, y + s * ROW), color="series2", width=2.0, dash="dashed")
    c.arrow((x, y - 0.42), (x, y - 0.17), color="series2", width=1.0)
    say(c, x, y - 0.56, "two letters are missing", color="series2")
    x = 3.97
    say(c, x, 0.36, "a pattern is copied")
    y = -0.12
    stripes(c, x - 0.75, x - 0.2, y, 0.14, 1)
    stripes(c, x + 0.2, x + 0.75, y, 0.14, -1)
    c.rounded_rect(x - 0.2, y - 0.07, x + 0.2, y + 0.07, 0.01, fill="series2", color="ink", width=0.8)
    c.arrow((x, y - 0.12), (x, y - 0.32), color="muted", width=1.2)
    strands(c, x - 1.1, x + 1.1, y - 0.5, new=(11, 12, 13, 14))
    say(c, x, y - 0.8, "a planned change", color="series2")
