"""F9, Chapter 5, fig:f9-05-galton-rabbits. Darwin's gemmules and the test of 1869 to 1871 (Galton 1871)."""

from _f9_05 import CODE, DARK, SOFT, rabbit, w  # noqa: F401
from bhb.figlib import figure

GROUPS = [("first transfusion", 30, 1), ("second transfusion", 6, 0), ("crossed, bucks only", 13, 0),
          ("crossed, both parents", 37, 1), ("common rabbits", 38, 0)]


class Shift:
    """The canvas with its origin moved to (dx, dy)."""

    def __init__(self, c, dx, dy):
        self.c, self.d = c, (dx, dy)

    def to(self, p):
        return (p[0] + self.d[0], p[1] + self.d[1])

    def circle(self, p, r, **kw):
        self.c.circle(self.to(p), r, **kw)

    def segment(self, p, q, **kw):
        self.c.segment(self.to(p), self.to(q), **kw)

    def path(self, pts, **kw):
        self.c.path([self.to(p) for p in pts], **kw)

    def text(self, p, *a, **kw):
        self.c.text(self.to(p), *a, **kw)


@figure("f9-05-galton-rabbits", size=(w(1), 3.5), aspect="equal",
        alt="Panel a: a rabbit with small dots that run from ear, leg and back to one place in the lower body, marked"
            " eggs or sperm. Panel b: a dark rabbit gives blood to a silver-grey one; Galton expected a litter of mixed"
            " colours and found silver-grey young. Panel c: bars of the young in five groups, 30, 6, 13, 37 and 38, with"
            " one odd young in the first group and one in the fourth.")
def rabbits(c):
    c.view(0, 15.87, 0, 10.5)
    idea(c, 0.0, 5.6)
    trial(c, 7.6, 5.75)
    count(c)
    for x, y, name in ((3.7, 5.25, "(a) the idea"), (11.8, 5.25, "(b) the test"),
                       (7.93, 0.3, "(c) the young, one square for each")):
        c.text((x, y), "\\strut " + name, pos="center", size="footnotesize", color="ink")


def idea(c, dx, dy):
    a = Shift(c, dx, dy)
    rabbit(c, dx + 3.4, dy + 0.95, 1.85, width=1.0)
    end = (2.15, 1.57)
    ways = [[(4.35, 4.2), (4.55, 3.2), (4.35, 2.35), (3.4, 1.7), end], [(4.4, 1.2), (3.7, 1.25), (2.9, 1.4), end],
            [(2.8, 2.57), (2.4, 2.3), (2.1, 1.95), end]]
    for way in ways:
        for p, q in zip(way, way[1:]):
            n = max(2, round(((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5 / 0.24))
            for k in range(n):
                a.circle((p[0] + (q[0] - p[0]) * k / n, p[1] + (q[1] - p[1]) * k / n), 0.05, color="accent",
                         fill="accent", width=0.4)
    a.circle(end, 0.24, color="accent", fill="white", width=1.2)
    a.segment((2.15, 1.32), (2.15, 0.72), color="accent", width=0.7)
    a.text((2.15, 0.42), "\\strut eggs or sperm", pos="center", size="footnotesize", color="ink")
    a.text((6.15, 4.0), "\\strut gemmules", pos="center", size="footnotesize", color="accent")
    a.segment((5.2, 3.9), (4.62, 3.6), color="accent", width=0.7)


def trial(c, dx, dy):
    b = Shift(c, dx, dy)
    rabbit(c, dx + 1.9, dy + 2.95, 0.8, fill=DARK, width=0.8)
    b.path([(3.0, 3.5), (5.2, 3.5)], color="accent", width=1.4, arrow="->")
    b.text((4.1, 3.9), "\\strut blood", pos="center", size="footnotesize", color="accent")
    rabbit(c, dx + 6.4, dy + 2.95, 0.8, fill="light", width=0.8)
    for y, name, fills in ((1.55, "expected", ["light", DARK, "light", "white", SOFT]),
                           (0.2, "found", ["light"] * 5)):
        b.text((0.1, y + 0.35), "\\strut " + name, pos="right", size="footnotesize", color="ink")
        for k, f in enumerate(fills):
            rabbit(c, dx + 2.75 + 1.2 * k, dy + y, 0.5, fill=f, width=0.7)


def count(c):
    for k, (name, n, odd) in enumerate(GROUPS):
        y = 4.0 - 0.7 * k
        c.text((5.6, y), "\\strut " + name, pos="left", size="footnotesize", color="ink")
        for i in range(n):
            red = i >= n - odd
            x = 5.8 + 0.23 * i
            c.polygon([(x, y - 0.21), (x + 0.23, y - 0.21), (x + 0.23, y + 0.21), (x, y + 0.21)],
                      fill="accent" if red else "light", color="ink", width=0.4)
        c.text((5.8 + 0.23 * n + 0.1, y), f"\\strut {n}", pos="right", size="footnotesize", color="ink")
