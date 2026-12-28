"""Helpers shared by the figures of F2, Chapter 16, "Redox and metals". All drawings are in inches."""

import math

import numpy as np

from bhb.figlib import tint

CODE = "F2"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)

IRON, ZINC, COPPER, RUST, BLUE, RED = "#d97757", "#c9ccd2", "#b9683f", "#c8742f", "#b7d5ef", "#e3897c"


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def electron(c, x, y, r=0.045):
    """A small filled dot that stands for one electron."""
    c.circle((x, y), r, color="accent", width=0.6, fill="accent")


def hop(c, p, q, high=0.22, width=1.4):
    """A curved arrow from p to q, over the two; the electron goes this way."""
    pts = []
    for i in range(31):
        t = i / 30
        pts.append((p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t + high * math.sin(math.pi * t)))
    c.path(pts, color="accent", width=width, arrow="->")


def shell(c, x, y, r, electrons, core, label, fill, gap=None):
    """An atom with its outer shell of radius r: the core of radius `core` with its label, and the outer electrons at
    the angles `electrons`. A small open ring at the angle `gap` marks the free place."""
    c.circle((x, y), r, color="muted", width=0.9)
    c.circle((x, y), core, fill=fill, width=0.9)
    c.label((x, y), label, pos="center")
    for a in electrons:
        electron(c, x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a)))
    if gap is not None:
        c.circle((x + r * math.cos(math.radians(gap)), y + r * math.sin(math.radians(gap))), 0.05, color="accent",
                 width=0.9, fill="white")


def ball(c, x, y, r, fill, label=None):
    """A round atom or ion with a label in it."""
    c.circle((x, y), r, fill=fill, width=0.9)
    if label:
        c.label((x, y), label, pos="center")


def haem(c, x, y, s=1.0, tilt=0.42, turn=45.0, iron=0.14, nitrogen=0.08, letters=False):
    """The flat ring of haem round its iron ion with the middle at (x, y): four five-sided units with a nitrogen atom
    each, joined at the corners. `tilt` is 1 for a view from above and less for a view from the side."""
    def at(u, v, a):
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        return x + s * (u * ca - v * sa), y + s * tilt * (u * sa + v * ca)

    units = [turn + 90 * i for i in range(4)]
    for a in units:
        c.path([at(0.7, 0.28, a), at(0.64, 0.64, a), at(0.28, 0.7, a)], width=1.1)
    for a in units:
        c.polygon([at(u, v, a) for u, v in ((0.48, 0), (0.7, 0.28), (1.04, 0.18), (1.04, -0.18), (0.7, -0.28))],
                  fill="#f3cfc6", width=1.1)
    for a in units:
        c.segment((x, y), at(0.48, 0, a), color="muted", width=0.9)
    for a in units:
        p = at(0.48, 0, a)
        c.circle(p, nitrogen, fill="#93b4e4", width=0.8)
        if letters:
            c.text(p, "N")
    c.circle((x, y), iron, fill=IRON, width=1.0)
    if letters:
        c.text((x, y), "Fe")


def oxygen(c, x, y, r=0.12, letters=False):
    """An oxygen molecule bound at its lower atom, whose middle is (x, y); it leans to the right."""
    q = (x + 1.15 * r, y + 1.05 * r)
    for p in (q, (x, y)):
        c.circle(p, r, fill=RED, width=0.9)
        if letters:
            c.text(p, "O")


def beaker(c, x, y, wide, high, full=0.8, fill=BLUE):
    """A beaker of liquid with the middle of its foot at (x, y)."""
    a = wide / 2
    c.polygon([(x - a, y), (x + a, y), (x + a, y + full * high), (x - a, y + full * high)], fill=fill, color=None)
    c.segment((x - a, y + full * high), (x + a, y + full * high), color="water", width=0.8)
    c.path([(x - a - 0.05, y + high), (x - a, y + high - 0.05), (x - a, y), (x + a, y), (x + a, y + high - 0.05),
            (x + a + 0.05, y + high)], width=1.2)


