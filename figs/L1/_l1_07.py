"""Helpers shared by the figures of L1, Chapter 7, "Limits on numbers".

A living thing is drawn once in its own units, about one unit long, and placed with a `Pen`. Plants are green, and an
animal has about the colour that it has in life. Data are dots or bars, and a model is a line."""

import csv
import os

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = os.path.basename(os.path.dirname(os.path.abspath(__file__)))

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
BROWN = "membrane"         # bark, soil, brown animals
GREEN = "plastid"          # leaves
BLUE = "water"             # sky and water
ROCK = tint("muted", 0.60)
WOOL = "membrane"
PALE = tint("membrane", 0.75)
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", CODE)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def rows(folder: str, name: str) -> list:
    """The rows of a table of a data set as dictionaries."""
    with open(os.path.join(folder, name), encoding="utf-8") as f:
        return list(csv.DictReader(line for line in f if not line.startswith("#")))


def ellipse(a, b, n=30, x=0.0, y=0.0):
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return np.stack([x + a * np.cos(t), y + b * np.sin(t)], axis=1)


class Pen:
    """A pen for one thing: it puts points in the units of the thing onto the canvas."""

    def __init__(self, c, x, y, s, angle=0.0, mirror=False):
        self.c, self.x, self.y, self.s, self.angle, self.mirror = c, x, y, s, angle, mirror

    def put(self, pts):
        return sh.place(np.asarray(pts, dtype=float), (self.x, self.y), self.angle, self.s, self.mirror)

    def poly(self, pts, fill=None, color="ink", width=0.6):
        self.c.polygon(self.put(pts), fill=fill, color=color, width=width)

    def blob(self, pts, fill=None, color="ink", width=0.6):
        self.c.spline(self.put(pts), closed=True, fill=fill, color=color, width=width)

    def line(self, pts, color="ink", width=0.6):
        self.c.path(self.put(pts), color=color, width=width)

    def curve(self, pts, color="ink", width=0.6):
        self.c.path(self.put(sh.spline(pts, 8)), color=color, width=width)

    def disc(self, x, y, r, fill="ink", color=None, width=0.5, n=14):
        self.c.polygon(self.put(ellipse(r, r, n=n, x=x, y=y)), fill=fill, color=color, width=width)


# ------------------------------------------------------------------------------------------------ animals
def sheep(c, x, y, s, graze=False, mirror=False, width=0.7, coat=WOOL):
    """A Soay sheep from the side, head to the right, feet at the height y, about one unit from nose to tail."""
    p = Pen(c, x, y, s, mirror=mirror)
    leg = tint("membrane", 0.18)
    for a, lean, fill in ((-0.27, -0.03, leg), (0.17, 0.02, leg), (-0.19, 0.02, coat), (0.25, 0.0, coat)):
        p.poly([(a - 0.045, 0.40), (a + 0.045, 0.40), (a + 0.022 + lean * 0.5, 0.20), (a + 0.022 + lean, 0.02),
                (a + 0.03 + lean, 0.0), (a - 0.025 + lean, 0.0), (a - 0.016 + lean, 0.02), (a - 0.022 + lean * 0.5, 0.20)],
               fill=fill, width=width * 0.8)
    body = [(-0.41, 0.50), (-0.39, 0.64), (-0.26, 0.72), (0.0, 0.71), (0.20, 0.73), (0.34, 0.66), (0.37, 0.50), (0.25, 0.36),
            (0.0, 0.33), (-0.25, 0.36)]
    if graze:
        neck = [(0.10, 0.70), (0.30, 0.66), (0.46, 0.46), (0.54, 0.26), (0.40, 0.16), (0.27, 0.28), (0.12, 0.40)]
        head, turn = (0.47, 0.18), -58
    else:
        neck = [(0.06, 0.68), (0.20, 0.74), (0.30, 0.87), (0.44, 0.90), (0.47, 0.76), (0.42, 0.58), (0.30, 0.42), (0.10, 0.45)]
        head, turn = (0.42, 0.83), -22
    p.blob([(-0.37, 0.62), (-0.44, 0.58), (-0.45, 0.48), (-0.39, 0.50)], fill=coat, width=width * 0.8)
    both = sh.union([sh.spline(body, 8, closed=True), sh.spline(neck, 8, closed=True)], 0.012)
    k = np.arange(len(both))
    both = both + 0.007 * np.stack([np.cos(k * 0.9), np.sin(k * 0.9)], axis=1)
    p.poly(both, fill=coat, width=width)
    p.blob([(-0.24, 0.40), (0.0, 0.41), (0.24, 0.40), (0.20, 0.360), (0.0, 0.340), (-0.21, 0.362)], fill=PALE, color=None)
    for q, v in ((-0.27, 0.60), (-0.16, 0.52), (-0.05, 0.61), (0.05, 0.50), (0.16, 0.60), (-0.30, 0.49), (-0.09, 0.45), (0.17, 0.47)):
        p.curve([(q - 0.035, v + 0.015), (q, v - 0.015), (q + 0.035, v + 0.01)], color=tint("membrane", 0.45), width=width * 0.8)

    def on(pts):
        return sh.place(np.asarray(pts, float), head, turn, 1.0)
    p.blob(on([(-0.06, 0.06), (0.05, 0.065), (0.14, 0.03), (0.20, 0.0), (0.195, -0.04), (0.12, -0.055), (0.0, -0.065), (-0.07, -0.03)]),
           fill=tint("membrane", 0.30), width=width)
    p.blob(on([(-0.03, -0.01), (-0.12, -0.02), (-0.155, -0.05), (-0.09, -0.055)]), fill=tint("membrane", 0.45), width=width * 0.7)
    a, b = on([(0.075, 0.022)])[0]
    p.disc(a, b, 0.013)
    # the horn: a curve back from the brow, down behind the cheek and forward again
    horn = sh.spline([(0.03, 0.06), (-0.04, 0.12), (-0.14, 0.11), (-0.185, 0.01), (-0.12, -0.085), (-0.02, -0.095), (0.05, -0.065)], 8)
    wide = np.linspace(0.095, 0.020, len(horn))
    p.poly(on(sh.tube(horn, wide)), fill=tint("membrane", 0.62), width=width * 0.8)


