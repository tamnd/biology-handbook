"""Helpers shared by the figures of F5, Chapter 5, "Phase lines and planes". Each canvas is measured in inches."""

import math

from bhb.figlib import tint
from bhb.figlib.tikz import FILL

CODE = "F5"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


# ------------------------------------------------------------------------------------------ the models of the chapter
def pond(n, r=0.5, k=800.0):
    return r * n * (1 - n / k)


def colony(n, r=0.2, a=50.0, k=400.0):
    return r * n * (n / a - 1) * (1 - n / k)


def bulb(x, y):
    return 4 + 0.5 * y - x, 1 + 0.5 * x - y


def island(x, y):
    return y - x, 10 * x * x / (16 + x * x) - y


def run(f, start, end, dt=0.01):
    """The solution of dz/dt = f(*z) from `start` to the time `end`, with the method of Runge and Kutta: a list of
    states, one for each step. A negative dt runs back in time."""
    z = [float(v) for v in start]
    out = [tuple(z)]
    for _ in range(int(round(abs(end / dt)))):
        def g(v):
            r = f(*v)
            return r if isinstance(r, tuple) else (r,)
        k1 = g(z)
        k2 = g([a + dt * b / 2 for a, b in zip(z, k1)])
        k3 = g([a + dt * b / 2 for a, b in zip(z, k2)])
        k4 = g([a + dt * b for a, b in zip(z, k3)])
        z = [a + dt * (p + 2 * q + 2 * r + s) / 6 for a, p, q, r, s in zip(z, k1, k2, k3, k4)]
        out.append(tuple(z))
    return out


# ------------------------------------------------------------------------------------------ graphs
class Plot:
    """A graph in the rectangle box = (x0, x1, y0, y1) in inches. All data go through `at`."""

    def __init__(self, c, box, xr, yr, log=False):
        self.c, self.box, self.xr, self.yr, self.log = c, box, xr, yr, log

    def at(self, x, y):
        x0, x1, y0, y1 = self.box
        a, b = self.yr
        v = (math.log(y / a) / math.log(b / a)) if self.log else (y - a) / (b - a)
        return x0 + (x1 - x0) * (x - self.xr[0]) / (self.xr[1] - self.xr[0]), y0 + (y1 - y0) * v

    def frame(self, xticks=(), yticks=(), xname="", yname="", xat=None, xlabels=None, ylabels=None, xdrop=0.34):
        c, (x0, x1, y0, y1) = self.c, self.box
        level = self.at(self.xr[0], xat)[1] if xat is not None else y0
        c.path([(x0, level), (x1 + 0.1, level)], width=0.6, arrow="->")
        c.path([(x0, y0), (x0, y1 + 0.1)], width=0.6, arrow="->")
        for i, x in enumerate(xticks):
            p = (self.at(x, self.yr[0])[0], level)
            c.tick(p, (0, 1))
            c.label(p, xlabels[i] if xlabels else num(x), pos="below", size="footnotesize", gap=2.6, tick=True)
        for i, y in enumerate(yticks):
            p = self.at(self.xr[0], y)
            c.tick(p, (1, 0))
            c.label(p, ylabels[i] if ylabels else num(y), pos="left", size="footnotesize", gap=2.6, tick=True)
        if xname:
            c.text(((x0 + x1) / 2, y0 - (xdrop if xticks else 0.14)), "\\strut " + xname)
        if yname:
            c.text((x0 - 0.12, y1 + 0.24), "\\strut " + yname, pos="right", gap=0)

    def draw(self, f, a, b, n=160, **kw):
        kw.setdefault("width", 1.3)
        self.c.path([self.at(a + (b - a) * i / n, f(a + (b - a) * i / n)) for i in range(n + 1)], **kw)

    def line(self, pts, **kw):
        kw.setdefault("width", 1.3)
        self.c.path([self.at(*p) for p in pts], **kw)

    def rest(self, x, y, stable=True):
        rest(self.c, self.at(x, y), stable)

    def wind(self, f, x, y, length=0.2, scale=None, **kw):
        """An arrow in the direction of the rates at (x, y), centred there. With `scale` (inches for a rate of 1 in
        units of the axes) its length shows the speed."""
        kw.setdefault("color", "ink")
        kw.setdefault("width", 0.8)
        dx, dy = f(x, y)
        p, q = self.at(0, 0), self.at(dx, dy)
        dx, dy = q[0] - p[0], q[1] - p[1]
        s = length / math.hypot(dx, dy)
        q = self.at(x, y)
        self.c.arrow((q[0] - s * dx / 2, q[1] - s * dy / 2), (q[0] + s * dx / 2, q[1] + s * dy / 2), **kw)

    def flow(self, pts, heads=(0.5,), **kw):
        """A path of the state with arrow heads at the fractions `heads` of its length on the page."""
        flow(self.c, [self.at(*p) for p in pts], heads, **kw)


