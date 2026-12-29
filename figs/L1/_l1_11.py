"""Helpers shared by the figures of L1, Chapter 11, "Food webs".

A drawing is made in inches; a living thing is about one unit long in its own units and is placed with a middle (x, y)
and a scale s. A solid arrow goes from the eaten to the eater, a dashed arrow with a sign is an influence. The letters
P, H, C and D stand in small circles, each with one colour in the whole volume."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "L1"

LINE = 0.165                       # the distance of two lines of a label, in inches
ROCK = tint("muted", 0.72)
SEA = tint("water", 0.86)
MUD = tint("membrane", 0.62)
FUR = tint("membrane", 0.45)
KELP = tint("membrane", 0.30)
GREEN = "plastid"
LEAF = tint("plastid", 0.45)
SHELL = "white"
STAR = tint("accent", 0.35)
MUSSEL = tint("dna", 0.40)
YELLOW = "yellow!75!rna"
LETTER = {"P": tint("plastid", 0.70), "H": tint("rna", 0.70), "C": tint("accent", 0.60), "D": tint("membrane", 0.70)}


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), "\\strut " + words, pos=pos, color=color, **kw)


def lines(c, x, y, words, **kw):
    """The lines of a label under each other, the first at the height y."""
    for k, one in enumerate(words):
        c.text((x, y - LINE * k), "\\strut " + one, **kw)


def rect(c, x0, y0, x1, y1, **kw):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], **kw)


def lead(c, *pts, width=0.6):
    """A thin line from a label to its thing."""
    c.path(list(pts), color="ink", width=width)


def oval(x, y, a, b=0.0, n=36):
    return sh.blob(a, b or a, rough=0, n=n) + np.array([x, y])


def at(pts, x, y, s=1.0, angle=0.0, mirror=False):
    return sh.place(np.asarray(pts, float), (x, y), angle, s, mirror)


def polar(x, y, r, deg):
    return np.array([x + r * math.cos(math.radians(deg)), y + r * math.sin(math.radians(deg))])


def sea(c, x0, x1, y, high=0.03, waves=6, color="water", width=1.1):
    """The surface of the water as a wavy line."""
    x = np.linspace(x0, x1, 12 * waves)
    c.path(np.stack([x, y + high * np.sin((x - x0) / (x1 - x0) * 2 * math.pi * waves)], axis=1), color=color, width=width)


def letter(c, x, y, k, r=0.10):
    """The letter of a kind of food in its circle."""
    c.circle((x, y), r, fill=LETTER[k], color="ink", width=0.6, n=36)
    c.text((x, y), k)


def sign(c, x, y, plus, r=0.085):
    """The sign of an influence in a small white disc."""
    c.circle((x, y), r, fill="white", color="ink", width=0.7, n=30)
    c.segment((x - 0.55 * r, y), (x + 0.55 * r, y), color="ink", width=1.2)
    if plus:
        c.segment((x, y - 0.55 * r), (x, y + 0.55 * r), color="ink", width=1.2)


def frame(c, xr, yr, xname="", yname="", xticks=(), yticks=(), xticklabels=None, yticklabels=None, xgap=16.0,
          over=(0.03, 0.06), box=None):
    """The axes of a plot in the units of the data, with names in words; box places them in a drawing."""
    from bhb.figlib import physics as ph
    f = ph.Frame(c, xr, yr, box=box)
    b = f.box
    ox, oy = over[0] * (b[2] - b[0]), over[1] * (b[3] - b[1])
    f.axes("", "", xticks=xticks, yticks=yticks, xticklabels=xticklabels, yticklabels=yticklabels, grid=False, over=(ox, oy))
    if xname:
        c.text(((b[0] + b[2]) / 2, b[1]), xname, pos="below", gap=xgap, color="mutedtext")
    if yname:
        c.text((b[0], b[3] + oy), yname, pos="above right", gap=2, color="mutedtext")
    return f


# ------------------------------------------------------------------------------------------------ on the rock
def sea_star(c, x, y, s, angle=90.0, fill=STAR, width=0.8):
    """Pisaster from above, s across: five thick arms with pale spines."""
    pts = []
    for k in range(5):
        a = angle + 72 * k
        pts += [polar(0, 0, 0.50, a - 7), polar(0, 0, 0.52, a), polar(0, 0, 0.50, a + 7), polar(0, 0, 0.36, a + 17), polar(0, 0, 0.215, a + 36), polar(0, 0, 0.36, a + 55)]
    c.spline(at(pts, x, y, s), closed=True, fill=fill, color="ink", width=width)
    for k in range(5):
        for r in (0.10, 0.18, 0.26, 0.34, 0.42):
            c.circle(at([polar(0, 0, r, angle + 72 * k)], x, y, s)[0], 0.017 * s, fill="white", color=None, n=8)
        for m in (-1, 1):
            for r in (0.20, 0.30):
                c.circle(at([polar(0, 0, r, angle + 72 * k + m * (22 if r < 0.25 else 13))], x, y, s)[0], 0.013 * s, fill="white", color=None, n=8)


def barnacle(c, x, y, r, key=0, width=0.6):
    """An acorn barnacle from above: a ring of plates with a small opening."""
    g = sh.rng("barnacle", key)
    a0 = g.uniform(0, 60)
    c.spline([polar(x, y, r * g.uniform(0.92, 1.06), a0 + 30 * k) for k in range(12)], closed=True, fill=SHELL, color="ink", width=width)
    for k in range(6):
        c.segment(polar(x, y, 0.42 * r, a0 + 60 * k), polar(x, y, 0.88 * r, a0 + 60 * k), color="ink", width=width * 0.6)
    c.polygon(at([(0.40, 0), (0, 0.24), (-0.40, 0), (0, -0.24)], x, y, r, a0), fill="ink", color=None)


def mussel(c, x, y, s, angle=90.0, width=0.6, fill=MUSSEL):
    """A mussel from the side, its narrow end down for angle 90, s long."""
    c.spline(at([(-0.50, 0.0), (-0.30, 0.14), (0.05, 0.22), (0.36, 0.20), (0.50, 0.02), (0.38, -0.15), (0.05, -0.17), (-0.30, -0.12)], x, y, s, angle), closed=True, fill=fill, color="ink", width=width)
    c.spline(at([(-0.42, 0.0), (-0.12, 0.05), (0.20, 0.10), (0.30, 0.0), (0.18, -0.08)], x, y, s, angle), color="white", width=width * 0.8)


def chiton(c, x, y, s, angle=90.0, width=0.7):
    """A chiton from above: a dark girdle and eight plates in a row, s long."""
    c.polygon(at(oval(0, 0, 0.50, 0.29), x, y, s, angle), fill=tint("ink", 0.35), color="ink", width=width)
    c.polygon(at(oval(0, 0, 0.41, 0.17), x, y, s, angle), fill=tint("membrane", 0.72), color="ink", width=width * 0.7)
    for k in range(1, 8):
        u = -0.41 + 0.82 * k / 8
        b = 0.17 * math.sqrt(max(0.0, 1 - (u / 0.41) ** 2))
        c.path(at([(u, b), (u + 0.035, 0), (u, -b)], x, y, s, angle), color="ink", width=width * 0.7)


def limpet(c, x, y, r, width=0.6):
    """A limpet from above: a low cone with ribs."""
    c.polygon(oval(x, y, r, 0.82 * r), fill=tint("rna", 0.65), color="ink", width=width)
    for k in range(12):
        a = polar(0, 0, 1, 30 * k)
        c.segment((x + 0.25 * r * a[0], y + 0.2 * r * a[1]), (x + 0.85 * r * a[0], y + 0.7 * r * a[1]), color="ink", width=width * 0.5)
    c.circle((x, y), 0.13 * r, fill="white", color="ink", width=width * 0.7, n=14)


def seaweed(c, x, y, s, angle=0.0, width=1.8, color=GREEN):
    """A small forked seaweed, s high, its foot at (x, y)."""
    def fork(p, a, long, n):
        q = polar(*p, long, a)
        c.segment(p, q, color=color, width=width * (0.55 + 0.15 * n))
        if n:
            fork(q, a + 24, 0.72 * long, n - 1)
            fork(q, a - 24, 0.72 * long, n - 1)
    fork(np.array([x, y]), 90 + angle, 0.36 * s, 3)


# ------------------------------------------------------------------------------------------------ in the sea
def kelp(c, x, y, h, key=0, pairs=9, width=0.6, lean=0.0, crown=0.0):
    """A tall kelp on the rock at (x, y), h high: a holdfast, a stalk and long blades to both sides; crown is how far
    the top lies along the surface."""
    g = sh.rng("kelp", key)
    t = np.linspace(0, 1, 40)
    px = x + lean * t + 0.035 * h ** 0.5 * np.sin(2.2 * math.pi * t + g.uniform(0, 6)) * t
    line = np.stack([px, y + h * t], axis=1)
    if crown:
        end = line[-1]
        line = np.vstack([line, sh.spline(np.array([end, end + (0.35 * crown, 0.03), end + (crown, 0.0)]), 8)[1:]])
    for a in (-60, -25, 25, 60):
        c.segment((x, y + 0.03), polar(x, y + 0.03, 0.07, 270 + a), color="ink", width=0.8)
    for k in range(pairs):
        u = 0.16 + 0.80 * k / max(1, pairs - 1)
        q = line[int(u * 39)]
        m = 1 if k % 2 else -1
        long = (0.30 + 0.05 * g.uniform(-1, 1)) * min(1.0, h)
        droop = g.uniform(5, 30)
        b = at([(0, 0), (0.30, 0.10), (0.65, 0.085), (1, 0), (0.65, -0.06), (0.30, -0.08)], *q, long, droop if m > 0 else 180 - droop)
        c.spline(b, closed=True, fill=KELP, color="ink", width=width * 0.8)
    c.path(line, color="membrane", width=1.7)
    return line


def urchin(c, x, y, r, key=0, width=0.6):
    """A sea urchin: a dark ball with spines, r is the radius with the spines."""
    g = sh.rng("urchin", key)
    for k in range(20):
        a = 18 * k + g.uniform(-4, 4)
        c.segment(polar(x, y, 0.5 * r, a), polar(x, y, r * g.uniform(0.88, 1.05), a), color="signal", width=width)
    c.circle((x, y), 0.60 * r, fill=tint("signal", 0.25), color="ink", width=width, n=26)


def otter(c, x, y, s, prey=True, width=0.8):
    """A sea otter on its back at the surface, its head to the right, s long; (x, y) is its middle."""
    def p(pts):
        return at(pts, x, y, s)
    c.spline(p([(-0.36, 0.02), (-0.50, 0.07), (-0.60, 0.05), (-0.52, 0.0), (-0.36, -0.03)]), closed=True, fill=FUR, color="ink", width=width)
    for u in (-0.40, -0.31):
        c.spline(p([(u + 0.07, 0.03), (u + 0.02, 0.13), (u - 0.03, 0.20), (u - 0.08, 0.17), (u - 0.03, 0.05)]), closed=True, fill=tint("membrane", 0.20), color="ink", width=width)
    c.spline(p([(-0.42, 0.0), (-0.28, 0.09), (0.0, 0.12), (0.22, 0.10), (0.34, 0.02), (0.24, -0.08), (0.0, -0.13), (-0.28, -0.09)]), closed=True, fill=FUR, color="ink", width=width)
    c.spline(p([(0.24, 0.05), (0.27, 0.17), (0.37, 0.22), (0.47, 0.17), (0.49, 0.06), (0.42, -0.03), (0.30, -0.04)]), closed=True, fill=tint("membrane", 0.72), color="ink", width=width)
    c.polygon(p(oval(0.42, 0.155, 0.032, 0.022, n=14)), fill="ink", color=None)
    c.circle(p([(0.345, 0.155)])[0], 0.016 * s, fill="ink", color=None, n=10)
    for a in (75, 95, 115):
        c.segment(p([(0.42, 0.16)])[0], polar(*p([(0.42, 0.16)])[0], 0.13 * s, a - 40), color="ink", width=width * 0.5)
    for u in (0.02, 0.14):
        c.spline(p([(u + 0.09, 0.05), (u + 0.07, 0.15), (u, 0.19)]), color="membrane", width=3.2 * width * max(s, 0.55), cap="round")
    if prey:
        urchin(c, *p([(0.05, 0.215)])[0], 0.075 * s, width=0.5)


def orca(c, x, y, s, angle=0.0, mirror=False, width=0.8, black=tint("ink", 0.10)):
    """A killer whale from the side, its head to the right, s long."""
    def p(pts):
        return at(pts, x, y, s, angle, mirror)
    c.spline(p([(-0.40, 0.02), (-0.47, 0.055), (-0.54, 0.11), (-0.52, 0.035), (-0.53, -0.055), (-0.46, -0.02)]), closed=True, fill=black, color="ink", width=width)
    c.polygon(p([(-0.045, 0.115), (-0.075, 0.27), (-0.06, 0.29), (0.02, 0.21), (0.10, 0.11)]), fill=black, color="ink", width=width)
    c.spline(p([(0.50, 0.0), (0.44, 0.065), (0.30, 0.105), (0.08, 0.125), (-0.16, 0.095), (-0.34, 0.045), (-0.44, 0.02), (-0.44, -0.01), (-0.30, -0.035), (-0.08, -0.085), (0.12, -0.105), (0.32, -0.085), (0.45, -0.045)]), closed=True, fill=black, color="ink", width=width)
    c.spline(p([(0.475, -0.022), (0.36, -0.03), (0.16, -0.055), (-0.02, -0.055), (-0.22, -0.02), (-0.26, -0.038), (-0.08, -0.083), (0.12, -0.102), (0.32, -0.082), (0.44, -0.045)]), closed=True, fill="white", color=None)
    c.polygon(p(at(oval(0, 0, 0.055, 0.023, n=20), 0.325, 0.045, 1.0, -12)), fill="white", color=None)
    c.spline(p([(-0.10, 0.09), (-0.03, 0.105), (-0.02, 0.07), (-0.09, 0.06)]), closed=True, fill=tint("ink", 0.60), color=None)
    c.spline(p([(0.22, -0.06), (0.25, -0.17), (0.17, -0.225), (0.10, -0.17), (0.12, -0.08)]), closed=True, fill=black, color="ink", width=width)


# ------------------------------------------------------------------------------------------------ in the rice field
def rice(c, x, y, s, stems=7, width=1.4, key=0):
    """A tuft of rice, s high, its foot at (x, y)."""
    g = sh.rng("rice", key)
    for k in range(stems):
        u = (k - (stems - 1) / 2) / max(1, (stems - 1) / 2)
        h = s * (1 - 0.22 * abs(u)) * g.uniform(0.92, 1.0)
        a = np.array([x + 0.035 * u * s, y])
        b = np.array([x + 0.42 * u * s, y + h])
        mid = np.array([x + 0.10 * u * s, y + 0.62 * h])
        q = sh.spline(np.array([a, mid, b, b + (0.10 * s * np.sign(u or 1), -0.05 * s)]), 10)
        c.polygon(sh.tube(q, np.linspace(0.045, 0.012, len(q)) * s), fill=LEAF, color=GREEN, width=0.6)
    return x, y


def midge(c, x, y, s, angle=0.0, width=0.7, mirror=False):
    """A midge without a mouth to bite, from the side, its head to the right."""
    def p(pts):
        return at(pts, x, y, s, angle, mirror)
    for a, b, e in ((0.20, 0.34, 0.52), (0.12, 0.12, 0.14), (0.06, -0.12, -0.26)):
        c.path(p([(a, -0.02), ((a + b) / 2 + 0.03, 0.06 - 0.10), (b, -0.24), (e, -0.40)]), color="ink", width=width * 0.8)
    c.spline(p([(0.06, 0.02), (-0.18, 0.02), (-0.50, -0.09), (-0.52, -0.12), (-0.20, -0.07), (0.06, -0.06)]), closed=True, fill=tint("rna", 0.55), color="ink", width=width)
    c.spline(p([(0.10, 0.09), (-0.10, 0.14), (-0.38, 0.09), (-0.40, 0.03), (-0.12, 0.03)]), closed=True, fill=tint("water", 0.80), color="ink", width=width * 0.8)
    c.spline(p([(0.25, 0.0), (0.22, 0.11), (0.10, 0.14), (0.02, 0.06), (0.06, -0.06), (0.18, -0.06)]), closed=True, fill=tint("rna", 0.35), color="ink", width=width)
    c.circle(p([(0.29, 0.01)])[0], 0.05 * s, fill="ink", color="ink", width=width * 0.6, n=20)
    for m in (0.18, -0.02):
        q = p([(0.31, 0.03), (0.44, 0.10 + m)])
        c.segment(*q, color="ink", width=width * 0.8)
        for t in (0.4, 0.6, 0.8, 1.0):
            z = q[0] + t * (q[1] - q[0])
            c.segment(z - (0, 0.035 * s), z + (0, 0.035 * s), color="ink", width=width * 0.5)


def larva(c, x, y, s, angle=0.0, width=0.7):
    """The larva of a midge, a thin worm with a head, its head to the right."""
    q = sh.spline(at([(-0.48, 0.10), (-0.30, -0.06), (-0.08, -0.07), (0.12, 0.06), (0.36, 0.04)], x, y, s, angle), 10)
    c.polygon(sh.tube(q, np.linspace(0.07, 0.10, len(q)) * s), fill=tint("rna", 0.55), color="ink", width=width)
    d = sh.normals(q)
    for k in range(4, len(q) - 2, 4):
        c.segment(q[k] - 0.042 * s * d[k], q[k] + 0.042 * s * d[k], color="ink", width=width * 0.5)
    c.polygon(at(oval(0.42, 0.035, 0.07, 0.055, n=20), x, y, s, angle), fill=tint("ink", 0.25), color="ink", width=width)


def hopper(c, x, y, s, angle=0.0, width=0.7, mirror=False):
    """A brown planthopper from the side, its head to the right, its wings folded like a roof."""
    def p(pts):
        return at(pts, x, y, s, angle, mirror)
    for a, b in ((0.22, 0.30), (0.10, 0.10), (-0.05, -0.14)):
        c.path(p([(a, -0.08), ((a + b) / 2 + 0.03, -0.17), (b, -0.26)]), color="ink", width=width)
    c.spline(p([(0.42, 0.02), (0.36, 0.12), (0.20, 0.15), (-0.05, 0.12), (-0.25, 0.02), (-0.20, -0.08), (0.10, -0.12), (0.36, -0.08)]), closed=True, fill=tint("membrane", 0.15), color="ink", width=width)
    c.spline(p([(0.18, 0.14), (-0.10, 0.17), (-0.42, 0.08), (-0.52, -0.02), (-0.36, -0.06), (0.0, -0.03), (0.18, 0.02)]), closed=True, fill=tint("membrane", 0.60), color="ink", width=width)
    c.circle(p([(0.35, 0.035)])[0], 0.035 * s, fill="ink", color=None, n=14)


def spider(c, x, y, s, angle=90.0, width=0.8, thin=False, fill=tint("accent", 0.35)):
    """A spider from above, its head to the right for angle 0, s the span of its legs; thin draws the long-jawed kind."""
    legs = ((55, 20, 0.30, 0.56), (25, 60, 0.28, 0.48), (-10, 115, 0.28, 0.48), (-45, 155, 0.30, 0.56))
    if thin:
        legs = ((0, 9, 0.34, 0.70), (0, 20, 0.28, 0.58), (0, 150, 0.20, 0.36), (0, 170, 0.34, 0.68))
    for _, b, r1, r2 in legs:
        for m in (-1, 1):
            k, e = polar(0, 0, r1, b), polar(0, 0, r2, b - 3 if b < 90 else b + 3)
            c.path(at([(0.04 if b < 90 else 0.0, 0.0), (k[0], (k[1] + 0.045) * m), (e[0], e[1] * m)], x, y, s, angle), color="ink", width=width * 1.3)
    a, b = (0.24, 0.065) if thin else (0.21, 0.145)
    c.polygon(at(oval(-0.05 - a, 0, a, b, n=28), x, y, s, angle), fill=fill, color="ink", width=width)
    c.polygon(at(oval(0.05, 0, 0.12, 0.06 if thin else 0.10, n=24), x, y, s, angle), fill=fill, color="ink", width=width)
    if thin:
        for m in (-1, 1):
            c.path(at([(0.16, 0.02 * m), (0.24, 0.06 * m), (0.32, 0.025 * m)], x, y, s, angle), color="ink", width=width * 1.8)


def straw(c, x, y, s, width=0.7):
    """Old stalks of rice that lie in the mud, with small dots for the microbes on them."""
    for (u, v), a, long in (((-0.05, 0.12), 14, 0.95), ((0.08, 0.02), -8, 0.95), ((-0.10, -0.10), 5, 0.80), ((0.16, 0.16), -32, 0.55)):
        c.polygon(at([(-long / 2, -0.028), (long / 2, -0.028), (long / 2, 0.028), (-long / 2, 0.028)], x + u * s, y + v * s, s, a), fill=tint("rna", 0.68), color="ink", width=width)
    g = sh.rng("straw")
    for _ in range(26):
        c.circle((x + g.uniform(-0.42, 0.45) * s, y + g.uniform(-0.16, 0.20) * s), 0.016 * s, fill="membrane", color=None, n=8)


def algae(c, x, y, s, width=0.6):
    """Algae of still water, much enlarged: a thread of cells, round cells and a four-celled one."""
    for k in range(6):
        q = polar(x - 0.10 * s, y - 0.55 * s, 0.80 * s, 122 - 11 * k)
        c.polygon(at(oval(0, 0, 0.082, 0.055, n=20), *q, s, 32 - 11 * k), fill=LEAF, color=GREEN, width=width * 1.3)
    for u, v, r in ((-0.30, -0.10, 0.075), (0.36, 0.13, 0.065), (0.10, -0.20, 0.06), (0.40, -0.14, 0.075)):
        c.circle((x + u * s, y + v * s), r * s, fill=LEAF, color=GREEN, width=width * 1.3, n=24)
    for k in range(4):
        c.polygon(at(oval(0, 0, 0.075, 0.032, n=18), x + (-0.08 + 0.062 * k) * s, y - 0.02 * s, s, 90), fill=LEAF, color=GREEN, width=width * 1.3)


# ------------------------------------------------------------------------------------------------ at the pond
def fish(c, x, y, s, mirror=False, width=0.8, fill=tint("rna", 0.60), angle=0.0):
    """A sunfish-like fish of a pond, its head to the right, s long."""
    def p(pts):
        return at(pts, x, y, s, angle, mirror)
    c.polygon(p([(-0.32, 0.05), (-0.50, 0.17), (-0.46, 0.0), (-0.50, -0.17), (-0.32, -0.05)]), fill=fill, color="ink", width=width)
    c.spline(p([(0.18, 0.18), (0.02, 0.30), (-0.20, 0.24), (-0.26, 0.10)]), closed=True, fill=fill, color="ink", width=width)
    c.spline(p([(-0.02, -0.18), (-0.14, -0.28), (-0.24, -0.20), (-0.22, -0.09)]), closed=True, fill=fill, color="ink", width=width)
    c.spline(p([(0.50, 0.0), (0.38, 0.13), (0.16, 0.21), (-0.08, 0.18), (-0.30, 0.06), (-0.36, 0.0), (-0.30, -0.06), (-0.08, -0.17), (0.16, -0.19), (0.38, -0.11)]), closed=True, fill=fill, color="ink", width=width)
    c.spline(p([(0.27, 0.14), (0.22, 0.0), (0.27, -0.13)]), color="ink", width=width * 0.8)
    c.polygon(p([(0.16, 0.0), (0.0, 0.055), (0.0, -0.06)]), fill="white", color="ink", width=width * 0.7)
    c.circle(p([(0.37, 0.045)])[0], 0.033 * s, fill="white", color="ink", width=width * 0.8, n=20)
    c.circle(p([(0.375, 0.045)])[0], 0.013 * s, fill="ink", color=None, n=10)


def dragonfly(c, x, y, s, angle=0.0, width=0.7):
    """A dragonfly from above, its head to the right for angle 0, s the span of its wings."""
    for u, v, a in ((0.10, 0.50, 6), (-0.02, 0.48, -10)):
        for m in (-1, 1):
            q = at([(0, 0.02), (0.05, 0.25), (0.045, v), (-0.03, v + 0.02), (-0.09, 0.30), (-0.06, 0.05)], u, 0, 1.0, a)
            c.spline(at([(e[0], e[1] * m) for e in q], x, y, s, angle), closed=True, fill=tint("water", 0.80), color="ink", width=width * 0.8)
    c.polygon(at([(0.0, 0.035), (-0.60, 0.022), (-0.64, 0.0), (-0.60, -0.022), (0.0, -0.035)], x, y, s, angle), fill=tint("accent", 0.20), color="ink", width=width)
    c.polygon(at(oval(0.05, 0, 0.12, 0.075, n=24), x, y, s, angle), fill=tint("accent", 0.20), color="ink", width=width)
    for m in (-1, 1):
        c.polygon(at(oval(0.20, 0.035 * m, 0.05, 0.045, n=18), x, y, s, angle), fill="ink", color="ink", width=width * 0.5)


def nymph(c, x, y, s, angle=0.0, width=0.7):
    """The larva of a dragonfly from above, its head to the right for angle 0, s long."""
    for a, b, e in ((0.20, 0.36, 0.42), (0.12, 0.10, 0.02), (0.05, -0.14, -0.30)):
        for m in (-1, 1):
            c.path(at([(a, 0.05 * m), (b, 0.24 * m), (e, 0.36 * m)], x, y, s, angle), color="ink", width=width * 1.2)
    c.spline(at([(0.12, 0.09), (-0.10, 0.13), (-0.30, 0.13), (-0.46, 0.05), (-0.52, 0.0), (-0.46, -0.05), (-0.30, -0.13), (-0.10, -0.13), (0.12, -0.09)], x, y, s, angle), closed=True, fill=tint("accent", 0.50), color="ink", width=width)
    for u in (-0.36, -0.26, -0.16, -0.06):
        c.segment(*at([(u, 0.11), (u, -0.11)], x, y, s, angle), color="ink", width=width * 0.6)
    c.spline(at([(0.12, 0.10), (0.30, 0.09), (0.40, 0.13), (0.46, 0.0), (0.40, -0.13), (0.30, -0.09), (0.12, -0.10)], x, y, s, angle), closed=True, fill=tint("accent", 0.50), color="ink", width=width)
    for m in (-1, 1):
        c.circle(at([(0.39, 0.095 * m)], x, y, s, angle)[0], 0.035 * s, fill="ink", color=None, n=12)


def bee(c, x, y, s, angle=0.0, mirror=False, width=0.6):
    """A bee in flight from the side, its head to the right, s long."""
    def p(pts):
        return at(pts, x, y, s, angle, mirror)
    c.spline(p([(0.05, 0.12), (-0.02, 0.45), (-0.20, 0.50), (-0.22, 0.32), (-0.04, 0.12)]), closed=True, fill=tint("water", 0.80), color="ink", width=width)
    c.spline(p([(0.10, 0.12), (0.18, 0.44), (0.04, 0.55), (-0.04, 0.36), (0.02, 0.12)]), closed=True, fill=tint("water", 0.80), color="ink", width=width)
    c.polygon(p(oval(-0.20, -0.02, 0.30, 0.18)), fill=YELLOW, color="ink", width=width)
    for u in (-0.36, -0.24, -0.12):
        b = 0.16 * math.sqrt(1 - ((u + 0.20) / 0.30) ** 2)
        c.segment(*p([(u, -0.02 + b), (u, -0.02 - b)]), color="ink", width=width * 2.6)
    c.polygon(p(oval(0.12, 0.01, 0.16, 0.16)), fill=tint("membrane", 0.20), color="ink", width=width)
    c.circle(p([(0.33, -0.02)])[0], 0.10 * s, fill="ink", color="ink", width=width, n=20)


def bush(c, x, y, s, flowers=9, width=0.8, key=0):
    """A yellow-flowered St John's wort with thin leaves, s high, its foot at (x, y)."""
    g = sh.rng("bush", key)
    tips = []
    for k in range(7):
        u = (k - 3) / 3
        q = sh.spline(np.array([(x + 0.02 * u, y), (x + 0.16 * u * s, y + 0.45 * s), (x + 0.44 * u * s, y + s * (0.98 - 0.22 * u * u) * g.uniform(0.94, 1.0))]), 12)
        c.path(q, color="membrane", width=width * 1.6)
        d = sh.tangents(q)
        for j in range(9, len(q), 3 if s < 0.6 else 2):
            for m in (-1, 1):
                a = math.degrees(math.atan2(d[j][1], d[j][0])) + 42 * m
                c.segment(q[j], polar(*q[j], 0.10 * s, a), color=GREEN, width=width * 1.3)
        tips += [q[-1], q[-8]]
    order = [0, 4, 8, 12, 2, 6, 10, 5, 9, 1, 13]
    for k in order[:flowers]:
        flower(c, *tips[k], 0.075 * s, turn=20 * k, width=width * 0.6)
    return tips


