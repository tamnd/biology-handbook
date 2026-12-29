"""F5, Chapter 9, fig:f5-09-summary (summary.md). The chapter in three pictures: the two influences, the rings of the
simplest pair, and one loop for all starts."""

from _f5_09 import CODE, heads, pair, sheet, solve, w, words  # noqa: F401
from bhb.figlib import figure
from bhb.figlib import physics as ph

SIZE = (w(1), 1.95)


def bare(c, box, xr, yr):
    x0, y0, x1, y1 = box
    f = ph.Frame(c, xr, yr, box=box)
    c.segment((x0, y0), (x1 + 0.06, y0), width=0.6, arrow="->")
    c.segment((x0, y0), (x0, y1 + 0.06), width=0.6, arrow="->")
    words(c, (x0 + x1) / 2, y0 - 0.15, "prey")
    words(c, x0 + 0.02, y1 + 0.17, "hunters", pos="right")
    return lambda x, y: tuple(float(q) for q in f(x, y))


@figure("f5-09-summary", size=SIZE,
        alt="Three panels: two boxes, prey and hunters, with a plus arrow and a minus arrow; three closed rings round a"
            " point; one thick loop round an open point with a run from inside and one from outside.")
def summary(c):
    sheet(c, *SIZE)
    for x, name in ((0.0, "(a)"), (1.95, "(b)"), (3.6, "(c)")):
        words(c, x, 1.7, name, pos="right")
    for y, name in ((0.3, "prey"), (1.05, "hunters")):
        c.rounded_rect(0.42, y, 1.28, y + 0.34, 0.07, color="ink", width=1.0, fill="white")
        words(c, 0.85, y + 0.17, name)
    c.segment((0.66, 0.64), (0.66, 1.05), width=0.9, dash="dashed", arrow="->")
    c.segment((1.04, 1.05), (1.04, 0.64), width=0.9, dash="dashed", arrow="->")
    words(c, 0.6, 0.845, "$+$", pos="left")
    words(c, 1.1, 0.845, "$-$", pos="right")
    f = bare(c, (2.22, 0.3, 3.42, 1.42), (0, 155), (0, 52))
    for x0, turn in ((75, 10.1), (110, 10.45), (150, 11.18)):
        run = solve(pair(), (x0, 20), turn)[:-1]
        c.path([f(*p) for p in run[::5]], closed=True, color="ink", width=0.9)
        heads(c, f, run, (0.1,), width=0.9)
    c.point(f(50, 20), r=1.9)
    g = bare(c, (3.86, 0.3, 5.06, 1.42), (0, 340), (0, 71))
    rule = pair(full=400, h=0.25)
    loop = solve(rule, (150, 20), 400)
    ends = [i for i in range(20000, len(loop) - 1) if loop[i][1] < 30 <= loop[i + 1][1]]
    ring = loop[ends[0]:ends[1]]
    c.path([g(*p) for p in ring[::8]], closed=True, color="accent", width=2.0)
    heads(c, g, ring, (0.05, 0.3), color="accent", width=2.0)
    for start, years in (((125, 30), 62), ((330, 42), 26)):
        run = solve(rule, start, years)
        c.path([g(*p) for p in run[::8]], color="ink", width=0.7)
    c.point(g(100, 30), hollow=True, r=1.9)