def seal(c, x, y, s, mirror=False, width=0.7):
    """A harbour seal at rest on a rock, head to the right and lifted, belly at the height y."""
    p = Pen(c, x, y, s, mirror=mirror)
    fill = tint("muted", 0.45)
    p.blob([(-0.40, 0.07), (-0.52, 0.17), (-0.57, 0.15), (-0.53, 0.09), (-0.58, 0.05), (-0.50, 0.03)], fill=fill, width=width)
    p.blob([(-0.44, 0.06), (-0.25, 0.15), (0.0, 0.225), (0.18, 0.25), (0.28, 0.30), (0.34, 0.365), (0.43, 0.375), (0.49, 0.325),
            (0.53, 0.285), (0.50, 0.25), (0.42, 0.235), (0.38, 0.13), (0.28, 0.02), (0.0, 0.0), (-0.28, 0.01)], fill=fill, width=width)
    for a, b, r in ((-0.22, 0.11, 0.014), (-0.10, 0.15, 0.018), (-0.03, 0.10, 0.014), (0.05, 0.18, 0.018), (0.12, 0.12, 0.014),
                    (0.18, 0.20, 0.016), (-0.14, 0.07, 0.012), (0.24, 0.24, 0.012), (-0.30, 0.08, 0.012)):
        p.disc(a, b, r, fill=tint("ink", 0.35))
    p.blob([(0.18, 0.09), (0.26, 0.10), (0.27, 0.02), (0.20, -0.035), (0.14, -0.02)], fill=tint("muted", 0.30), width=width * 0.8)
    p.disc(0.435, 0.325, 0.017)
    p.disc(0.523, 0.287, 0.011)
    for b in (0.262, 0.245):
        p.line([(0.49, b + 0.01), (0.57, b - 0.02)], width=0.35)


def guppy(c, x, y, s, mirror=False, width=0.7):
    """A male guppy from the side, head to the right, with a broad tail and spots."""
    p = Pen(c, x, y, s, mirror=mirror)
    p.blob([(-0.16, 0.03), (-0.36, 0.17), (-0.52, 0.18), (-0.49, 0.0), (-0.52, -0.18), (-0.36, -0.17), (-0.16, -0.03)],
           fill=tint("rna", 0.55), width=width)
    for m in (-1, 0, 1):
        p.line([(-0.24, 0.03 * m), (-0.46, 0.11 * m)], width=0.35)
    p.blob([(-0.02, 0.10), (-0.14, 0.23), (-0.20, 0.19), (-0.13, 0.07)], fill=tint("rna", 0.55), width=width * 0.8)
    p.blob([(0.47, 0.03), (0.36, 0.09), (0.18, 0.125), (-0.02, 0.10), (-0.22, 0.05), (-0.22, -0.04), (0.0, -0.09), (0.20, -0.115),
            (0.38, -0.06), (0.465, 0.0)], fill=tint("muted", 0.70), width=width)
    p.blob([(0.02, -0.08), (-0.07, -0.17), (-0.11, -0.15), (-0.05, -0.07)], fill=tint("muted", 0.70), width=width * 0.8)
    for a, b, r, f in ((0.12, 0.04, 0.032, "ink"), (-0.06, 0.02, 0.034, "rna"), (-0.15, -0.01, 0.022, "ink"), (0.05, -0.04, 0.024, "rna")):
        p.disc(a, b, r, fill=f)
    p.curve([(0.27, 0.10), (0.235, 0.0), (0.27, -0.08)], width=0.5)
    p.disc(0.37, 0.025, 0.032, fill="white", color="ink")
    p.disc(0.375, 0.025, 0.016)


