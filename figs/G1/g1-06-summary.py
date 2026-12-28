"""G1, Chapter 6, fig:summary. One dihybrid cross, four ways for the classes to fuse. The plain nine to three to

three to one is at the top; below it the same four groups fuse into nine to seven, nine to three to four, twelve to
three to one and fifteen to one, one row for each way a shared pathway joins the groups.
"""

from _g1_06 import CODE, w  # noqa: F401
from bhb.figlib import figure

C1 = "#7C3A8D"
C2 = "#2F7D8C"
C3 = "#C0662B"
C4 = "#6B7280"
_COUNTS = [9, 3, 3, 1]

OUTCOMES = [
    ([C1, C2, C2, C2], "9:7, complementary"),
    ([C1, C2, C3, C3], "9:3:4, recessive epistasis"),
    ([C1, C1, C2, C3], "12:3:1, dominant epistasis"),
    ([C1, C1, C1, C2], "15:1, duplicate genes"),
]


def _blocks(c, xb, y, colours, u=0.22, h=0.38, nums=False):
    x = xb
    for count, col in zip(_COUNTS, colours):
        wdt = count * u
        c.polygon([(x, y), (x + wdt, y), (x + wdt, y + h), (x, y + h)], fill=col, color="white", width=0.8)
        if nums:
            c.text((x + wdt / 2, y + h + 0.02), str(count), pos="above", size="scriptsize", color="mutedtext")
        x += wdt
    return x


@figure("g1-06-summary", size=(w(0.95), 3.3), aspect="equal",
        alt="At the top, the four groups of the dihybrid cross drawn as blocks of nine, three, three and one, labelled"
            " nine to three to three to one. Four arrows lead down to four fused ratios. The first, with the last"
            " three blocks merged, reads nine to seven, complementary. The second, with the one block merged into a"
            " three block, reads nine to three to four, recessive epistasis. The third, with the nine and one three"
            " block merged, reads twelve to three to one, dominant epistasis. The fourth, with all but the lone block"
            " merged, reads fifteen to one, duplicate genes. A line below reads: one cross, four ways for the classes"
            " to fuse.")
def summary(c):
    # the plain ratio at the top
    xb, u, h = 0.5, 0.17, 0.25
    end = _blocks(c, xb, 2.75, [C1, C2, C3, C4], u=u, h=h, nums=True)
    c.text((end + 0.14, 2.75 + h / 2), "9 : 3 : 3 : 1", pos="right", size="footnotesize")

    # four fused outcomes below, each reached by an arrow from one line at the left
    ys = [2.05, 1.55, 1.05, 0.55]
    c.segment((xb - 0.06, 2.75 + h / 2), (0.1, 2.75 + h / 2), color="muted", width=0.8)
    c.segment((0.1, 2.75 + h / 2), (0.1, ys[-1] + h / 2), color="muted", width=0.8)
    for y, (colours, name) in zip(ys, OUTCOMES):
        end = _blocks(c, xb, y, colours, u=u, h=h)
        c.text((end + 0.14, y + h / 2), name, pos="right", size="footnotesize", color="mutedtext")
        c.arrow((0.1, y + h / 2), (xb - 0.06, y + h / 2), color="muted", width=0.8)

    c.text((2.4, 0.15), "one cross, four ways for the classes to fuse", pos="center", size="footnotesize")
