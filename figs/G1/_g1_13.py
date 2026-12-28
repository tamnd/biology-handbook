"""Helpers shared by the figures of G1, Chapter 13, "Outside Mendel's rules"."""

import math

import numpy as np

from _g1_01 import tag, w  # noqa: F401
from bhb.figlib import tint

CODE = "G1"

# organelle colours: mitochondria in the energy red, chloroplasts and leaves in the plastid green
MITO = "energy"
MITO_PALE = tint("energy", 0.72)
LEAF = "plastid"
LEAF_PALE = "white"
CHROM = "dna"


def cross_mark(c, x, y, s=0.2, color="ink"):
    """A cross, the mark that two things do not match."""
    c.segment((x - s, y - s), (x + s, y + s), color=color, width=1.4)
    c.segment((x - s, y + s), (x + s, y - s), color=color, width=1.4)


def tick_mark(c, x, y, s=0.2, color="ink"):
    """A tick, the mark that two things match."""
    c.segment((x - s, y), (x - 0.2 * s, y - 0.7 * s), color=color, width=1.4)
    c.segment((x - 0.2 * s, y - 0.7 * s), (x + s, y + 0.9 * s), color=color, width=1.4)


def snail(c, x, y, s=1.0, left=False, fill="white", outline="ink"):
    """A pond snail with its shell held point up and its mouth toward the reader, centred at (x, y), about 2 s high. A
    right-coiling shell (left=False) opens on the right and its turns rise to the right; a left-coiling shell
    (left=True) is the mirror image."""
    sgn = -1.0 if left else 1.0

    def oval(ox, oy, rx, ry, tilt):
        a, t = np.radians(np.arange(0, 360, 20)), math.radians(tilt)
        px, py = rx * np.cos(a), ry * np.sin(a)
        return [(x + sgn * s * (ox + u * math.cos(t) - v * math.sin(t)), y + s * (oy + u * math.sin(t) + v * math.cos(t)))
                for u, v in zip(px, py)]

    # the foot and the head, under the mouth of the shell
    c.spline([(x + sgn * s * u, y + s * v) for u, v in ((-0.35, -0.98), (0.1, -0.78), (0.6, -0.72), (0.98, -0.66),
                                                        (1.08, -0.84), (0.9, -0.98), (0.3, -1.02))],
             color=outline, width=0.9, closed=True, fill=tint("ink", 0.72))
    c.segment((x + sgn * s * 0.95, y - 0.68 * s), (x + sgn * s * 1.12, y - 0.4 * s), color=outline, width=0.9)
    for ox, oy, rx, ry in ((0.0, 0.86, 0.12, 0.14), (0.0, 0.64, 0.22, 0.18), (0.0, 0.34, 0.36, 0.26),
                           (0.0, -0.2, 0.6, 0.52)):
        c.spline(oval(ox, oy, rx, ry, 14), color=outline, width=1.0, closed=True, fill=fill)
    c.spline(oval(0.24, -0.36, 0.23, 0.36, -14), color=outline, width=1.0, closed=True, fill=tint("ink", 0.45))


def organelles(c, x, y, r, colour, n=9, seed=0, inner=0.0, size=0.12):
    """n small oval organelles of the given colour, spread inside the circle of radius r about (x, y) and outside the
    circle of radius inner r, in a steady spiral so the picture does not change from run to run. size is their half
    length in units of r."""
    for k in range(n):
        a = seed + k * 2.399963
        rad = r * math.sqrt(inner ** 2 + (0.76 ** 2 - inner ** 2) * (k + 0.5) / n)
        ox, oy = x + rad * math.cos(a), y + rad * math.sin(a)
        pts = [(ox + size * r * math.cos(math.radians(t)), oy + 0.58 * size * r * math.sin(math.radians(t)))
               for t in range(0, 360, 45)]
        c.spline(pts, color="ink", width=0.7, closed=True, fill=colour)