def spider(c, x, y, s, angle=0.0, width=0.6, fill=None):
    """A wolf spider from above: eight bent legs and two parts, head at the right."""
    p = Pen(c, x, y, s, angle)
    for a, r in ((30, 0.52), (66, 0.44), (108, 0.44), (146, 0.56)):
        for m in (-1, 1):
            t = np.radians(a * m)
            p.line([(0.10, 0), (0.12 + 0.55 * r * np.cos(t), 0.78 * r * np.sin(t)), (0.10 + r * np.cos(t), r * np.sin(t))], width=width)
    p.poly(ellipse(0.20, 0.14, x=-0.18), fill=fill or tint(BROWN, 0.35), width=width)
    p.poly(ellipse(0.14, 0.10, x=0.12), fill=fill or tint(BROWN, 0.10), width=width)
    p.line([(0.24, 0), (0.0, 0)], color=PALE, width=width)


def hopper(c, x, y, s, angle=0.0, width=0.5, mirror=False):
    """A brown planthopper from the side, head at the right, its wings folded like a roof."""
    p = Pen(c, x, y, s, angle, mirror=mirror)
    for a, b in ((0.22, 0.30), (0.10, 0.10), (-0.05, -0.14)):
        p.line([(a, -0.08), ((a + b) / 2 + 0.03, -0.17), (b, -0.26)], width=width)
    p.blob([(0.42, 0.02), (0.36, 0.12), (0.20, 0.15), (-0.05, 0.12), (-0.25, 0.02), (-0.20, -0.08), (0.10, -0.12), (0.36, -0.08)],
           fill=tint(BROWN, 0.20), width=width)
    p.blob([(0.18, 0.14), (-0.10, 0.17), (-0.42, 0.08), (-0.52, -0.02), (-0.36, -0.06), (0.0, -0.03), (0.18, 0.02)],
           fill=tint(BROWN, 0.55), width=width)
    p.disc(0.355, 0.035, 0.035)


def caterpillar(c, x, y, s, angle=0.0, mirror=False, width=0.5):
    """The caterpillar of the larch budmoth: a slim grey body with a dark head at the right."""
    p = Pen(c, x, y, s, angle, mirror=mirror)
    for q in (0.30, 0.22, 0.14, -0.06, -0.15, -0.24, -0.42):
        p.line([(q, -0.05), (q, -0.13)], width=width)
    p.blob([(0.42, 0.0), (0.34, 0.085), (0.12, 0.09), (-0.12, 0.10), (-0.36, 0.08), (-0.50, 0.01), (-0.36, -0.07), (0.0, -0.075), (0.34, -0.07)],
           fill=tint("ink", 0.55), width=width)
    for q in (-0.36, -0.22, -0.08, 0.06, 0.20):
        p.line([(q, 0.085), (q, -0.065)], width=0.4)
    p.disc(0.42, 0.005, 0.075)


def wasp(c, x, y, s, mirror=False, angle=0.0, width=0.5):
    """A small slender wasp from the side, head at the right, its wings up."""
    p = Pen(c, x, y, s, angle, mirror=mirror)
    p.blob([(0.10, 0.09), (0.0, 0.36), (-0.20, 0.50), (-0.26, 0.40), (-0.10, 0.18)], fill="white", width=width)
    p.blob([(0.12, 0.09), (0.18, 0.34), (0.06, 0.52), (-0.03, 0.44), (0.02, 0.22)], fill="white", width=width)
    for a, b in ((0.20, 0.30), (0.12, 0.10), (0.05, -0.12)):
        p.line([(a, -0.04), (a * 0.5 + b * 0.5 + 0.03, -0.16), (b, -0.28)], width=width)
    p.line([(-0.50, -0.07), (-0.72, -0.12)], width=width)
    p.blob([(0.0, 0.02), (-0.16, 0.07), (-0.36, 0.04), (-0.52, -0.07), (-0.34, -0.08), (-0.12, -0.05)], fill=tint("rna", 0.25), width=width)
    p.blob([(0.24, 0.02), (0.16, 0.11), (0.02, 0.08), (-0.02, 0.01), (0.06, -0.06), (0.20, -0.05)], fill="ink", width=width)
    p.disc(0.31, 0.03, 0.075)
    p.curve([(0.36, 0.07), (0.50, 0.17), (0.62, 0.14)], width=width)


