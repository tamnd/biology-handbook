"""F5, Chapter 14, fig:f5-14-misfit-curve (02-the-smallest-misfit.md). The misfit against the half point, and the best
curve over the seven tubes."""

from _f5_14 import CODE, axes, best_top, fit, rate, sheet, tubes, w, words  # noqa: F401
from bhb.figlib import figure

SIZE = (w(1), 2.45)
TRIED = (10, 15, 16, 17, 18, 19, 20, 25, 30)


@figure("f5-14-misfit-curve", size=SIZE,
        alt="Panel a: the misfit falls steeply from 47.7 at the half point 10 to 2.26 at 17.9 and climbs slowly to 43"
            " at 30. Panel b: seven dots, the best curve, a dashed line at 39.1 and a dotted line at 17.9.")
def misfit(c):
    sheet(c, *SIZE)
    s, v = tubes()
    top, half = fit(s, v)
    words(c, 0.0, 2.2, "(a)", pos="right")
    words(c, 2.7, 2.2, "(b)", pos="right")
    f = axes(c, (5, 35), (0, 60), (0.45, 0.48, 2.3, 1.8), [(q, str(q)) for q in (10, 20, 30)],
             [(q, str(q)) for q in (0, 20, 40, 60)], "half point (mmol/L)", "misfit", drop=0.33)
    xs = [9.2 + (34 - 9.2) * i / 120 for i in range(121)]
    c.path([f(x, best_top(s, v, x)[1]) for x in xs if best_top(s, v, x)[1] < 60], color="accent", width=1.2)
    for x in TRIED:
        c.point(f(x, best_top(s, v, x)[1]), r=1.7)
    c.segment(f(half, 16), f(half, 5), width=0.8, arrow="->")
    words(c, *f(half, 22), "17.9")
    g = axes(c, (0, 350), (0, 45), (3.2, 0.48, 5.0, 1.8), [(q, str(q)) for q in (0, 100, 200, 300)],
             [(q, str(q)) for q in (0, 20, 40)], "sugar (mmol/L)", "millidegrees per minute", drop=0.33)
    c.segment(g(0, top), g(350, top), color="muted", width=0.7, dash="dashed")
    c.path([g(half, 0), g(half, rate(half, top, half))], color="muted", width=0.8, dash="dotted")
    c.path([g(350 * (i / 120) ** 2, rate(350 * (i / 120) ** 2, top, half)) for i in range(121)], color="accent",
           width=1.2)
    for p in zip(s, v):
        c.point(g(*p), r=1.7)
    words(c, *g(120, 43.4), "39.1", pos="center")
    words(c, *g(half + 4, 6), "17.9", pos="right")