def leaf(c, x, y, s=1.0):
    """A green leaf with its veins; the middle is at (x, y)."""
    edge = [(-0.5, -0.12), (-0.3, 0.12), (0.02, 0.22), (0.32, 0.18), (0.56, 0.06), (0.34, -0.12), (0.04, -0.22),
            (-0.28, -0.22)]
    c.spline([(x + s * a, y + s * b) for a, b in edge], closed=True, fill=tint("plastid", 0.45), width=1.0)
    c.path([(x - 0.72 * s, y - 0.22 * s), (x - 0.5 * s, y - 0.12 * s), (x + 0.5 * s, y + 0.05 * s)], width=1.0)
    for a in (-0.25, 0.0, 0.25):
        b = -0.04 + 0.17 * a
        c.segment((x + s * a, y + s * b), (x + s * (a + 0.12), y + s * (b + 0.14)), width=0.6)
        c.segment((x + s * a, y + s * b), (x + s * (a + 0.14), y + s * (b - 0.09)), width=0.6)


def sun(c, x, y, r=0.16):
    """The sun with short rays."""
    c.circle((x, y), r, fill="#f3c552", width=0.9)
    for a in range(0, 360, 45):
        u, v = math.cos(math.radians(a)), math.sin(math.radians(a))
        c.segment((x + 1.25 * r * u, y + 1.25 * r * v), (x + 1.65 * r * u, y + 1.65 * r * v), color="#d99a2b", width=1.2)


def mouse(c, x, y, s=1.0):
    """A mouse that looks to the left; the middle of its body is at (x, y)."""
    fur = "#c9b8a6"
    c.spline([(x + s * a, y + s * b) for a, b in ((0.36, -0.14), (0.55, -0.16), (0.66, -0.04), (0.8, -0.02))], width=1.1)
    c.spline([(x + s * a, y + s * b) for a, b in
              ((-0.62, -0.1), (-0.42, 0.06), (-0.22, 0.1), (0.08, 0.2), (0.34, 0.1), (0.42, -0.1), (0.3, -0.2),
               (-0.1, -0.21), (-0.42, -0.19))], closed=True, fill=fur, width=1.0)
    c.circle((x - 0.24 * s, y + 0.13 * s), 0.09 * s, fill="#e6cfc4", width=0.9)
    c.circle((x - 0.41 * s, y - 0.02 * s), 0.022 * s, fill="ink")
    for a in (-0.26, 0.2):
        c.segment((x + s * a, y - 0.2 * s), (x + s * (a - 0.06), y - 0.27 * s), width=1.2)


def mitochondrion(c, x, y, s=1.0):
    """A mitochondrion cut open, with its folded inner membrane."""
    def oval(a, b):
        return [(x + s * a * math.cos(t), y + s * b * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 24)[:-1]]

    c.spline(oval(0.4, 0.2), closed=True, fill=tint("energy", 0.6), width=1.0)
    c.spline([(x + s * a, y + s * b) for a, b in
            ((-0.34, 0.0), (-0.24, 0.11), (-0.2, -0.06), (-0.13, -0.06), (-0.11, 0.14), (-0.05, 0.14), (-0.02, -0.07),
             (0.05, -0.07), (0.07, 0.14), (0.13, 0.14), (0.17, -0.05), (0.23, -0.05), (0.26, 0.09), (0.34, 0.0),
             (0.24, -0.12), (0.0, -0.155), (-0.24, -0.12), (-0.34, 0.0))], width=0.8)


def bow(c, p, u, v, q, **kw):
    """A smooth curve from p to q that starts towards u and arrives from v."""
    pts = [tuple((1 - t) ** 3 * p[k] + 3 * t * (1 - t) ** 2 * u[k] + 3 * t * t * (1 - t) * v[k] + t ** 3 * q[k]
                 for k in (0, 1)) for t in np.linspace(0, 1, 31)]
    c.path(pts, **kw)
