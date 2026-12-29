"""Helpers shared by the figures of F5, Chapter 6, "Binding and enzymes". Each canvas is measured in inches."""

import math

from bhb.figlib import tint

CODE = "F5"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)

K_ON, K_OFF = 4.9e-5, 1.1e-3          # alpha-factor (raths1988): per nmol/L and second, per second
K_D = K_OFF / K_ON           # nmol/L


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def bind(x, k=1.0):
    """The share of full places at the concentration x with the half point k."""
    return x / (k + x)


def hill(x, n, k=1.0):
    return x ** n / (k ** n + x ** n)


class Plot:
    """A graph in the rectangle x0..x1, y0..y1 (inches) with its axes in the units of the data. All data go through
    `at`, and nothing is scaled by hand. With log=True the horizontal axis is logarithmic."""

    def __init__(self, c, box, xr, yr, log=False):
        self.c, self.box, self.xr, self.yr, self.log = c, box, xr, yr, log

    def at(self, x, y):
        x0, x1, y0, y1 = self.box
        a, b = self.xr
        u = math.log(x / a) / math.log(b / a) if self.log else (x - a) / (b - a)
        return x0 + (x1 - x0) * u, y0 + (y1 - y0) * (y - self.yr[0]) / (self.yr[1] - self.yr[0])

    def frame(self, xticks=(), yticks=(), xname="", yname="", yshift=0.0):
        c, (x0, x1, y0, y1) = self.c, self.box
        c.path([(x0, y0), (x1 + 0.08, y0)], width=0.6, arrow="->")
        c.path([(x0, y0), (x0, y1 + 0.1)], width=0.6, arrow="->")
        for x in xticks:
            p = self.at(x, self.yr[0])
            c.tick(p, (0, 1))
            c.label(p, f"{x:g}", pos="below", size="footnotesize", gap=2.6, tick=True)
        for y in yticks:
            p = self.at(self.xr[0], y)
            c.tick(p, (1, 0))
            c.label(p, f"{y:g}", pos="left", size="footnotesize", gap=2.6, tick=True)
        if xname:
            c.text(((x0 + x1) / 2, y0 - (0.34 if xticks else 0.14)), "\\strut " + xname)
        if yname:
            c.text((x0 - 0.08 + yshift, y1 + 0.24), "\\strut " + yname, pos="right", gap=0)

    def draw(self, f, a, b, n=200, **kw):
        kw.setdefault("color", "ink")
        kw.setdefault("width", 1.3)
        xs = [a * (b / a) ** (i / n) if self.log else a + (b - a) * i / n for i in range(n + 1)]
        self.c.path([self.at(x, f(x)) for x in xs], **kw)

    def level(self, y, a=None, b=None, **kw):
        kw.setdefault("color", "muted")
        kw.setdefault("width", 0.6)
        kw.setdefault("dash", "dashed")
        self.c.path([self.at(self.xr[0] if a is None else a, y), self.at(self.xr[1] if b is None else b, y)], **kw)

    def upright(self, x, a, b, **kw):
        kw.setdefault("color", "muted")
        kw.setdefault("width", 0.6)
        kw.setdefault("dash", "dashed")
        self.c.path([self.at(x, a), self.at(x, b)], **kw)


def run(e0, s0, k1, km, k2, t_end, h):
    """The three equations of an enzyme, by fourth-order Runge-Kutta steps of the length h: a list of (t, S, C, P)."""
    def f(s, c):
        e = e0 - c
        return -k1 * e * s + km * c, k1 * e * s - (km + k2) * c, k2 * c

    s, c, p, out = s0, 0.0, 0.0, []
    for i in range(int(round(t_end / h)) + 1):
        out.append((i * h, s, c, p))
        q1 = f(s, c)
        q2 = f(s + h / 2 * q1[0], c + h / 2 * q1[1])
        q3 = f(s + h / 2 * q2[0], c + h / 2 * q2[1])
        q4 = f(s + h * q3[0], c + h * q3[1])
        s, c, p = (v + h / 6 * (a + 2 * b + 2 * d + g) for v, a, b, d, g in zip((s, c, p), q1, q2, q3, q4, strict=True))
    return out


