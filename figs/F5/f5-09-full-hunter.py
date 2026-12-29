"""F5, Chapter 9, fig:f5-09-full-hunter (section 6). The catch of a hunter that needs time for a meal, and what two
levels of the prey make of the run."""

from _f5_09 import CODE, axes, heads, pair, sheet, solve, w, words  # noqa: F401
from bhb.figlib import figure

SIZE = (w(1), 2.45)
MEAL = 0.25


@figure("f5-09-full-hunter", size=SIZE,
        alt="Three panels: a straight dashed line and a curve that bends towards a dotted level; a run that spirals in to a"
            " filled point; runs from inside and outside that end on one thick loop round an open point.")
def full_hunter(c):
    sheet(c, *SIZE)
    top = 1.8
    for x, name in ((0, "(a)"), (1.78, "(b)"), (3.44, "(c)")):
        words(c, x, 2.21, name, pos="right")
    f = axes(c, (0, 420), (0, 480), (0.4, 0.45, 1.6, top), [(t, str(t)) for t in (0, 200, 400)],
             [(t, str(t)) for t in (0, 200, 400)], "hares per km$^2$", "eaten a year")
    c.path([f(0, 0), f(118, 472)], color="ink", width=1.1, dash="dashed")
    c.path([f(x, 400 * 0.01 * x / (1 + 0.01 * x)) for x in range(0, 411, 10)], color="accent", width=1.5)
    c.path([f(0, 400), f(415, 400)], color="muted", width=0.9, dash="dotted")
    for x0, xmax, full, lim, ticks in ((2.08, 200, 200, 30, (0, 100, 200)), (3.76, 340, 400, 70, (0, 100, 200, 300))):
        g = axes(c, (0, xmax), (0, lim), (x0, 0.45, 3.28 if x0 < 3 else 5.03, top), [(t, str(t)) for t in ticks],
                 [(t, str(t)) for t in ((0, 10, 20, 30) if lim < 50 else (0, 20, 40, 60))], "hares per km$^2$", "lynx")
        rule = pair(full=full, h=MEAL)
        if full == 200:
            run = solve(rule, (180, 10), 60)
            c.path([g(*p) for p in run[::8]], color="accent", width=1.1)
            heads(c, g, run, (0.02, 0.06, 0.12), color="accent", width=1.1)
            c.point(g(100, 20), r=2.1)
        else:
            loop = solve(rule, (150, 20), 400)
            ends = [i for i in range(20000, len(loop) - 1) if loop[i][1] < 30 <= loop[i + 1][1]]
            ring = loop[ends[0]:ends[1]]
            c.path([g(*p) for p in ring[::8]], closed=True, color="accent", width=2.0)
            heads(c, g, ring, (0.05, 0.3), color="accent", width=2.0)
            inner = solve(rule, (125, 30), 62)
            c.path([g(*p) for p in inner[::8]], color="ink", width=0.7)
            heads(c, g, inner, (0.1,), width=0.7)
            outer = solve(rule, (330, 40), 26)
            c.path([g(*p) for p in outer[::8]], color="ink", width=0.7)
            heads(c, g, outer, (0.05,), width=0.7)
            c.point(g(100, 30), hollow=True, r=2.1)