def num(x):
    """A number for a tick, with a thousands comma: the plain form that the check of the labels knows."""
    s = f"{x:g}"
    if abs(x) >= 1000:
        s = f"{int(x):,}".replace(",", "{,}")
    return s


def flow(c, q, heads=(0.5,), color="accent", width=1.2, dash="solid"):
    c.path(q, color=color, width=width, dash=dash)
    run_ = [0.0]
    for a, b in zip(q, q[1:]):
        run_.append(run_[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    for h in heads:
        i = next(k for k, s in enumerate(run_) if s >= h * run_[-1])
        j = max(0, next(k for k, s in enumerate(run_) if s >= h * run_[-1] - 0.06) - 1)
        c.path([q[j], q[max(i, j + 1)]], color=color, width=width, arrow="->")


def rest(c, p, stable=True):
    """A fixed point: a filled circle when it is stable, an open one when it is not."""
    c.point(p, r=2.9, hollow=not stable)


def well(c, x, y, r, shade):
    """A round well of a plastic plate from above, with a grey for its density (0 clear, 1 cloudy)."""
    c.circle((x, y), r, width=0.9, fill="white", layer=FILL)
    c.circle((x, y), 0.8 * r, color="muted", width=0.5, fill=tint("ink", 1 - 0.75 * shade), layer=FILL)


# ------------------------------------------------------------------------------------------ the map of the chapter
RADIUS = 0.27              # the circle of a stop, in inches
WIDTH = 4.6                # the length of the path of one row, in inches
ROW = 1.28                 # from one row to the next


class Zoom:
    """A canvas on which an icon draws about (0, 0): the lengths are multiplied by k and moved to (x, y). The line
    widths and the dots keep their print size."""

    def __init__(self, c, x, y, k):
        self.c, self.x, self.y, self.k = c, x, y, k

    def at(self, p):
        return self.x + self.k * float(p[0]), self.y + self.k * float(p[1])

    def text(self, p, *a, **kw):
        self.c.text(self.at(p), *a, **kw)

    def dot(self, p, stable=True, r=2.2):
        self.c.point(self.at(p), r=r, hollow=not stable)

    def arrow(self, p, q, **kw):
        self.c.arrow(self.at(p), self.at(q), **kw)

    def path(self, pts, **kw):
        self.c.path([self.at(p) for p in pts], **kw)

    def circle(self, p, r, **kw):
        self.c.circle(self.at(p), self.k * r, **kw)


def path_map(c, stops, fit=0.33):
    """The map of the chapter. A stop is (icon, lines of the title); icon(z) draws about (0, 0) inside a circle of
    radius `fit`."""
    n = (len(stops) + 1) // 2
    for row in range(2):
        y = -ROW * row
        c.path([(0, y), (WIDTH, y)], color="muted", width=1.2, arrow="->")
        part = stops[:n] if row == 0 else stops[n:]
        for k, (icon, title) in enumerate(part):
            x = (WIDTH - 0.1) * (k + 0.5) / len(part)
            c.point((x, y), color="ink", r=2.2)
            c.circle((x, y + 0.5), RADIUS, color="muted", width=0.8, fill=tint("ink", 0.95), layer=FILL)
            icon(Zoom(c, x, y + 0.5, RADIUS / fit))
            c.text((x, y + 0.03), str(row * n + k + 1), pos="above", size="footnotesize", color="mutedtext", gap=1.6)
            for i, line in enumerate(title):
                c.text((x, y - 0.15 - 0.15 * i), "\\strut " + line, size="footnotesize")
