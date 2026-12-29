"""Helpers shared by the figures of F5, Chapter 11, "The spike": the four equations with their Runge-Kutta step, the
measured gates of axon 17, a squid, a membrane with its channels, and axes on a sheet on which one unit is one inch of
the print.

One colour stands for one thing in the whole chapter: sodium and its fast gate m are blue (series1), potassium and its
gate n are orange (series2, dashed), and the slow gate h is green (series3, dotted)."""

import csv
import math
import os

from bhb.figlib import physics as ph
from bhb.figlib import tint
from bhb.figlib.tikz import FILL

CODE = "F5"
GATES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "F5", "squid-nerve", "extract",
                     "gates.csv")
PAD = 0.12                 # inches, the two margins of the canvas together
NA, K, H = "series1", "series2", "series3"


def w(frac):
    """The print width in inches for a figure block of `width=frac`, a little under the block (F007)."""
    return round(frac * 5.35 - 0.06, 2)


def sheet(c, width, height):
    """Fix the window of a canvas with aspect="equal", so that one unit is one inch."""
    c.view(0, width - PAD, 0, height - PAD)


def words(c, x, y, text, pos="center", color="ink", size=""):
    """One line of words; the strut keeps the lines of both languages at one height."""
    c.text((x, y), "\\strut " + text, pos=pos, color=color, gap=0, size=size)


def axes(c, xr, yr, box, xticks, yticks, xname="", yname="", over=0.1, drop=0.3, log=False, xat=None):
    """The axes of a graph whose data range fills the box (x0, y0, x1, y1) of the sheet. A tick is a pair (value,
    words). The name of the level axis stands under it, and that of the upright axis over its arrow. xat is the value
    at which the level axis stands. Gives a function that maps the data to the sheet."""
    fy = math.log10 if log else (lambda q: q)
    f = ph.Frame(c, xr, [fy(q) for q in yr], box=box)
    x0, y0, x1, y1 = box
    base = fy(yr[0]) if xat is None else fy(xat)
    c.segment(f(xr[0], base), tuple(f(xr[1], base) + (over, 0)), width=0.6, arrow="->")
    c.segment((x0, y0), (x0, y1 + over), width=0.6, arrow="->")
    for t, text in xticks:
        p = f(t, base)
        c.tick(p, (0, 1))
        c.text((p[0], y0), text, pos="below", size="footnotesize", gap=2.6, tick=True)
    for t, text in yticks:
        p = f(xr[0], fy(t))
        c.tick(p, (1, 0))
        c.text(p, text, pos="left", size="footnotesize", gap=2.6, tick=True)
    if xname:
        words(c, (x0 + x1) / 2, y0 - drop, xname)
    if yname:
        words(c, x0 - 0.1, y1 + over + 0.1, yname, pos="right")
    return lambda x, y: tuple(float(q) for q in f(x, fy(y)))


def nums(*values):
    """Ticks with their numbers."""
    return [(v, f"{v:g}".replace("-", "$-$")) for v in values]


# ------------------------------------------------------------------------------------------ the four equations
def _x(u):
    return 1.0 if abs(u) < 1e-7 else u / (math.exp(u) - 1)


def rates(v):
    """(opens, shuts) per millisecond for the gates m, h and n at v millivolts from rest, at 6.3 degrees."""
    return ((_x((25 - v) / 10), 4 * math.exp(-v / 18)),
            (0.07 * math.exp(-v / 20), 1 / (math.exp((30 - v) / 10) + 1)),
            (0.1 * _x((10 - v) / 10), 0.125 * math.exp(-v / 80)))


def levels(v):
    return tuple(a / (a + b) for a, b in rates(v))


def paces(v):
    return tuple(1 / (a + b) for a, b in rates(v))


def conductances(s):
    """Of sodium and of potassium, in mS/cm2, in the state (V, m, h, n)."""
    return 120 * s[1] ** 3 * s[2], 36 * s[3] ** 4


def _change(s, held=False):
    v = s[0]
    na, k = conductances(s)
    dv = 0.0 if held else -na * (v - 115) - k * (v + 12) - 0.3 * (v - 10.613)
    return [dv] + [a * (1 - g) - b * g for g, (a, b) in zip(s[1:], rates(v))]


def run(push, until, dt=0.005, held=False, state=None):
    """The states (t, V, m, h, n) after a push of the resting nerve, or at a held voltage."""
    s = list(state) if state else [push, *levels(0)]
    if state:
        s[0] = push
    out = [(0.0, *s)]
    for i in range(round(until / dt)):
        a = _change(s, held)
        b = _change([p + dt / 2 * q for p, q in zip(s, a)], held)
        c = _change([p + dt / 2 * q for p, q in zip(s, b)], held)
        d = _change([p + dt * q for p, q in zip(s, c)], held)
        s = [p + dt / 6 * (e + 2 * f + 2 * g + h) for p, e, f, g, h in zip(s, a, b, c, d)]
        out.append(((i + 1) * dt, *s))
    return out


