"""Helpers shared by the figures of E1, Chapter 14, "New genes and new forms"."""

import math

from bhb.figlib import tint

CODE = "E1"
TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
GREY = tint("ink", 0.7)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def oval(x, y, a, b, turn=0.0, n=28):
    """The points of an ellipse with half axes a and b, turned by `turn` degrees."""
    t = math.radians(turn)
    out = []
    for k in range(n):
        s = 2 * math.pi * k / n
        p, q = a * math.cos(s), b * math.sin(s)
        out.append((x + p * math.cos(t) - q * math.sin(t), y + p * math.sin(t) + q * math.cos(t)))
    return out


def ring(x, y, r, a0, a1, n=40):
    """The points of an arc from the angle a0 to a1, in degrees."""
    return [(x + r * math.cos(math.radians(a0 + (a1 - a0) * k / n)),
             y + r * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]


def lines(c, x, y, words, step=0.17, **kw):
    """Words on several lines, centred, the first line at height y."""
    for k, one in enumerate(words):
        c.text((x, y - step * k), "\\strut " + one, pos="center", **kw)


def dna(c, x0, x1, y, color="ink", width=1.4, **kw):
    c.path([(x0, y), (x1, y)], color=color, width=width, **kw)


def gene(c, x0, x1, y, h=0.13, fill="accent", color="ink", width=0.8):
    """A gene as a box on the line of the DNA."""
    c.polygon([(x0, y - h), (x1, y - h), (x1, y + h), (x0, y + h)], fill=fill, color=color, width=width)


def switch(c, x, y, on=True, r=0.09):
    """A switch as a disc on the line: filled when it is on, white when it is off."""
    c.circle((x, y), r, fill="ink" if on else "white", color="ink", width=1.0)


def cross(c, x, y, s=0.08, color="ink", width=1.3):
    c.segment((x - s, y - s), (x + s, y + s), color=color, width=width)
    c.segment((x - s, y + s), (x + s, y - s), color=color, width=width)


def stickleback(c, x, y, s=1.0, belly=True, plates=False, width=0.9, body=None, mark="accent"):
    """A three-spined stickleback from the side with its head to the left, s long; (x, y) is the tip of its snout."""
    def at(pts):
        return [(x + s * a, y + s * b) for a, b in pts]
    fill = body or tint("ink", 0.88)
    fin = tint("ink", 0.94)
    for a, h in ((0.30, 0.105), (0.415, 0.10), (0.565, 0.055)):
        top = 0.118 if a < 0.5 else 0.10
        c.polygon(at([(a - 0.014, top - 0.02), (a + 0.05, top + h), (a + 0.022, top - 0.02)]), fill="ink", color="ink",
                  width=width * 0.5)
        c.polygon(at([(a + 0.022, top - 0.01), (a + 0.047, top + 0.8 * h), (a + 0.07, top - 0.015)]), fill=fin,
                  color="ink", width=width * 0.45)
    c.spline(at([(0.60, 0.085), (0.645, 0.185), (0.72, 0.135), (0.80, 0.055), (0.835, 0.025), (0.70, 0.02)]),
             closed=True, fill=fin, color="ink", width=width * 0.7)
    c.spline(at([(0.62, -0.075), (0.66, -0.15), (0.73, -0.11), (0.80, -0.055), (0.835, -0.02), (0.70, 0.0)]),
             closed=True, fill=fin, color="ink", width=width * 0.7)
    c.polygon(at([(0.87, 0.018), (0.915, 0.06), (0.99, 0.105), (0.972, 0.0), (0.99, -0.105), (0.915, -0.06),
                  (0.87, -0.018)]), fill=fin, color="ink", width=width * 0.7)
    for b in (-0.055, -0.02, 0.02, 0.055):
        c.segment(at([(0.89, 0.4 * b)])[0], at([(0.965, 1.25 * b)])[0], color="ink", width=width * 0.35)
    if belly:
        c.polygon(at([(0.385, -0.095), (0.525, -0.245), (0.425, -0.09)]), fill=mark, color=mark, width=width * 0.8)
    out = [(0.0, 0.0), (0.04, 0.035), (0.11, 0.075), (0.2, 0.105), (0.32, 0.122), (0.45, 0.12), (0.58, 0.098),
           (0.7, 0.062), (0.8, 0.03), (0.88, 0.018), (0.88, -0.018), (0.8, -0.025), (0.7, -0.05), (0.58, -0.085),
           (0.45, -0.108), (0.32, -0.112), (0.2, -0.095), (0.1, -0.062), (0.03, -0.028)]
    c.spline(at(out), closed=True, fill=fill, color="ink", width=width)
    if belly:
        c.path(at([(0.345, -0.095), (0.36, -0.03), (0.40, -0.085), (0.45, -0.09)]), color=mark, width=width * 1.2)
    if plates:
        for k in range(17):
            a = 0.29 + 0.034 * k
            hi, lo = 0.084 - 0.11 * max(0.0, a - 0.38), -0.07 + 0.09 * max(0.0, a - 0.38)
            c.path(at([(a, hi), (a + 0.012, 0.5 * (hi + lo)), (a, lo)]), color="ink", width=width * 0.5)
    c.path(at([(0.19, 0.085), (0.222, 0.04), (0.226, -0.01), (0.205, -0.055), (0.16, -0.072)]), color="ink",
           width=width * 0.8)
    c.path(at([(0.0, 0.0), (0.035, -0.006), (0.055, -0.018)]), color="ink", width=width * 0.7)
    c.spline(at([(0.25, 0.0), (0.33, 0.045), (0.355, 0.0), (0.33, -0.045)]), closed=True, fill=fin, color="ink",
             width=width * 0.6)
    ex, ey = at([(0.105, 0.028)])[0]
    c.circle((ex, ey), 0.027 * s, fill="white", color="ink", width=width * 0.6)
    c.circle((ex, ey), 0.014 * s, fill="ink", color=None)


def cup(c, x, y, r, gap, cells=None, wall=None, thick=0.16):
    """An eye as a round chamber that is open at the top: `gap` is half of the opening as an angle in degrees. The
    layer of light-sensitive cells is drawn in colour on a dark layer."""
    a0, a1 = 90 + gap, 450 - gap
    outer, mid, inner = ring(x, y, r, a0, a1), ring(x, y, r * (1 - 0.5 * thick), a0, a1), ring(x, y, r * (1 - 1.5 * thick), a0, a1)
    c.polygon(outer + mid[::-1], fill=wall or tint("ink", 0.25), color="ink", width=0.6)
    c.polygon(mid + inner[::-1], fill=cells or "accent", color="ink", width=0.6)