def egg(c, x, y, r, colour, n=11, fill="white", outline="ink"):
    """A large egg cell at (x, y), a round cell full of organelles of the given colour round a small pale nucleus."""
    c.circle((x, y), r, color=outline, width=1.2, fill=fill)
    organelles(c, x, y, r, colour, n=n, inner=0.42)
    c.circle((x, y), 0.24 * r, color="muted", width=0.9, fill="white")


def sperm(c, x, y, s, colour, left=False, outline="ink"):
    """A small sperm at (x, y), a little head with a long tail and only a few organelles of the given colour. The
    tail trails to the left, or to the right when left=True."""
    sgn = -1.0 if left else 1.0
    c.spline([(x - sgn * 0.3 * s, y), (x - sgn * 0.9 * s, y + 0.18 * s), (x - sgn * 1.4 * s, y - 0.18 * s),
              (x - sgn * 1.9 * s, y + 0.12 * s)], color=outline, width=0.8)
    c.circle((x, y), 0.3 * s, color=outline, width=1.1, fill="white")
    organelles(c, x, y, 0.3 * s, colour, n=3, seed=0.5, size=0.26)


def leafy_branch(c, x, y, colour, h=1.6):
    """A short upright branch rooted at (x, y), with a few leaves of the given colour."""
    c.segment((x, y), (x, y + h), color="muted", width=1.6)
    for frac, sgn in ((0.35, -1), (0.55, 1), (0.78, -1)):
        ly = y + h * frac
        lx = x + sgn * 0.42
        pts = [(x, ly), (x + sgn * 0.22, ly + 0.2), (lx, ly + 0.12), (x + sgn * 0.22, ly - 0.08), (x, ly)]
        c.spline(pts, color="ink", width=0.8, closed=True, fill=colour)


def seedlings(c, x, y, colour, dying=False, outline="ink"):
    """A small pot of seedlings at (x, y). Living seedlings stand up; dying ones droop and are pale."""
    c.polygon([(x - 0.5, y), (x + 0.5, y), (x + 0.4, y - 0.5), (x - 0.4, y - 0.5)],
              fill="light", color=outline, width=1.0)
    for sx in (-0.26, 0.0, 0.26):
        top = (x + sx + (0.18 if dying else 0.0), y + (0.4 if dying else 0.7))
        c.spline([(x + sx, y), (x + sx + (0.1 if dying else 0.02), y + 0.3), top],
                 color="muted" if dying else "ink", width=1.1)
        for sgn in (-1, 1):
            lx = top[0] + sgn * 0.16
            c.spline([top, (top[0] + sgn * 0.08, top[1] + 0.04), (lx, top[1] - 0.02), (top[0], top[1] - 0.06), top],
                     color="ink", width=0.7, closed=True, fill=colour)


def chrom(c, x, y, colour=CHROM, length=0.5, horizontal=False):
    """A single rod chromosome, a short capsule centred at (x, y)."""
    if horizontal:
        c.rounded_rect(x - length / 2, y - 0.09, x + length / 2, y + 0.09, 0.08, color=colour, width=1.0,
                       fill=tint(colour, 0.55))
    else:
        c.rounded_rect(x - 0.09, y - length / 2, x + 0.09, y + length / 2, 0.08, color=colour, width=1.0,
                       fill=tint(colour, 0.55))


def embryo(c, x, y, r, sets, outline="ink"):
    """A round embryo at (x, y). `sets` is a list of (colour, label-letter) pairs, one per set of chromosomes drawn
    inside: a maternal set and a paternal set sit side by side."""
    c.circle((x, y), r, color=outline, width=1.2, fill="white")
    span = 0.42 * r
    for k, (colour, _) in enumerate(sets):
        cx = x + (2 * k - 1) * span
        d = max(0.12 * r, 0.115)
        chrom(c, cx - d, y + 0.05 * r, colour=colour, length=0.7 * r)
        chrom(c, cx + d, y - 0.05 * r, colour=colour, length=0.55 * r)
