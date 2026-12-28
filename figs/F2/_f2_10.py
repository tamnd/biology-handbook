"""Helpers shared by the figures of F2, Chapter 10, "Heat". All drawings are in inches."""

import math

import numpy as np

from bhb.figlib import tint

CODE = "F2"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)

NUT, CORK, SKIN = "#c89a63", "#d9b98c", "#efd2b4"


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def level(c, x0, x1, y, color="ink", width=1.1, dash="solid"):
    """A horizontal energy level line from x0 to x1 at height y."""
    c.path([(x0, y), (x1, y)], color=color, width=width, dash=dash)


def heat_wave(c, p, q, color="energy", width=1.1, n=3, amp=0.045):
    """A wavy arrow for heat that flows from p to q."""
    p, q = np.array(p, float), np.array(q, float)
    length = np.hypot(*(q - p))
    u = (q - p) / length
    v, end = np.array([-u[1], u[0]]), length - 0.13
    c.path([p + u * end * t + v * amp * math.sin(n * math.tau * t) for t in np.linspace(0, 1, 60)] + [q],
           color=color, width=width, arrow="->")


def stairs_down(x0, x1, y0, y1, n):
    """The points of n steps down from (x0, y0) to (x1, y1)."""
    pts, dx, dy = [(x0, y0)], (x1 - x0) / n, (y1 - y0) / n
    for i in range(n):
        pts += [(x0 + i * dx, y0 + (i + 1) * dy), (x0 + (i + 1) * dx, y0 + (i + 1) * dy)]
    return pts


def flame(c, x, y, high=0.4):
    """A flame with its foot at (x, y)."""
    def drop(h):
        t = np.linspace(0, 1, 30)
        wide = 0.62 * h * np.sqrt(t) * (1 - t) ** 1.1
        lean = 0.05 * h * np.sin(t * 3.1)
        side = lambda s: [(x + s * a + b, y + h * d) for a, b, d in zip(wide, lean, t)]
        return side(-1) + side(1)[::-1][1:-1]
    c.polygon(drop(high), fill=tint("energy", 0.45), color="energy", width=0.9)
    c.polygon(drop(high * 0.55), fill=tint("energy", 0.85), color=None)


def thermometer(c, x, y, high, r=0.045, warm=0.5, marks=0):
    """A thermometer with its bulb at (x, y) and its top at y + high; the red thread fills the share `warm`."""
    c.rounded_rect(x - 0.55 * r, y, x + 0.55 * r, y + high, 0.5 * r, fill="white", color="ink", width=0.8)
    c.circle((x, y), r, fill="energy", color="ink", width=0.8)
    c.segment((x, y), (x, y + warm * high), color="energy", width=1.4)
    for i in range(marks):
        yy = y + high * (0.5 + 0.42 * i / max(marks - 1, 1))
        c.segment((x + 0.55 * r, yy), (x + 0.55 * r + 0.05, yy), width=0.7)


def cup(c, x, y, wide, high, full=0.72, wall=0.07):
    """An insulated cup with water, cut open: the middle of its foot is (x, y), `wide` is the width at the top."""
    a, b = wide / 2, 0.8 * wide / 2
    half = lambda t: b + (a - b) * t           # the half width at the share t of the height
    c.polygon([(x - a, y + high), (x - b, y), (x + b, y), (x + a, y + high), (x + a - wall, y + high),
               (x + half(wall / high) - wall, y + wall), (x - half(wall / high) + wall, y + wall),
               (x - a + wall, y + high)], fill=tint("ink", 0.85), width=0.9)
    m = 0.012
    c.polygon([(x - half(full) + wall + m, y + full * high), (x - half(wall / high) + wall + m, y + wall + m),
               (x + half(wall / high) - wall - m, y + wall + m), (x + half(full) - wall - m, y + full * high)],
              fill=tint("water", 0.6), color=None)
    c.segment((x - half(full) + wall + m, y + full * high), (x + half(full) - wall - m, y + full * high),
              color="water", width=0.9)


def peanut(c, x, y, long=0.3):
    """A peanut that lies on its side, with its middle at (x, y)."""
    t = np.linspace(0, 2 * math.pi, 61)[:-1]
    r = 0.25 + 0.045 * np.cos(2 * t) * 2
    c.polygon([(x + long * 0.5 * math.cos(a), y + long * b * math.sin(a)) for a, b in zip(t, r)], fill=NUT, width=0.8)


def can(c, x, y, wide, high, full=0.6):
    """A drinks can with water, cut open, with the middle of its foot at (x, y)."""
    a, k = wide / 2, 0.14 * wide
    c.polygon([(x - a, y + k), (x - a + k, y), (x + a - k, y), (x + a, y + k), (x + a, y + high - k),
               (x + a - k, y + high), (x - a + k, y + high), (x - a, y + high - k)], fill="white", width=1.0)
    m = 0.02
    c.polygon([(x - a + m, y + k), (x - a + k, y + m), (x + a - k, y + m), (x + a - m, y + k),
               (x + a - m, y + full * high), (x - a + m, y + full * high)], fill=tint("water", 0.6), color=None)
    c.segment((x - a + m, y + full * high), (x + a - m, y + full * high), color="water", width=0.9)
