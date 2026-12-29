"""F5, Chapter 7, fig:f5-07-toggle. The plane of two repressors that block each other, k = 125 per hour, half point 100
copies, loss 0.5 per hour. The paths are solved with the classical Runge-Kutta method. The numbers are made up; the
form of the equations is that of Gardner, Cantor and Collins [gardner2000].
"""

from _f5_07 import CODE, G, HALF, STRONG, Plot, w  # noqa: F401
from bhb.figlib import figure


def rate(x, y):
    return STRONG / (1 + (y / HALF) ** 2) - G * x, STRONG / (1 + (x / HALF) ** 2) - G * y


def path(x, y, h=0.02, n=1500):
    out = [(x, y)]
    for _ in range(n):
        a = rate(x, y)
        b = rate(x + h * a[0] / 2, y + h * a[1] / 2)
        d = rate(x + h * b[0] / 2, y + h * b[1] / 2)
        e = rate(x + h * d[0], y + h * d[1])
        x += h * (a[0] + 2 * b[0] + 2 * d[0] + e[0]) / 6
        y += h * (a[1] + 2 * b[1] + 2 * d[1] + e[1]) / 6
        out.append((x, y))
    return out


@figure("f5-07-toggle", size=(w(0.72), 3.5), aspect="equal",
        alt="A square graph, copies of protein 1 across and of protein 2 upwards. A solid and a dashed falling curve"
            " cross at filled circles at 50 and 200 and at 200 and 50, and at an open circle on the diagonal at 111 and"
            " 111. The diagonal is dotted. Paths with arrows below it end at 200 and 50, and paths above it end at 50"
            " and 200.")
def toggle(c):
    c.view(0, w(0.72), 0, 3.5)
    pl = Plot(c, 0.55, 0.5, 2.7, 2.7, 0, 270, 0, 270)
    pl.axes((0, 50, 100, 150, 200, 250), (50, 100, 150, 200, 250), "copies of protein 1, $x$",
            "copies of protein 2, $y$")
    pl.line([(0, 0), (262, 262)], color="ink", width=0.6, dash="dotted")
    line = [(250 / (1 + (v / HALF) ** 2), v) for v in range(0, 271, 3)]
    pl.line(line, color="accent", width=1.4)
    pl.line([(b, a) for a, b in line], color="accent", width=1.4, dash="dashed")
    for start in ((30, 10), (250, 150), (250, 235)):
        for flip in (False, True):
            pts = path(*start)
            pts = [(b, a) for a, b in pts] if flip else pts
            pl.line(pts[::10], color="ink", width=0.7)
            # an arrow head on the way, where the path has gone about two fifths of its length
            total = [0.0]
            for (a, b), (d, e) in zip(pts, pts[1:]):
                total.append(total[-1] + ((d - a) ** 2 + (e - b) ** 2) ** 0.5)
            i = next(j for j, t in enumerate(total) if t > 0.4 * total[-1])
            j = next(j for j, t in enumerate(total) if t > 0.4 * total[-1] + 9)
            c.segment(pl.p(*pts[i]), pl.p(*pts[j]), color="ink", width=0.9, arrow="->")
    for p, h in (((200, 50), False), ((50, 200), False), ((111.5, 111.5), True)):
        c.point(pl.p(*p), color="ink", hollow=h, r=2.8)
    c.text((pl.x(214), pl.y(78)), "\\strut 1 leads", pos="center")
    c.text((pl.x(84), pl.y(222)), "\\strut 2 leads", pos="center")
