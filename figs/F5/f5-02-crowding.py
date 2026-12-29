"""F5, Chapter 2, fig:f5-02-crowding (03-a-year-with-a-crowd.md). The growth per head as a straight line, and the rule
that follows from it, for a factor of 1.5 and room for 1,000 plants."""

from _f5_02 import CODE, K, axes, crowded, sheet, w, words  # noqa: F401
from bhb.figlib import figure

SIZE = (w(1), 2.3)


@figure("f5-02-crowding", size=SIZE,
        alt="Panel a: a line of the growth per head falls from 0.5 through zero at 1,000 plants. Panel b: a curve of"
            " the plants next year runs above a dashed diagonal and meets it at 1,000.")
def crowding(c):
    sheet(c, *SIZE)
    words(c, 0.0, 2.05, "(a)", pos="right")
    words(c, 2.72, 2.05, "(b)", pos="right")
    f = axes(c, (0, 1200), (-0.1, 0.5), (0.5, 0.45, 2.3, 1.7), [(0, "0"), (500, "500")],
             [(0, "0"), (0.5, "0.5")], "plants this year", "growth per head", drop=0.33)
    c.segment(f(0, 0), f(1200, 0), color="muted", width=0.6, dash="dashed")
    c.path([f(0, 0.5), f(1200, -0.1)], color="accent", width=1.4)
    c.point(f(K, 0), r=2.2)
    c.text(f(K, 0), "$K$", pos="above right", gap=4)
    c.tick(f(K, -0.1), (0, 1))
    c.text(f(K, -0.1), "1,000", pos="below", size="footnotesize", gap=2.6, tick=True)
    g = axes(c, (0, 1200), (0, 1200), (3.3, 0.45, 5.0, 1.7), [(0, "0"), (500, "500"), (1000, "1,000")],
             [(0, "0"), (500, "500"), (1000, "1,000")], "plants this year", "plants next year", drop=0.33)
    c.segment(g(0, 0), g(1200, 1200), color="muted", width=0.6, dash="dashed")
    c.path([g(12 * i, crowded(12 * i, 1.5)) for i in range(101)], color="accent", width=1.4)
    c.point(g(K, K), r=2.2)
