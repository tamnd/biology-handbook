"""F5, Chapter 5, fig:f5-05-summary. A phase line, a phase plane with two nullclines, and a saddle."""

from _f5_05 import CODE, bulb, flow, rest, run, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Three panels. Panel a: a rate curve with three crossings above a line with a filled circle at 0, an open circle at"
       " A and a filled circle at K, and arrows between them. Panel b: a plane with a solid and a dashed line that cross at"
       " a filled circle, upright arrows on the first and level arrows on the second. Panel c: a plane with an open circle"
       " on a dotted slanted line, and paths that part to both sides, each to a filled circle.")


@figure("f5-05-summary", size=(w(1), 1.95), panels=3, cols=3, alt=ALT)
def summary(a, b, c):
    for p, words in zip((a, b, c), ("a critical size", "two nullclines", "a critical line")):
        p.view(0, 1.62, 0, 1.6)
        p.caption = words
    a.path([(0.08, 1.02), (1.56, 1.02)], color="muted", width=0.6)
    a.path([(0.08, 0.7), (0.08, 1.52)], width=0.6, arrow="->")
    n0, na, nk = 0.08, 0.42, 1.3

    def rate(x):
        return 1.02 + 1.75 * (x - n0) * (x - na) * (nk - x)
    a.path([(n0 + 0.0143 * i, rate(n0 + 0.0143 * i)) for i in range(101)], width=1.3)
    a.text((0.16, 1.5), "\\strut rate", pos="right", gap=0)
    y = 0.42
    a.path([(n0, y), (1.56, y)], color="muted", width=0.8)
    a.arrow((na - 0.06, y), (n0 + 0.08, y), width=1.4)
    a.arrow((0.56, y), (0.78, y), width=1.4)
    a.arrow((0.92, y), (1.16, y), width=1.4)
    a.arrow((1.54, y), (nk + 0.07, y), width=1.4)
    for x, s, words in ((n0, True, "$0$"), (na, False, "$A$"), (nk, True, "$K$")):
        a.path([(x, 1.02), (x, y)], color="muted", width=0.5, dash="dotted")
        rest(a, (x, y), s)
        a.text((x, y - 0.17), "\\strut " + words, color="ink")

    def at(q):
        return 0.12 + 0.14 * q[0], 0.14 + 0.165 * q[1]
    for p in (b, c):
        p.path([(0.12, 1.5), (0.12, 0.14), (1.58, 0.14)], width=0.6)
    b.path([at((4, 0)), at((8, 8))], width=1.3)
    b.path([at((0, 1)), at((10, 6))], width=1.3, dash="dashed")
    for x, line in ((4.7, 0), (7.3, 0), (2, 1), (9, 1)):
        q = at((x, 2 * x - 8 if line == 0 else 1 + 0.5 * x))
        d = bulb(x, 2 * x - 8 if line == 0 else 1 + 0.5 * x)[1 - line]
        s = 0.12 if d > 0 else -0.12
        if line == 0:
            b.arrow((q[0], q[1] - s), (q[0], q[1] + s), color="accent", width=1.3)
        else:
            b.arrow((q[0] - s, q[1]), (q[0] + s, q[1]), color="accent", width=1.3)
    rest(b, at((6, 4)))

    m = (0.72, 0.72)

    def saddle(x, y):              # two wells, at x + y = 0.9 and -0.9, on both sides of the line x + y = 0
        s, d = x + y, x - y
        ds, dd = s * (1 - (s / 0.9) ** 2), -d
        return (ds + dd) / 2, (ds - dd) / 2
    c.path([(0.18, 1.26), (1.26, 0.18)], width=1.3, dash="dotted")
    for s in ((-0.43, 0.51), (0.51, -0.43), (-0.51, 0.43), (0.43, -0.51)):
        flow(c, [(m[0] + q[0], m[1] + q[1]) for q in run(saddle, s, 7)[::5]], (0.3, 0.8), width=1.1)
    rest(c, (m[0] + 0.45, m[1] + 0.45))
    rest(c, (m[0] - 0.45, m[1] - 0.45))
    rest(c, m, stable=False)
