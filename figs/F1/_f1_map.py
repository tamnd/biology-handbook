"""The chapter maps of F1: one form for the sixteen chapters. A path in two rows, with one stop for each section.

The unit of the canvas is one inch and both axes have one scale, so a circle is a circle and a title never meets the
title beside it, in English or in Vietnamese.
"""

from bhb.figlib import tint
from bhb.figlib.tikz import FILL

RADIUS = 0.27              # the circle of a stop, in inches
WIDTH = 4.5                # the length of the path of one row, in inches
ROW = 1.24                 # from one row to the next


class Zoom:
    """A canvas on which an icon draws about (0, 0): the lengths are multiplied by k and moved to (x, y). The line
    widths, the dots and the letters keep their print size."""

    def __init__(self, c, x, y, k):
        self.c, self.x, self.y, self.k = c, x, y, k

    def at(self, p):
        return self.x + self.k * float(p[0]), self.y + self.k * float(p[1])

    def point(self, p, *a, **kw):
        self.c.point(self.at(p), *a, **kw)

    def text(self, p, *a, **kw):
        self.c.text(self.at(p), *a, **kw)

    def segment(self, p, q, **kw):
        self.c.segment(self.at(p), self.at(q), **kw)

    def arrow(self, p, q, **kw):
        self.c.arrow(self.at(p), self.at(q), **kw)

    def path(self, pts, **kw):
        self.c.path([self.at(p) for p in pts], **kw)

    polyline = path

    def polygon(self, pts, **kw):
        self.c.polygon([self.at(p) for p in pts], **kw)

    def spline(self, pts, **kw):
        self.c.spline([self.at(p) for p in pts], **kw)

    def circle(self, p, r, **kw):
        self.c.circle(self.at(p), self.k * r, **kw)

    def arc(self, p, r, a0, a1, **kw):
        self.c.arc(self.at(p), self.k * r, a0, a1, **kw)

    def rounded_rect(self, x0, y0, x1, y1, r, **kw):
        self.c.rounded_rect(*self.at((x0, y0)), *self.at((x1, y1)), self.k * r, **kw)


def warning(z, x=0.0, y=0.0):
    """The last stop of each chapter: a warning triangle with its mark, of the same size in each map."""
    s = RADIUS / z.k
    z.path([(0, 0.72 * s), (0.7 * s, -0.46 * s), (-0.7 * s, -0.46 * s)], width=1.1, closed=True)
    z.text((0, -0.12 * s), "!", size="footnotesize")


def path_map(c, stops, fit=0.33):
    """The map of a chapter. A stop is (icon, lines of the title); icon(z, x, y) draws about (x, y) = (0, 0) inside a
    circle of radius `fit`. Six stops stand as three and three, seven as four and three."""
    n = (len(stops) + 1) // 2
    for row in range(2):
        y = -ROW * row
        c.path([(0, y), (WIDTH, y)], color="muted", width=1.2, arrow="->")
        part = stops[:n] if row == 0 else stops[n:]
        for k, (icon, title) in enumerate(part):
            x = (WIDTH - 0.1) * (k + 0.5) / len(part)
            c.point((x, y), color="ink", r=2.2)
            c.circle((x, y + 0.5), RADIUS, color="muted", width=0.8, fill=tint("ink", 0.95), layer=FILL)
            icon(Zoom(c, x, y + 0.5, RADIUS / fit), 0.0, 0.0)
            c.text((x, y + 0.03), str(row * n + k + 1), pos="above", size="footnotesize", color="mutedtext", gap=1.6)
            for i, line in enumerate(title):
                c.text((x, y - 0.15 - 0.15 * i), "\\strut " + line, size="footnotesize")