def moth(c, x, y, s, angle=0.0, width=0.6):
    """A small grey moth with open wings, head up."""
    p = Pen(c, x, y, s, angle)
    for m in (-1, 1):
        p.blob([(m * a, b) for a, b in ((0.02, 0.0), (0.30, 0.0), (0.42, -0.14), (0.30, -0.30), (0.08, -0.22))], fill=tint("ink", 0.80), width=width)
        p.blob([(m * a, b) for a, b in ((0.03, 0.16), (0.30, 0.26), (0.56, 0.24), (0.58, 0.10), (0.36, -0.03), (0.04, -0.02))],
               fill=tint("ink", 0.62), width=width)
        for q, v, r in ((0.22, 0.12, 0.05), (0.40, 0.14, 0.045), (0.50, 0.17, 0.03)):
            p.disc(m * q, v, r, fill=tint("ink", 0.30))
        p.curve([(m * 0.02, 0.24), (m * 0.09, 0.36), (m * 0.20, 0.42)], width=width)
    p.poly(ellipse(0.055, 0.24, y=-0.03), fill=tint("ink", 0.25), width=width)


# ------------------------------------------------------------------------------------------------ plants
def larch(c, x, y, s, angle=0.0, needles=1.0, colour=GREEN, width=0.7, tufts=6, long=1.0):
    """A larch twig of about one unit: needles stand in tufts on short knobs. `needles` is the share of needles left
    and `long` the length of a needle beside a whole one."""
    p = Pen(c, x, y, s, angle)
    p.poly([(-0.56, -0.022), (0.56, -0.010), (0.56, 0.010), (-0.56, 0.022)], fill=tint(BROWN, 0.35), width=width * 0.8)
    fan = np.linspace(-70, 70, 9)
    for k in range(tufts):
        q = -0.46 + 0.96 * k / (tufts - 1)
        m = 1 if k % 2 else -1
        p.disc(q, 0.026 * m, 0.020, fill=tint(BROWN, 0.25), color="ink", width=0.4)
        for j, a in enumerate(fan):
            if (j * 7 + k * 5) % 9 >= round(9 * needles):
                continue
            t = np.radians(90 * m + a * m)
            p.line([(q, 0.04 * m), (q + 0.16 * long * np.cos(t), 0.03 * m + 0.17 * long * np.sin(t))], color=colour, width=width * 1.3)


def leaf(p, x, y, long, wide, angle, fill, width=0.5):
    """A leaf with its foot at (x, y) in the units of the pen p."""
    out = [(0, 0), (0.25, 0.40), (0.55, 0.48), (0.85, 0.22), (1.0, 0.0), (0.85, -0.22), (0.55, -0.48), (0.25, -0.40)]
    q = sh.place(np.asarray([(a * long, b * wide) for a, b in out], float), (x, y), angle, 1.0)
    p.blob(q, fill=fill, width=width)
    p.line(sh.place(np.asarray([(0, 0), (0.85 * long, 0)], float), (x, y), angle, 1.0), width=width * 0.7)


def shoot(c, x, y, high, pairs=2, long=0.30, wide=0.16, stem=0.04, dead=False, lean=0.0, width=0.5, top=True):
    """A young broad-leaved plant with its foot at (x, y) and `high` tall. Leaves stand in pairs. A dead one is brown and bent."""
    p = Pen(c, x, y, 1.0)
    fill, wood = (tint(BROWN, 0.45), tint(BROWN, 0.35)) if dead else (tint(GREEN, 0.45), tint(GREEN, 0.60))
    line = sh.spline([(0, 0), (lean * 0.15 * high, 0.5 * high), (lean * high, high)], 8)
    p.poly(sh.tube(line, np.linspace(stem, stem * 0.6, len(line))), fill=wood, width=width)
    for k in range(pairs):
        u = (k + 1) / pairs if not top else 0.45 + 0.55 * (k + 1) / pairs
        q = line[int(round(u * (len(line) - 1)))]
        z = 1.0 - 0.18 * (pairs - 1 - k) if pairs < 4 else 1.0
        for m in (-1, 1):
            up = 22 if not dead else -48
            leaf(p, q[0], q[1], long * z, wide * z, up if m > 0 else 180 - up, fill, width=width)


