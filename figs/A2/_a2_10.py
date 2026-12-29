"""Helpers shared by the figures of A2, Chapter 10, "Heart and vessels". One unit of a drawing is one inch on the page.

Dark red is blood with less oxygen and light red is blood with more, in every figure of the chapter."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

DARK = tint("energy", 0.18)         # blood with less oxygen
BRIGHT = tint("series5", 0.42)      # blood with more oxygen
MEAT = tint("rna", 0.66)            # the muscle of the heart
WALL = tint("membrane", 0.70)       # the wall of a vessel
PLASMA = tint("rna", 0.86)
PALE = tint("muted", 0.82)
SKIN = tint("membrane", 0.90)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def line(c, *pts, color="ink", width=1.3, **kw):
    c.spline(list(pts), color=color, width=width, cap="round", **kw)


def lead(c, *pts):
    """A thin line from a label to its part."""
    c.path(list(pts), color="ink", width=0.6)


def badge(c, x, y, k, r=0.085):
    """A number in a white disc."""
    c.circle((x, y), r, fill="white", color="ink", width=0.8, n=40)
    c.text((x, y), str(k))


def oval(x, y, a, b=0.0, angle=0.0, n=48):
    return sh.place(sh.blob(a, b or a, rough=0, n=n), (x, y), angle)


def closed(pts, n=10):
    return sh.spline(pts, n, closed=True)


class At:
    """A place for a drawing in its own units: the point (0, 0) at (x, y), s inches for one unit."""

    def __init__(self, c, x, y, s=1.0):
        self.c, self.x, self.y, self.s = c, x, y, s

    def __call__(self, pts):
        return np.asarray(pts, float) * self.s + np.array([self.x, self.y])

    def fill(self, pts, fill, color="ink", width=0.9, smooth=True):
        p = self(closed(pts) if smooth else pts)
        self.c.polygon(p, fill=fill, color=color, width=width)

    def line(self, *pts, color="ink", width=1.3):
        line(self.c, *self(pts), color=color, width=width)

    def pipe(self, pts, wide, fill, rim=0.035, ends=True):
        """A great vessel along the points, with its wall. The two ends are open."""
        p = sh.spline(pts, 14)
        nr = sh.normals(p) * wide / 2
        nq = sh.normals(p) * (wide / 2 + rim)
        self.c.polygon(self(np.vstack([p + nq, (p - nq)[::-1]])), fill=WALL, color=None)
        self.c.polygon(self(np.vstack([p + nr, (p - nr)[::-1]])), fill=fill, color=None)
        for q in (p + nq, p - nq):
            self.c.path(self(q), color="ink", width=0.8)

    def arrow(self, *pts, color="white", width=1.8):
        p = self(sh.spline(pts, 12) if len(pts) > 2 else pts)
        self.c.path(p, color=color, width=width, arrow="->")


# --- red cells --------------------------------------------------------------------------------------------------------
def disc(c, x, y, r, tilt=0.86, angle=0.0, fill=BRIGHT):
    c.polygon(oval(x, y, r, r * tilt, angle), fill=fill, color="energy", width=0.8)
    c.polygon(oval(x, y, r * 0.42, r * 0.42 * tilt, angle), fill=tint("energy", 0.80), color=None)


# --- the heart, cut open from the front. The box is about 3.0 wide and 3.3 high. ----------------------------------------
OUTER = [(0.66, 1.00), (0.38, 1.26), (0.30, 1.66), (0.42, 2.04), (0.75, 2.16), (1.10, 2.00), (1.45, 1.94), (1.80, 2.14), (2.25, 2.24), (2.58, 2.06), (2.68, 1.74),
         (2.74, 1.30), (2.68, 0.82), (2.48, 0.42), (2.22, 0.20), (1.92, 0.22), (1.50, 0.40), (1.05, 0.68)]
R_ATRIUM = [(0.50, 1.32), (0.38, 1.62), (0.48, 1.96), (0.74, 2.07), (0.98, 1.92), (1.06, 1.64), (1.02, 1.42), (0.86, 1.34), (0.68, 1.26)]
R_VENTRICLE = [(0.80, 1.18), (0.80, 1.05), (1.10, 0.80), (1.50, 0.535), (1.80, 0.40), (1.80, 0.62), (1.66, 0.98), (1.56, 1.34), (1.53, 1.70), (1.36, 1.82), (1.20, 1.66), (1.14, 1.36), (1.00, 1.24)]
L_ATRIUM = [(1.94, 1.76), (1.86, 1.94), (2.02, 2.08), (2.28, 2.13), (2.50, 2.00), (2.55, 1.78), (2.44, 1.65), (2.14, 1.63)]
L_VENTRICLE = [(1.98, 1.44), (1.88, 1.60), (1.74, 1.60), (1.74, 1.30), (1.86, 0.94), (2.03, 0.64), (2.18, 0.50), (2.32, 0.62), (2.43, 0.94), (2.46, 1.28), (2.40, 1.46), (2.18, 1.50)]
ROOT = [(1.81, 1.56), (1.72, 1.86), (1.44, 2.20), (1.30, 2.54), (1.42, 2.88), (1.78, 3.02)]
ARCH = [(1.44, 2.20), (1.30, 2.54), (1.42, 2.88), (1.78, 3.02), (2.12, 2.88), (2.24, 2.54), (2.24, 2.00)]
TRUNK = [(1.36, 1.70), (1.42, 1.98), (1.66, 2.28), (2.04, 2.47), (2.72, 2.52)]


def heart(c, x, y, s=1.0):
    """The heart in section. Gives back its place."""
    a = At(c, x, y, s)
    a.pipe(ARCH, 0.25, BRIGHT)
    a.pipe([(1.80, 2.36), (1.40, 2.44), (0.98, 2.40)], 0.17, DARK, 0.03)
    a.pipe([(2.40, 1.98), (2.70, 2.10), (3.00, 2.12)], 0.14, BRIGHT, 0.03)
    a.pipe([(2.40, 1.80), (2.72, 1.82), (3.00, 1.78)], 0.14, BRIGHT, 0.03)
    a.fill(OUTER, MEAT, width=1.1)
    a.pipe([(0.66, 0.62), (0.64, 1.36)], 0.22, DARK)
    a.pipe([(0.70, 1.96), (0.71, 2.40), (0.73, 2.84)], 0.22, DARK)
    a.fill(R_ATRIUM, DARK, width=0.8)
    a.fill(L_ATRIUM, BRIGHT, width=0.8)
    a.fill(L_VENTRICLE, BRIGHT, width=0.8)
    a.fill(R_VENTRICLE, DARK, width=0.8)
    # the ways through the valves
    for q, f in (([(0.80, 1.44), (0.98, 1.50), (1.04, 1.14), (0.84, 1.06)], DARK), ([(2.10, 1.72), (2.36, 1.72), (2.34, 1.38), (2.10, 1.38)], BRIGHT),
                 ([(0.56, 1.44), (0.74, 1.44), (0.74, 1.20), (0.55, 1.20)], DARK), ([(0.60, 1.96), (0.80, 1.96), (0.81, 2.14), (0.60, 2.14)], DARK)):
        a.fill(q, f, color=None, smooth=False)
    a.pipe(ROOT, 0.25, BRIGHT)
    a.pipe(TRUNK, 0.24, DARK)
    for q in ([(0.79, 1.36), (0.84, 1.24), (0.90, 1.14)], [(1.03, 1.38), (1.03, 1.26), (0.98, 1.16)], [(2.10, 1.60), (2.12, 1.46), (2.18, 1.36)], [(2.36, 1.60), (2.35, 1.46), (2.30, 1.36)]):
        a.line(*q, width=1.6)
    for q in ([(1.24, 1.76), (1.32, 1.88), (1.37, 1.86)], [(1.49, 1.74), (1.45, 1.86), (1.38, 1.86)], [(1.66, 1.62), (1.70, 1.74), (1.76, 1.74)], [(1.92, 1.66), (1.84, 1.76), (1.77, 1.74)]):
        a.line(*q, width=1.6)
    return a


# --- the left half in one beat ----------------------------------------------------------------------------------------
def left_half(c, x, y, full=1.0, atrium=1.0, inlet=True, outlet=False):
    """The left half of the heart as a simple section: the atrium above right, the ventricle below, the aorta above left. full is the size of the room of the ventricle."""
    a = At(c, x, y)
    outer = [(-0.40, 0.98), (-0.44, 0.60), (-0.30, 0.20), (0.0, 0.0), (0.30, 0.18), (0.45, 0.60), (0.42, 0.98)]
    r = 0.30 * full
    room = [(-0.29, 0.99), (-r, 0.66), (-r * 0.72, 0.36), (0.0, 0.16 + 0.10 * (1 - full)), (r * 0.72, 0.36), (r, 0.66), (0.29, 0.99)]
    top = np.array([(0.42, 0.98), (-0.40, 0.98)])
    a.c.polygon(a(np.vstack([sh.spline(outer, 10), top])), fill=MEAT, color=None)
    # the aorta and the atrium above
    k = 1 - atrium
    at = [(0.04, 1.00), (0.02 + 0.07 * k, 1.20 - 0.05 * k), (0.08 + 0.05 * k, 1.44 - 0.20 * k), (0.25 - 0.04 * k, 1.50 - 0.20 * k), (0.43 - 0.13 * k, 1.42 - 0.18 * k), (0.48 - 0.13 * k, 1.20 - 0.05 * k), (0.37, 1.00)]
    a.pipe([(-0.20, 0.98), (-0.21, 1.25), (-0.27, 1.56)], 0.20, BRIGHT, 0.035)
    p = sh.spline(at, 10)
    a.c.polygon(a(sh.offset(np.vstack([p, p[:1]]), 0.0)), fill=BRIGHT, color=None)
    a.c.polygon(a(sh.spline(room, 10)), fill=BRIGHT, color=None)
    a.fill([(0.05, 0.93), (0.25, 0.93), (0.25, 0.99), (0.34, 0.99), (0.34, 1.05), (0.07, 1.05)], BRIGHT, color=None, smooth=False)
    a.c.path(a(sh.spline(outer, 10)), color="ink", width=1.0)
    a.c.path(a(sh.spline(room, 10)), color="ink", width=0.8)
    a.c.path(a(p), color="ink", width=1.9 if atrium < 1 else 1.3)
    # the floor of the valves: closed muscle between and beside the doors
    for u, v in ((-0.43, -0.30), (-0.10, 0.04), (0.34, 0.44)):
        a.c.path(a([(u, 0.99), (v, 0.99)]), color="ink", width=2.4)
    if inlet:
        for q in ([(0.05, 0.99), (0.07, 0.86), (0.11, 0.76)], [(0.33, 0.99), (0.31, 0.86), (0.27, 0.76)]):
            a.line(*q, color="ink", width=1.7)
    else:
        a.line((0.05, 0.99), (0.12, 0.95), (0.19, 0.93), width=1.7)
        a.line((0.33, 0.99), (0.26, 0.95), (0.19, 0.93), width=1.7)
    if outlet:
        for q in ([(-0.29, 0.99), (-0.295, 1.14)], [(-0.11, 0.99), (-0.115, 1.14)]):
            a.line(*q, color="ink", width=1.7)
    else:
        a.line((-0.29, 0.99), (-0.25, 1.06), (-0.20, 1.07), width=1.7)
        a.line((-0.11, 0.99), (-0.15, 1.06), (-0.20, 1.07), width=1.7)
    return a


# --- the plain outline of the muscle of the heart, and its four rooms ----------------------------------------------------
PLAIN = [(-0.52, 1.00), (-0.56, 1.28), (-0.36, 1.46), (-0.06, 1.40), (0.10, 1.38), (0.34, 1.46), (0.54, 1.30), (0.52, 1.00), (0.54, 0.62), (0.42, 0.24), (0.22, 0.04), (0.00, 0.10), (-0.32, 0.38), (-0.52, 0.70)]
ROOMS = [[(-0.42, 1.08), (-0.44, 1.26), (-0.32, 1.35), (-0.12, 1.29), (-0.10, 1.10), (-0.26, 1.04)], [(0.10, 1.10), (0.11, 1.27), (0.32, 1.35), (0.43, 1.24), (0.42, 1.08), (0.26, 1.04)],
         [(-0.42, 0.90), (-0.40, 0.70), (-0.20, 0.44), (0.04, 0.24), (0.08, 0.32), (0.00, 0.60), (-0.05, 0.88), (-0.24, 0.92)], [(0.12, 0.88), (0.12, 0.62), (0.18, 0.36), (0.26, 0.24), (0.34, 0.36), (0.40, 0.62), (0.38, 0.88), (0.25, 0.92)]]


def log_axis(v, lo, hi, y0, y1):
    return y0 + (math.log10(v) - math.log10(lo)) * (y1 - y0) / (math.log10(hi) - math.log10(lo))
