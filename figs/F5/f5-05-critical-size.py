"""F5, Chapter 5, fig:f5-05-critical-size. A made-up colony of seabirds with a critical size of 50 pairs."""

from _f5_05 import CODE, Plot, colony, rest, run, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two panels. Panel a: the rate curve for 0 to 450 pairs dips a little below zero between 0 and 50, rises to"
       " about 77 pairs per year near 276, and falls through zero at 400. Under it lies a phase line with a filled circle"
       " at 0, an open circle at 50 and a filled circle at 400. Panel b: pairs against years from 0 to 40. From 48 pairs"
       " the line sinks to zero, from 52 it climbs to 400, and from 450 it falls to 400.")


@figure("f5-05-critical-size", size=(w(1), 2.95), panels=2, cols=2, alt=ALT)
def critical_size(a, b):
    for c in (a, b):
        c.view(0, 2.52, 0, 2.54)
    a.caption = "the rate and the phase line"
    p = Plot(a, (0.42, 2.36, 0.86, 2.14), (0, 450), (-95, 90))
    p.frame((), (-80, 0, 80), "", "pairs per year")
    p.line([(0, 0), (450, 0)], color="muted", width=0.6)
    p.draw(colony, 0, 450)
    y = 0.52
    a.path([(0.42, y), (2.36, y)], color="muted", width=0.8)
    for n in (0, 50, 400):
        x = p.at(n, 0)[0]
        a.path([(x, p.at(0, 0)[1]), (x, y)], color="muted", width=0.5, dash="dotted")
    for n in (0, 100, 200, 300, 400):
        a.tick((p.at(n, 0)[0], y), (0, 1))
        a.label((p.at(n, 0)[0], y), str(n), pos="below", size="footnotesize", gap=4)
    x = [p.at(n, 0)[0] for n in (0, 50, 400)]
    a.arrow((x[1] - 0.045, y), (x[0] + 0.05, y), width=1.2)
    for s, e in ((85, 160), (195, 270), (300, 375), (450, 416)):
        a.arrow((p.at(s, 0)[0], y), (p.at(e, 0)[0], y), width=1.4)
    for k in range(3):
        rest(a, (x[k], y), k != 1)
    a.text((1.39, 0.12), "\\strut pairs of birds")

    b.caption = "three starts"
    p = Plot(b, (0.42, 2.36, 0.46, 2.14), (0, 40), (0, 470))
    p.frame((0, 10, 20, 30, 40), (0, 100, 200, 300, 400), "years", "pairs of birds")
    p.line([(0, 50), (40, 50)], color="muted", width=0.7, dash="dashed")
    for n in (48, 52, 450):
        z = run(colony, (n,), 40, 0.02)
        p.line([(0.02 * i, z[i][0]) for i in range(0, len(z), 20)])
    b.text(p.at(4.2, 445), "\\strut from 450", pos="right", gap=0, color="ink")
    b.text(p.at(19.5, 230), "\\strut from 52", pos="right", gap=0, color="ink")
    b.text(p.at(1.2, 19), "\\strut from 48", pos="right", gap=0, color="ink")