def rice(c, x, y, s, stems=7, grain=False, width=0.6):
    """A hill of rice, about one unit high, with its foot at (x, y): narrow stems from one point, and long bent leaves."""
    p = Pen(c, x, y, s)
    for k in range(stems):
        u = (k - (stems - 1) / 2) / ((stems - 1) / 2)
        tip = (0.42 * u, 0.86 - 0.16 * abs(u))
        stem = sh.spline([(0.05 * u, 0), (0.16 * u, 0.42), tip], 8)
        for frac, side in ((0.45, 1 if u >= 0 else -1), (0.75, -1 if u > 0 else 1)):
            q = stem[int(frac * (len(stem) - 1))]
            arc = sh.spline([q, (q[0] + 0.10 * side, q[1] + 0.20), (q[0] + 0.27 * side, q[1] + 0.17)], 8)
            p.poly(sh.tube(arc, np.linspace(0.030, 0.006, len(arc))), fill=tint(GREEN, 0.40), width=width * 0.7)
        p.poly(sh.tube(stem, np.linspace(0.042, 0.010, len(stem))), fill=tint(GREEN, 0.55), width=width * 0.8)


def sunflower(c, x, y, s, width=0.6):
    """A sunflower with its foot at (x, y), one unit high."""
    p = Pen(c, x, y, s)
    p.poly([(-0.022, 0), (0.022, 0), (0.016, 0.72), (-0.016, 0.72)], fill=tint(GREEN, 0.45), width=width)
    for yy, m in ((0.20, 1), (0.32, -1), (0.46, 1)):
        leaf(p, 0.0, yy, 0.27, 0.19, 24 if m > 0 else 156, tint(GREEN, 0.45), width=width)
    for k in range(16):
        leaf(p, 0.0, 0.80, 0.215, 0.075, 360 * k / 16, tint("rna", 0.45), width=width * 0.7)
    p.disc(0, 0.80, 0.105, fill=tint(BROWN, 0.10), color="ink", n=24)


def snow(c, x, y, r, color="ink", width=0.8):
    """A snowflake with six arms."""
    for k in range(6):
        t = np.radians(60 * k + 30)
        u = np.array([np.cos(t), np.sin(t)])
        c.segment((x, y), tuple(np.array([x, y]) + r * u), color=color, width=width)
        for m in (-1, 1):
            v = np.array([np.cos(t + m * 0.9), np.sin(t + m * 0.9)])
            q = np.array([x, y]) + 0.55 * r * u
            c.segment(tuple(q), tuple(q + 0.33 * r * v), color=color, width=width * 0.8)


# ------------------------------------------------------------------------------------------------ graphs
def frame(c, xr, yr, xname="", yname="", xticks=(), yticks=(), xticklabels=None, yticklabels=None, xgap=16.0,
          over=(0.03, 0.06)):
    """The axes of a plot in the units of the data, with names in words. xgap is how far (points) the name of the x
    axis is under the axis; the name of the y axis starts at the axis and stands above its end."""
    from bhb.figlib import physics as ph
    (x0, x1), (y0, y1) = xr, yr
    ox, oy = over[0] * (x1 - x0), over[1] * (y1 - y0)
    ph.Frame(c, xr, yr).axes("", "", xticks=xticks, yticks=yticks, xticklabels=xticklabels, yticklabels=yticklabels,
                             grid=False, over=(ox, oy))
    if xname:
        c.text(((x0 + x1) / 2, y0), xname, pos="below", gap=xgap, color="mutedtext")
    if yname:
        c.text((x0, y1 + oy), yname, pos="above right", gap=2, color="mutedtext")


class Stretch:
    """A window in inches on a plot whose axes have other units: (0, 0) of the drawing stands at (x, y) of the plot, and
    one inch is ux units of x and uy units of y."""

    def __init__(self, c, x, y, ux, uy):
        self.c, self.o, self.u = c, np.array([x, y], float), np.array([ux, uy], float)

    def to(self, pts):
        return [tuple(q) for q in self.o + np.asarray(pts, float) * self.u]

    def polygon(self, pts, **kw):
        self.c.polygon(self.to(pts), **kw)

    def spline(self, pts, closed=False, **kw):
        q = self.to(sh.spline(pts, 8, closed=closed))
        if closed:
            self.c.polygon(q, **kw)
        else:
            self.c.path(q, **kw)

    def path(self, pts, **kw):
        self.c.path(self.to(pts), **kw)