def flower(c, x, y, r, turn=0.0, width=0.5):
    """A yellow flower with five petals."""
    for k in range(5):
        a = turn + 72 * k
        c.polygon(at(oval(0.58, 0, 0.44, 0.30, n=16), x, y, r, a), fill=YELLOW, color="ink", width=width)
    c.circle((x, y), 0.22 * r, fill="rna", color=None, n=12)


# ------------------------------------------------------------------------------------------------ by the stream
def willow(c, x, y, h, key=0, bitten=False, stems=7, width=1.2):
    """A willow shrub, h high, its foot at (x, y); on a bitten one each shoot ends as if cut."""
    g = sh.rng("willow", key)
    for k in range(stems):
        u = (k - (stems - 1) / 2) / ((stems - 1) / 2)
        top = np.array([x + 0.40 * u * h, y + h * (1 - 0.28 * u * u) * (1.0 if k == stems // 2 else g.uniform(0.90, 0.99))])
        q = sh.spline(np.array([(x + 0.03 * u * h, y), (x + 0.20 * u * h, y + 0.5 * h), top]), 10)
        c.path(q, color="membrane", width=width)
        d = sh.tangents(q)
        n = len(q)
        for j in range(5, n - (3 if bitten else 0), 2):
            for m in (-1, 1):
                a = math.degrees(math.atan2(d[j][1], d[j][0])) + 34 * m
                long = max(0.075, 0.10 * h ** 0.5)
                c.polygon(at(oval(0.55, 0, 0.5, 0.13, n=12), *q[j], long, a), fill=LEAF, color=GREEN, width=0.4)
        if bitten:
            e = q[-1]
            c.segment(e - (0.022, 0), e + (0.022, 0), color="ink", width=1.4)


def fence(c, x0, x1, y, h, posts=5, color="muted"):
    """A wire fence in front of a plot."""
    for t in np.linspace(0, 1, posts):
        c.segment((x0 + t * (x1 - x0), y), (x0 + t * (x1 - x0), y + h), color="ink", width=1.1)
    for t in np.linspace(0.18, 0.94, 5):
        c.segment((x0, y + t * h), (x1, y + t * h), color=color, width=0.6)


def dam(c, x, y, s, width=0.6):
    """A small dam of sticks across a stream; (x, y) is the middle of its foot and s its height."""
    for (u, v), a in (((0, 0.14), 6), ((-0.05, 0.36), -10), ((0.04, 0.58), 9), ((0.0, 0.82), -5)):
        long = 1.5 - 0.55 * v
        c.polygon(at([(-long / 2, -0.10), (long / 2, -0.10), (long / 2, 0.10), (-long / 2, 0.10)], x + u * s, y + v * s, s, a), fill=tint("membrane", 0.35), color="ink", width=width)


# ------------------------------------------------------------------------------------------------ the picture of the word
def arch(c, x, y, r, width=0.8, stones=4, fill=ROCK, key_fill="accent"):
    """A round arch on two feet with a dark keystone; (x, y) is the middle of its base line, r the outer radius."""
    r0 = 0.62 * r
    half = 11.0
    cuts = list(np.linspace(0, 90 - half, stones + 1))
    for side in (0, 1):
        for a, b in zip(cuts[:-1], cuts[1:], strict=True):
            t = np.linspace(a, b, 6)
            t = 180 - t if side else t
            c.polygon([polar(x, y, r, k) for k in t] + [polar(x, y, r0, k) for k in t[::-1]], fill=fill, color="ink", width=width)
    t = np.linspace(90 - half, 90 + half, 6)
    c.polygon([polar(x, y, 1.09 * r, k) for k in t] + [polar(x, y, 0.95 * r0, k) for k in t[::-1]], fill=key_fill, color="ink", width=width)
    for m in (-1, 1):
        rect(c, x + m * (r0 + r) / 2 - 0.23 * r, y - 0.16 * r, x + m * (r0 + r) / 2 + 0.23 * r, y, fill=fill, color="ink", width=width)
