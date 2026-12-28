"""Helpers shared by the figures of F2, Chapter 11, "Direction". All drawings are in inches."""

import math

import numpy as np

from bhb.figlib import tint

CODE = "F2"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)

DYE, CLOUD, PALE, EVEN = "#5f3a8a", "#9c80ba", "#c6b4d8", "#d8cce4"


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


def glass(c, x, y, wide, high, water=tint("water", 0.8), full=0.82):
    """A glass of water with the middle of its foot at (x, y); `wide` is the width at the top."""
    a, b = wide / 2, 0.8 * wide / 2
    at = b + (a - b) * full
    c.polygon([(x - at, y + full * high), (x - b, y), (x + b, y), (x + at, y + full * high)], fill=water, color=None)
    c.segment((x - at, y + full * high), (x + at, y + full * high), color="water", width=0.9)


def rim(c, x, y, wide, high):
    """The walls of the glass, drawn after what is in it."""
    a, b = wide / 2, 0.8 * wide / 2
    c.path([(x - a, y + high), (x - b, y), (x + b, y), (x + a, y + high)], width=1.3)


def split_box(c, x, y, wide, high, left, right, r=0.045, numbers=False):
    """A box with its middle at (x, y), split by a dashed line, with some particles in each half."""
    a, b = wide / 2, high / 2
    c.polygon([(x - a, y - b), (x + a, y - b), (x + a, y + b), (x - a, y + b)], fill=tint("water", 0.88), width=1.0)
    c.path([(x, y - b), (x, y + b)], color="muted", width=0.8, dash="dashed")
    spots = {0: [], 1: [(0, 0)], 2: [(-0.4, 0.3), (0.4, -0.3)], 3: [(-0.45, 0.4), (0.45, 0.4), (0, -0.4)],
             4: [(-0.45, 0.45), (0.45, 0.45), (-0.45, -0.45), (0.45, -0.45)]}
    count = 0
    for s, n in ((-1, left), (1, right)):
        for p, q in spots[n]:
            count += 1
            at = (x + s * a / 2 + p * a / 2, y + q * b)
            c.circle(at, r, fill="white" if numbers else tint("ink", 0.2), color="ink" if numbers else None, width=0.8)
            if numbers:
                c.text(at, str(count))