def measured(gate):
    """The rows of axon 17 for one gate: (held voltage, level, time constant, True when in brackets)."""
    with open(GATES, encoding="utf-8") as f:
        return [(float(r["held_mV"]), float(r["at_rest_value"]), float(r["tau_ms"]), r["in_brackets"] == "yes")
                for r in csv.DictReader(f) if r["gate"] == gate]


# ------------------------------------------------------------------------------------------ the squid
def smooth(points, n=8, closed=True):
    """Points on a smooth line through the points."""
    out, m = [], len(points)
    for i in range(m if closed else m - 1):
        def at(k, i=i):
            return points[(i + k) % m] if closed else points[min(max(i + k, 0), m - 1)]
        p0, p1, p2, p3 = (at(k) for k in (-1, 0, 1, 2))
        for k in range(n):
            t = k / n
            out.append(tuple(0.5 * (2 * p1[d] + (p2[d] - p0[d]) * t + (2 * p0[d] - 5 * p1[d] + 4 * p2[d] - p3[d]) * t * t
                             + (3 * p1[d] - p0[d] - 3 * p2[d] + p3[d]) * t ** 3) for d in (0, 1)))
    return out if closed else out + [points[-1]]


FAN = [((0.462, 0.076), 0.4), ((0.50, 0.080), 0.5), ((0.555, 0.081), 0.6), ((0.62, 0.079), 0.8)]


def squid(c, x, y, size, angle=0.0, width=0.8, nerves=1.0, color=NA):
    """A long-finned squid from above, with its arms at (x, y) and its body to the right, `size` inches long and turned
    by the angle in degrees. nerves is the thickness of the giant nerves in the mantle."""
    s, q = math.sin(math.radians(angle)), math.cos(math.radians(angle))

    def at(pts, side=1):
        return [(x + size * (a * q - side * b * s), y + size * (a * s + side * b * q)) for a, b in pts]

    for side in (1, -1):
        c.path(at(smooth([(0.27, 0.02), (0.18, 0.05), (0.09, 0.043), (0.045, 0.05)], closed=False), side), width=1.1 * width)
        club = [(0.055, 0.05), (0.035, 0.064), (0.012, 0.064), (0.0, 0.056), (0.014, 0.046), (0.035, 0.044)]
        c.polygon(at(smooth(club, 5), side), width=0.7 * width, fill="white")
        for root, mid, tip in ((0.031, 0.05, 0.066), (0.022, 0.03, 0.035), (0.012, 0.014, 0.013), (0.003, 0.004, 0.003)):
            far = 0.115 + 0.35 * (0.066 - tip) * 0.5
            c.polygon(at(smooth([(0.29, root + 0.008), (0.2, mid + 0.006), (far, tip), (0.2, mid - 0.006),
                                 (0.29, root - 0.006)], 6), side), width=0.6 * width, fill="white")
        fin = [(0.60, 0.055), (0.68, 0.115), (0.755, 0.158), (0.80, 0.150), (0.88, 0.085), (0.955, 0.016), (0.93, 0.004), (0.85, 0.02),
               (0.7, 0.05)]
        c.polygon(at(smooth(fin, 7), side), width=width, fill=tint("ink", 0.96))
    head = [(0.275, 0.028), (0.30, 0.042), (0.335, 0.05), (0.375, 0.046), (0.375, -0.046), (0.335, -0.05), (0.30, -0.042),
            (0.275, -0.028)]
    c.polygon(at(smooth(head, 7)), width=width, fill="white")
    for side in (1, -1):
        eye = at([(0.327, 0.042)], side)[0]
        c.circle(eye, 0.0165 * size, width=0.7 * width, fill="white")
        c.circle(eye, 0.008 * size, width=0.3, fill="ink")
    top = [(0.362, 0.066), (0.42, 0.081), (0.50, 0.086), (0.60, 0.085), (0.70, 0.076), (0.80, 0.058), (0.90, 0.032),
           (1.0, 0.0)]
    body = smooth(top, 7, closed=False)
    collar = [(0.352, -0.03), (0.345, 0.0), (0.352, 0.03)]
    c.polygon(at(body + [(a, -b) for a, b in reversed(body)] + collar), width=width, fill="white")
    if not nerves:
        return at
    for side in (1, -1):
        knot = (0.44, 0.045)
        c.path(at(smooth([(0.335, 0.012), (0.39, 0.03), knot], closed=False), side), color=color, width=0.5 * nerves)
        for end, k in FAN:
            mid = ((knot[0] + end[0]) / 2 - 0.004, knot[1] + 0.62 * (end[1] - knot[1]))
            c.path(at(smooth([knot, mid, end], closed=False), side), color=color, width=k * nerves)
        c.path(at(smooth([knot, (0.56, 0.047), (0.72, 0.036), (0.90, 0.016)], closed=False), side), color=color,
               width=1.9 * nerves)
        c.point(at([knot], side)[0], color=color, r=1.5 * nerves)
    return at


