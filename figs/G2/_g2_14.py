"""Helpers of the figures of G2, Chapter 14, "Genes that move". One unit of a drawing is one inch on the page.

DNA is blue, RNA orange and protein plum, as in the whole kit. A mobile element is a dark blue piece in a pale blue
chromosome, and a strand that is being made has the accent colour. The pigment of maize is plum, too."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
WATER = tint("water", 0.86)
PROT = tint("protein", 0.72)
HOST = tint("dna", 0.80)            # a gene or a chromosome
STRAND = tint("dna", 0.45)          # a strand of the host
ELEM = "dna"                        # the mobile element
CREAM = tint("rna", 0.80)           # a pale kernel
PURPLE = tint("protein", 0.08)      # the pigment
BRONZE = tint("membrane", 0.05)
CELL = tint("wall", 0.86)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def inch(c, wide, high):
    c.view(0, wide, 0, high)
    c.scale_for = lambda *a: (2.54, 2.54)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def line(c, *pts, color="ink", width=1.0, **kw):
    c.spline(list(pts), color=color, width=width, cap="round", **kw)


def lead(c, *pts):
    """A thin line from a label to its part."""
    c.path(list(pts), color="ink", width=0.5)


def oval(x, y, a, b=0.0, n=48, angle=0.0, power=2.0):
    return sh.place(sh.blob(a, b or a, rough=0, n=n, power=power), (x, y), angle)


def put(x, y, s, angle=0.0):
    """A function that places points of a drawing of the size 1 at (x, y) with the size s."""
    return lambda pts: sh.place(pts, (x, y), angle, s)


def cross(c, x, y, r=0.10):
    c.path([(x - r, y - r), (x + r, y + r)], color="accent", width=2.2)
    c.path([(x - r, y + r), (x + r, y - r)], color="accent", width=2.2)


def tick(c, x, y, s=1.0):
    c.path([(x - 0.08 * s, y), (x - 0.02 * s, y - 0.07 * s), (x + 0.11 * s, y + 0.10 * s)], color="ink", width=1.6)


# ------------------------------------------------------------------------------------------------ maize
KERNEL = np.array([(0, -0.56), (0.15, -0.52), (0.30, -0.26), (0.42, 0.10), (0.44, 0.36), (0.32, 0.50), (0.12, 0.54), (0, 0.51), (-0.12, 0.54), (-0.32, 0.50), (-0.44, 0.36), (-0.42, 0.10),
                   (-0.30, -0.26), (-0.15, -0.52)])


def kernel(c, x, y, s, fill=CREAM, spots=(), width=1.0, spot=PURPLE):
    """One kernel, s high, the tip down. spots are (u, v, r) in kernel sizes."""
    q = put(x, y, s)
    out = sh.spline(KERNEL, 6, closed=True)
    c.path(q(out), closed=True, fill=fill, color=None)
    for u, v, r in spots:
        rs = sh.rng("spot", int(1000 * u), int(1000 * v))
        c.path(q(sh.place(sh.blob(r, r * 0.88, rough=0.06, rs=rs, n=24), (u, v), 20)), closed=True, fill=spot, color=None)
    c.path(q(out), closed=True, color="ink", width=width)


def scatter(seed, n, r, gap=0.02, spread=0.25):
    """n places for spots of the size r inside the shape of a kernel."""
    rs = sh.rng("kernel spots", seed)
    got = []
    for _ in range(4000):
        if len(got) == n:
            break
        size = r * rs.uniform(1 - spread, 1 + spread)
        v = rs.uniform(-0.42, 0.47)
        half = np.interp(v, [-0.52, -0.26, 0.10, 0.36, 0.50], [0.14, 0.30, 0.41, 0.43, 0.32]) - size - 0.03
        if half <= 0 or v + size > 0.49:
            continue
        u = rs.uniform(-half, half)
        if all(math.hypot(u - a, v - b) > size + t + gap for a, b, t in got):
            got.append((u, v, size))
    return got


# ------------------------------------------------------------------------------------------------ DNA and RNA
def bar(c, x0, x1, y, high=0.14, fill=HOST, color="dna", width=0.8):
    """A stretch of double-stranded DNA as a bar."""
    c.path([(x0, y - high / 2), (x1, y - high / 2), (x1, y + high / 2), (x0, y + high / 2)], closed=True, fill=fill, color=color, width=width)


def rails(c, x0, x1, y, gap=0.12, color=STRAND, width=1.8, rungs=True, step=0.085):
    """Two strands with thin pairs between them."""
    if rungs:
        for u in np.arange(x0 + step / 2, x1, step):
            c.path([(u, y - gap / 2), (u, y + gap / 2)], color=color, width=0.6)
    for m in (-1, 1):
        c.path([(x0, y + m * gap / 2), (x1, y + m * gap / 2)], color=color, width=width)


def rail_curve(c, pts, gap=0.12, color=ELEM, width=1.8, step=0.085):
    """The same along a curve."""
    p = sh.resample(sh.spline(np.array(pts, float), 16), step=step)
    n = sh.normals(p)
    a, b = p + n * gap / 2, p - n * gap / 2
    for u, v in list(zip(a, b))[1:-1]:
        c.path([u, v], color=color, width=0.6)
    c.spline(a, color=color, width=width)
    c.spline(b, color=color, width=width)


def wave(x0, x1, y, amp=0.04, pitch=0.22, n=14, slope=0.0):
    m = max(int(abs(x1 - x0) / pitch * n), 8)
    x = np.linspace(x0, x1, m)
    return np.stack([x, y + slope * (x - x0) + amp * np.sin(2 * math.pi * (x - x0) / pitch)], axis=1)


def rna(c, pts, width=1.8, color="rna"):
    c.spline(np.array(pts), color=color, width=width, cap="round")


def enzyme(c, x, y, a=0.15, b=0.12, angle=0.0, width=1.0):
    c.path(oval(x, y, a, b, angle=angle, power=2.3), closed=True, fill=PROT, color="protein", width=width)


def letters(c, x, y, word, step=0.10, color="ink"):
    """One letter in each cell of the width step, the first one with its middle at x."""
    for k, a in enumerate(word):
        c.text((x + k * step, y), r"\strut " + a, pos="center", color=color)


def start(c, x, y, long=0.30, up=0.17, on=True, color="ink"):
    """The bent arrow at the start of a gene. A gene that is off has a dashed one."""
    c.path([(x, y), (x, y + up)], color=color, width=1.2, dash="solid" if on else "densely dashed")
    if on:
        c.arrow((x, y + up), (x + long, y + up), color=color, width=1.2)
    else:
        c.path([(x, y + up), (x + long, y + up)], color=color, width=1.2, dash="densely dashed")
        c.path([(x + long - 0.05, y + up + 0.04), (x + long, y + up), (x + long - 0.05, y + up - 0.04)], color=color, width=1.2)


# ------------------------------------------------------------------------------------------------ glass and particles
def tube(c, x, y, wide, high, level, fill=WATER):
    """A tube of glass with its round lower end at (x, y), filled up to the share `level`."""
    r = wide / 2
    t = np.linspace(math.pi, 2 * math.pi, 24)
    low = np.stack([x + r * np.cos(t), y + r + r * np.sin(t)], axis=1)
    top = y + level * high
    c.path(np.vstack([[(x - r, top)], low, [(x + r, top)]]), closed=True, fill=fill, color=None)
    c.path([(x - r, top), (x + r, top)], color="water", width=0.7)
    c.path(np.vstack([[(x - r - 0.03, y + high), (x - r, y + high - 0.02)], low, [(x + r, y + high - 0.02), (x + r + 0.03, y + high)]]), color="ink", width=1.0)


def arc(x, y, r, a0, a1, n=24):
    t = np.radians(np.linspace(a0, a1, n))
    return np.stack([x + r * np.cos(t), y + r * np.sin(t)], axis=1)


def particle(c, x, y, r=0.20, knobs=11, enz=True):
    """A retrovirus: a membrane with knobs, a coat, two RNA threads and the enzymes."""
    for k in range(knobs):
        a = 2 * math.pi * k / knobs + 0.2
        c.path([(x + r * math.cos(a), y + r * math.sin(a)), (x + 1.22 * r * math.cos(a), y + 1.22 * r * math.sin(a))], color="protein", width=0.9)
        c.circle((x + 1.24 * r * math.cos(a), y + 1.24 * r * math.sin(a)), 0.085 * r + 0.008, n=16, fill="protein", color=None)
    c.circle((x, y), r, n=60, fill="white", color="membrane", width=1.8)
    c.circle((x, y), 0.74 * r, n=48, fill=PROT, color="protein", width=0.7)
    for m in (-0.22, 0.16):
        rna(c, wave(x - 0.52 * r, x + 0.52 * r, y + m * r, 0.10 * r, 0.42 * r), 1.4)
    if enz:
        c.circle((x + 0.30 * r, y - 0.50 * r), 0.12 * r, n=20, fill="protein", color=None)
