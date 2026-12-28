"""Helpers shared by the figures of F1, Chapter 15, "Size and pace"."""

import math

from bhb.figlib import tint

CODE = "F1"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def logpos(value: float, lo: float, hi: float, p0: float, p1: float) -> float:
    """The position on a logarithmic axis for a value, with lo at p0 and hi at p1."""
    f = (math.log10(value) - math.log10(lo)) / (math.log10(hi) - math.log10(lo))
    return p0 + f * (p1 - p0)


def mouse(c, x, y, s=0.8):
    """A mouse that looks right and stands on (x, y); s is the length of its body in inches."""
    def put(pts):
        return [(x + s * a, y + s * b) for a, b in pts]

    c.spline(put([(-0.44, 0.14), (-0.6, 0.05), (-0.78, 0.1), (-0.95, 0.04)]), color="ink", width=0.9)
    for a in (-0.22, 0.2):
        c.path(put([(a, 0.1), (a - 0.03, 0.01), (a + 0.08, 0.01)]), color="ink", width=1.0)
    c.spline(put([(-0.46, 0.14), (-0.42, 0.34), (-0.18, 0.47), (0.12, 0.42), (0.34, 0.33), (0.54, 0.18), (0.44, 0.1),
                  (0.2, 0.07), (-0.2, 0.05)]), closed=True, color="ink", width=1.0, fill="light")
    c.circle((x + 0.17 * s, y + 0.44 * s), 0.1 * s, color="ink", width=0.9, fill="white")
    c.point((x + 0.36 * s, y + 0.24 * s), color="ink", r=1.2)


def elephant(c, x, y, s=1.0):
    """An elephant that looks right and stands on (x, y); s is its height in inches."""
    def put(pts):
        return [(x + s * a, y + s * b) for a, b in pts]

    c.spline(put([(-0.68, 0.72), (-0.79, 0.55), (-0.76, 0.32)]), color="ink", width=1.0)
    for a in (-0.4, 0.34, -0.62, 0.12):
        c.rounded_rect(x + a * s, y, x + (a + 0.18) * s, y + 0.5 * s, 0.03, color="ink", width=1.0, fill="light")
    c.spline(put([(-0.7, 0.62), (-0.6, 0.84), (-0.25, 0.97), (0.12, 0.95), (0.4, 0.97), (0.62, 0.98), (0.78, 0.84),
                  (0.84, 0.6), (0.87, 0.34), (0.95, 0.12), (0.86, 0.07), (0.76, 0.28), (0.7, 0.48), (0.54, 0.45),
                  (0.3, 0.37), (-0.1, 0.33), (-0.5, 0.36)]), closed=True, color="ink", width=1.0, fill="light")
    c.spline(put([(0.36, 0.88), (0.54, 0.84), (0.56, 0.64), (0.42, 0.44), (0.24, 0.58), (0.22, 0.8)]), closed=True,
             color="ink", width=0.9, fill=tint("ink", 0.85))
    c.point((x + 0.68 * s, y + 0.76 * s), color="ink", r=1.4)
    c.spline(put([(0.72, 0.54), (0.85, 0.44), (0.99, 0.47)]), color="ink", width=1.3)


def heart(c, cx, cy, s=1.0):
    """A small heart, 0.6 s wide."""
    pts = []
    for i in range(48):
        t = 2 * math.pi * i / 48
        pts.append((cx + 0.3 * s * math.sin(t) ** 3,
                    cy + 0.3 * s / 16 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))))
    c.path(pts, color="ink", width=1.0, closed=True, fill=tint("ink", 0.85))


def trace(c, x0, x1, y, beats, h=0.16):
    """A pulse trace between x0 and x1 with the given number of beats, each a spike of height h."""
    step = (x1 - x0) / beats
    pts = [(x0, y)]
    for i in range(beats):
        at = x0 + (i + 0.5) * step
        half = min(0.05, 0.3 * step)
        pts += [(at - half, y), (at, y + h), (at + half, y)]
    c.path(pts + [(x1, y)], color="ink", width=0.8)


def log_axes(c, px, py, xs, ys, xname, yname):
    """Two logarithmic axes in inches: px and py turn a value into a place, xs and ys are the powers of ten."""
    x0, y0, x1, y1 = px(10.0 ** xs[0]), py(10.0 ** ys[0]), px(10.0 ** xs[-1]), py(10.0 ** ys[-1])
    c.segment((x0, y0), (x1 + 0.12, y0), color="ink", width=1.0, arrow="->")
    c.segment((x0, y0), (x0, y1 + 0.12), color="ink", width=1.0, arrow="->")
    for p in xs:
        c.tick((px(10.0 ** p), y0), (0, -1), length=3.5)
        c.label((px(10.0 ** p), y0 - 0.16), rf"10^{{{p}}}", pos="center", size="footnotesize", color="mutedtext", tick=True)
    for p in ys:
        c.tick((x0, py(10.0 ** p)), (-1, 0), length=3.5)
        c.label((x0 - 0.08, py(10.0 ** p)), rf"10^{{{p}}}", pos="left", size="footnotesize", color="mutedtext", tick=True,
                gap=0)
    c.text(((x0 + x1) / 2, y0 - 0.38), "\\strut " + xname, pos="center", size="footnotesize", color="mutedtext")
    c.text((x0 - 0.3, y1 + 0.27), "\\strut " + yname, pos="right", size="footnotesize", color="mutedtext", gap=0)