# ------------------------------------------------------------------------------------------ the membrane
def membrane(c, x0, x1, y, holes=(), thick=0.24, half=0.15, step=0.072):
    """A strip of the bilayer from x0 to x1 about the height y: heads and tails, with room for a channel at each hole, a
    place or a pair (place, half width)."""
    r, n = 0.026, max(2, round((x1 - x0) / step))
    gaps = [q if isinstance(q, tuple) else (q, half) for q in holes]
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        if any(abs(x - q) < b + r for q, b in gaps):
            continue
        for s in (1, -1):
            for d in (-0.011, 0.011):
                c.path([(x + d, y + s * (thick / 2 - r)), (x + d, y + s * 0.012)], color="muted", width=0.45)
            c.circle((x, y + s * thick / 2), r, color="muted", width=0.5, fill=tint("ink", 0.8))


def channel(c, x, y, color, state="open", thick=0.24, half=0.15, slow=False, k=1.0):
    """A channel in the membrane, seen from the side: two lobes about a pore, a fast gate at the lower mouth, and with
    slow=True a second gate, a ball on a chain. The states are "shut", "open", "half" (the ball on its way) and "blocked"
    (open, with the ball in the mouth)."""
    p, t = 0.05 * k, thick / 2 + 0.05 * k
    for s in (1, -1):
        lobe = [(x + s * p, y - t + 0.03), (x + s * p, y + t - 0.03), (x + s * (p + 0.03), y + t),
                (x + s * (half - 0.03), y + t), (x + s * half, y + t - 0.04), (x + s * half, y - t + 0.04),
                (x + s * (half - 0.03), y - t), (x + s * (p + 0.03), y - t)]
        c.polygon(lobe, color=color, width=0.9, fill=tint(color, 0.8))
    low = y - t + 0.045
    if state == "shut":
        c.path([(x - p, low), (x + p, low)], color=color, width=2.4)
    else:
        c.path([(x - p, low), (x - p - 0.02, low - 0.105 * k)], color=color, width=2.4)
    if slow:
        r = 0.052 * k
        ball = {"blocked": (x, y - t - 0.012), "half": (x + 0.75 * half, y - t - 0.125 * k)}.get(
            state, (x + half + 0.04, y - t - 0.12 * k))
        root = (x + half - 0.05, y - t)
        c.path([root, (root[0] + (0.0 if state == "blocked" else 0.03), root[1] - 0.05), ball], color=H, width=0.8)
        c.circle(ball, r, color=H, width=0.8, fill=tint(H, 0.35))


def through(c, x, y, way, color, size=0.27):
    """The arrow of the ions through a pore: way = -1 goes in (down), way = 1 goes out (up)."""
    c.arrow((x, y - way * size), (x, y + way * size), color=color, width=1.5)


# ------------------------------------------------------------------------------------------ the map of the chapter
RADIUS = 0.27              # the circle of a stop, in inches
WIDTH = 4.5                # the length of the path of one row, in inches
ROW = 1.24                 # from one row to the next


class Zoom:
    """A canvas on which an icon draws about (0, 0): the lengths are multiplied by k and moved to (x, y). The line
    widths and the dots keep their print size."""

    def __init__(self, c, x, y, k):
        self.c, self.x, self.y, self.k = c, x, y, k

    def at(self, p):
        return self.x + self.k * float(p[0]), self.y + self.k * float(p[1])

    def path(self, pts, **kw):
        self.c.path([self.at(p) for p in pts], **kw)

    def circle(self, p, r, **kw):
        self.c.circle(self.at(p), self.k * r, **kw)


def path_map(c, stops, fit=0.33):
    """The map of a chapter. A stop is (icon, lines of the title); icon(z) draws about (0, 0) inside a circle of
    radius `fit`. Seven stops stand as four and three."""
    n = (len(stops) + 1) // 2
    for row in range(2):
        y = -ROW * row
        c.path([(0, y), (WIDTH, y)], color="muted", width=1.2, arrow="->")
        part = stops[:n] if row == 0 else stops[n:]
        for k, (icon, title) in enumerate(part):
            x = (WIDTH - 0.1) * (k + 0.5) / len(part)
            c.point((x, y), color="ink", r=2.2)
            c.circle((x, y + 0.5), RADIUS, color="muted", width=0.8, fill=tint("ink", 0.97), layer=FILL)
            icon(Zoom(c, x, y + 0.5, RADIUS / fit))
            c.text((x, y + 0.03), str(row * n + k + 1), pos="above", size="footnotesize", color="mutedtext", gap=1.6)
            for i, line in enumerate(title):
                c.text((x, y - 0.15 - 0.15 * i), "\\strut " + line, size="footnotesize")
