"""L1, Chapter 5, fig:l1-05-once-or-many. (a) A drawing of two lives of a female fish. (b) The break-even line of the
model: extra young B - m = s_a / s_j. The three points are made-up cases of the text."""

from _l1_05 import CODE, frame, salmon, say, w  # noqa: F401
from bhb.figlib import figure

CASES = [(1.0, "A"), (8.0, "B"), (0.5, "C")]       # s_a / s_j


def brood(c, x, y, n):
    """n eggs in a heap in rows of five."""
    for k in range(n):
        c.circle((x + 0.2 * (k % 5) - 0.4, y + 0.19 * (k // 5)), 0.085, fill="accent", color="ink", width=0.4)


@figure("l1-05-once-or-many", size=(w(1), 2.8), panels=2, cols=2, aspect="auto",
        alt="Two panels. Panel a, two lives as lines of time: the upper fish has one large heap of eggs and lies"
            " dead beside it; the lower fish has three small heaps and lives on after the first two. Panel b: a"
            " line rises from the origin. The axis below is the chance of an adult to live a year divided by that"
            " of a young one, the axis at the left the number of extra young. Above the line breeding once leaves"
            " more, below it breeding many times. Dots on the line: C at 0.5, A at 1 and B at 8.")
def once_or_many(a, b):
    a.view(0, 6.2, -0.35, 6.05)
    say(a, 0.1, 5.2, "once", pos="right", gap=0)
    say(a, 0.1, 2.3, "many times", pos="right", gap=0)
    a.path([(1.35, 3.75), (4.35, 3.75)], color="ink", width=1.1)
    salmon(a, 0.75, 4.2, s=0.52)
    brood(a, 3.7, 3.98, 20)
    a.segment((4.35, 3.6), (4.35, 3.9), color="ink", width=1.1)
    salmon(a, 5.25, 3.75, s=0.52, dead=True, flip=True)
    a.path([(1.35, 0.75), (5.9, 0.75)], color="ink", width=1.1)
    salmon(a, 0.75, 1.2, s=0.52)
    for x in (2.6, 3.95, 5.3):
        brood(a, x, 0.98, 5)
    a.segment((5.9, 0.6), (5.9, 0.9), color="ink", width=1.1)
    a.caption = "two lives"
    frame(b, (0, 10), (0, 10), r"$s_a / s_j$", "extra young", xticks=(0, 2, 4, 6, 8, 10), yticks=(0, 2, 4, 6, 8, 10))
    b.path([(0, 0), (9.8, 9.8)], color="accent", width=1.7)
    for x, name in CASES:
        b.point((x, x), color="ink", r=2.8)
    b.label((0.5, 0.5), "C", pos="above", gap=5)
    b.label((1, 1), "A", pos="right", gap=5)
    b.label((8, 8), "B", pos="below right", gap=3)
    b.text((3.1, 7.7), "once", pos="center")
    b.text((6.9, 3.0), "many times", pos="center")
    b.caption = "who leaves more"
