"""A2, Chapter 2, fig:a2-02-reference-interval. A bell curve with the mean 36.8 and the standard deviation 0.4 (Mackowiak and others 1992), and 40 healthy
people of whom 2 lie outside the limits."""

from _a2_02 import CODE, PALE, RED, Plot, bell, closed, oval, put, say, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Left: a bell curve of body temperature from 35.6 to 38.0 degrees with its middle at 36.8. The area between 36.0 and 37.6 is pale and has the label 95 of 100. The two tails outside are coloured. Right: 40"
       " small round heads in five rows of eight, 38 of them pale and 2 coloured, with the label 2 of 40 healthy people are outside.")
OUT = {(1, 5), (3, 2)}          # row and place of the two who lie outside


def small_head(c, x, y, s, out):
    q = put(x, y, s)
    fill = RED if out else PALE
    for m in (1, -1):
        c.polygon(q(oval(m * 0.40, 0.0, 0.07, 0.12, 14)), fill=fill, color="ink", width=0.7)
    c.polygon(q(oval(0, 0, 0.40, 0.47, 40)), fill=fill, color="ink", width=1.0)
    for m in (1, -1):
        c.circle(tuple(q([(m * 0.14, 0.05)])[0]), 0.045 * s, fill="ink", color=None)
    c.spline([tuple(p) for p in q([(-0.13, -0.17), (0, -0.21), (0.13, -0.17)])], width=0.8, cap="round")


@figure("a2-02-reference-interval", size=(w(1), 2.6), panels=2, cols=2, alt=ALT)
def interval(a, b):
    assert abs(36.8 - 1.96 * 0.4 - 36.0) < 0.02 and abs(36.8 + 1.96 * 0.4 - 37.6) < 0.02
    a.view(0, 2.62, 0, 2.27)
    p = Plot(a, (0.12, 2.48, 0.50, 1.98), (35.6, 38.0), (0, 1.05))
    bell(p, 36.8, 0.4, 35.6, 38.0, 36.0, 37.6)
    x0, x1, y0, _ = p.box
    a.path([(x0, y0), (x1, y0)], width=0.7)
    for t in (36.0, 36.8, 37.6):
        q = p.at(t, 0)
        a.path([q, (q[0], q[1] - 0.04)], width=0.7)
        say(a, q[0], q[1] - 0.14, f"{t:.1f}")
    say(a, (x0 + x1) / 2, y0 - 0.34, "body temperature (°C)")
    say(a, *p.at(36.8, 0.42), "95 of 100")
    a.caption = "the limits"
    b.view(0, 2.62, 0, 2.27)
    for i in range(5):
        for j in range(8):
            small_head(b, 0.26 + 0.30 * j, 1.98 - 0.335 * i, 0.255, (i, j) in OUT)
    say(b, 1.31, 0.30, "2 of 40 healthy people are outside")
    b.caption = "forty healthy people"
