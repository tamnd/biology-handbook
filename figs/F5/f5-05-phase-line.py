"""F5, Chapter 5, fig:f5-05-phase-line. From six points to a curve to a phase line, for the made-up pond."""

from _f5_05 import CODE, Plot, pond, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Three panels above the same axis from 0 to 1,000 snails. Panel a: six dots at 0, 75, 100, 75, 0 and minus 125"
       " snails per month, on an arch. Panel b: the arch lies above zero between 0 and 800, where a plus sign stands,"
       " and below zero beyond 800, where a minus sign stands. Panel c: a level line with an open circle at 0, arrows"
       " to the right up to a filled circle at 800, and an arrow to the left from 1,000.")
TICKS = (0, 200, 400, 600, 800, 1000)
X0, X1 = 0.75, 4.85


@figure("f5-05-phase-line", size=(w(1), 3.6), panels=3, cols=1, alt=ALT)
def phase_line(a, b, c):
    a.view(0, 5.17, 0.09, 0.92)
    a.caption = "six answers"
    p = Plot(a, (X0, X1, 0.11, 0.62), (0, 1000), (-125, 115))
    p.frame((), (-100, 0, 100), "", "snails per month")
    p.line([(0, 0), (1000, 0)], color="muted", width=0.6)
    p.draw(pond, 0, 1000, color="light", width=1.0)
    for n in TICKS:
        a.point(p.at(n, pond(n)), r=2.0)

    b.view(0, 5.17, 0.15, 0.93)
    b.caption = "only the sign counts"
    p = Plot(b, (X0, X1, 0.18, 0.82), (0, 1000), (-125, 115))
    p.frame((), (0,), "", "")
    p.line([(0, 0), (1000, 0)], color="muted", width=0.6)
    up = [(8 * i, pond(8 * i)) for i in range(101)]
    down = [(800 + 2 * i, pond(800 + 2 * i)) for i in range(101)]
    b.region([p.at(*q) for q in up], "ink", k=0.88)
    b.region([p.at(*q) for q in down] + [p.at(1000, 0)], "ink", k=0.7)
    p.draw(pond, 0, 1000)
    b.text(p.at(400, 48), "$+$", size="large", color="ink")
    b.text(p.at(958, -40), "$-$", size="large", color="ink")

    c.view(0, 5.17, -0.46, 0.1)
    c.caption = "the phase line"
    p = Plot(c, (X0, X1, 0, 0.1), (0, 1000), (0, 1))
    c.path([p.at(0, 0), p.at(1000, 0)], color="muted", width=0.8)
    for n in TICKS:
        c.tick(p.at(n, 0), (0, 1))
        c.label(p.at(n, 0), "1{,}000" if n == 1000 else str(n), pos="below", size="footnotesize", gap=4)
    for s, e in ((90, 230), (320, 480), (560, 700), (980, 860)):
        c.arrow(p.at(s, 0), p.at(e, 0), width=1.5)
    p.rest(0, 0, stable=False)
    p.rest(800, 0)
    c.text((0.5 * (X0 + X1), -0.38), "\\strut snails in the pond")