def cup(c, x, y, angle, s=0.07, full=False, width=1.0):
    """A small cup whose foot stands at (x, y) and whose mouth looks in the direction `angle` (degrees). s is half of
    the width of the mouth; a full cup holds one dot."""
    a = math.radians(angle)
    ux, uy = math.cos(a), math.sin(a)

    def p(out, side):
        return x + out * ux - side * uy, y + out * uy + side * ux

    r = s
    arc = [p(1.15 * s + r * math.cos(t), r * math.sin(t)) for t in (math.pi / 2 + math.pi * i / 16 for i in range(17))]
    c.path([p(0, 0), p(0.2 * s, 0)], width=width)
    c.path([p(1.95 * s, s), *arc, p(1.95 * s, -s)], width=width)
    if full:
        c.point(p(1.25 * s, 0), color="accent", r=30 * s)


def leaf(c, x, y, long, color="ink"):
    """A small pointed leaf with a stalk, lying on its side and centred on (x, y)."""
    a, b = x - long / 2, x - long / 2 + 0.16 * long
    blade, half = long * 0.84, 0.23 * long
    up = [(b + blade * t, y + half * 4 * t * (1 - t) * (1.25 - 0.5 * t)) for t in (k / 14 for k in range(15))]
    down = [(u, 2 * y - v) for u, v in reversed(up)]
    c.path(up + down, color=color, width=0.8, closed=True, fill=tint("plastid", 0.7))
    c.segment((a, y), (b + 0.8 * blade, y), color=color, width=0.8)
    for t in (0.3, 0.5):
        for sign in (1, -1):
            c.segment((b + blade * t, y), (b + blade * (t + 0.14), y + sign * 0.55 * half), color=color, width=0.5)


def clock(c, x, y, r, hand=60.0):
    """A clock face with two hands; `hand` is the direction of the long hand in degrees."""
    c.circle((x, y), r, width=0.9, fill="white")
    for k in range(12):
        a = math.radians(30 * k)
        c.segment((x + 0.84 * r * math.cos(a), y + 0.84 * r * math.sin(a)),
                  (x + r * math.cos(a), y + r * math.sin(a)), width=0.5)
    for turn, long in ((hand, 0.72), (hand + 120, 0.45)):
        a = math.radians(turn)
        c.segment((x, y), (x + long * r * math.cos(a), y + long * r * math.sin(a)), width=0.9)


def glass(c, x, y, wide, high, level=0.8):
    """An open glass that stands on (x, y), with water up to the share `level`. Gives the height of the water."""
    a, b, foot = x - wide / 2, x + wide / 2, 0.07 * wide
    top = y + level * high
    k = foot * level
    c.polygon([(a + foot, y), (b - foot, y), (b - foot + k, top), (a + foot - k, top)], color=None, fill=tint("water", 0.86))
    c.segment((a + foot - k, top), (b - foot + k, top), color="water", width=0.8)
    c.path([(a, y + high), (a + foot, y), (b - foot, y), (b, y + high)], width=1.0)
    return top


def disc(c, x, y, r, bubbles=0):
    """A paper disc seen from the side, with bubbles of gas in its fibres."""
    c.path([(x + r * math.cos(t), y + 0.32 * r * math.sin(t)) for t in (math.pi * i / 20 for i in range(40))],
           closed=True, width=0.9, fill=tint("accent", 0.6))
    for i in range(bubbles):
        u = -0.8 + 1.6 * i / max(1, bubbles - 1)
        c.circle((x + u * r, y + (0.52 + 0.3 * (i % 2)) * r), 0.17 * r, width=0.6, fill="white")


def stop_path(c, stops, wide):
    """The path of the chapter map: stops at equal steps over the width `wide`, each with an icon in a ring, a number
    under the ring and a title of two lines under the path."""
    step = wide / len(stops)
    c.path([(0.05, 0), (wide - 0.02, 0)], color="muted", width=1.2, arrow="->")
    for k, (icon, num, title) in enumerate(stops):
        x, y = (k + 0.5) * step, 0.68
        c.point((x, 0), color="ink", r=2.2)
        c.circle((x, y), 0.36, color="muted", width=0.8, fill=tint("ink", 0.96))
        icon(c, x, y)
        c.text((x, 0.17), num, color="mutedtext")
        for j, line in enumerate(title):
            c.text((x, -0.2 - 0.19 * j), "\\strut " + line)
