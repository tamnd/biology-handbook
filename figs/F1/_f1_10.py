"""Helpers shared by the figures of F1, Chapter 10, "Power"."""

import math

from bhb.figlib import tint

CODE = "F1"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def ladder_x(value: float, lo: float, hi: float, x0: float, x1: float) -> float:
    """The position on a horizontal logarithmic axis for a value, with lo at x0 and hi at x1."""
    f = (math.log10(value) - math.log10(lo)) / (math.log10(hi) - math.log10(lo))
    return x0 + f * (x1 - x0)


def bulb(c, cx, cy, s=0.5, glow=True):
    """A light bulb, glass globe over a short screw base, with an optional faint ring of glow."""
    if glow:
        c.circle((cx, cy), s * 1.7, color="muted", width=0.5)
    c.circle((cx, cy), s, color="ink", width=1.1, fill="white")
    c.rounded_rect(cx - 0.42 * s, cy - 1.35 * s, cx + 0.42 * s, cy - 0.95 * s, 0.08 * s, color="ink", width=1.0,
                   fill=tint("ink", 0.9))
    c.segment((cx - 0.3 * s, cy - 1.05 * s), (cx + 0.3 * s, cy - 1.05 * s), color="ink", width=0.7)
    c.segment((cx - 0.3 * s, cy - 1.2 * s), (cx + 0.3 * s, cy - 1.2 * s), color="ink", width=0.7)


def person(c, cx, cy, s=0.6, glow=False):
    """A simple seated figure, a round head over a tapered body, with an optional faint ring of glow."""
    if glow:
        c.circle((cx, cy + 0.1 * s), s * 2.1, color="muted", width=0.5)
    c.circle((cx, cy + 1.15 * s), 0.45 * s, color="ink", width=1.1, fill="white")
    c.path([(cx - 0.55 * s, cy - 1.2 * s), (cx - 0.42 * s, cy + 0.5 * s), (cx + 0.42 * s, cy + 0.5 * s),
            (cx + 0.55 * s, cy - 1.2 * s)], color="ink", width=1.1, closed=True, fill="white")


def sun(c, cx, cy, s=0.5):
    """A sun, a filled disc with eight short rays."""
    c.circle((cx, cy), s, color="ink", width=1.1, fill=tint("ink", 0.88))
    for k in range(8):
        a = k * math.pi / 4
        c.segment((cx + 1.25 * s * math.cos(a), cy + 1.25 * s * math.sin(a)),
                  (cx + 1.65 * s * math.cos(a), cy + 1.65 * s * math.sin(a)), color="ink", width=0.9)


def plate(c, cx, cy, s=0.6):
    """A plate seen from the side, a shallow dish with a small mound of food."""
    c.path([(cx - 1.2 * s, cy), (cx - 0.9 * s, cy - 0.35 * s), (cx + 0.9 * s, cy - 0.35 * s), (cx + 1.2 * s, cy)],
           color="ink", width=1.1, closed=True, fill="white")
    c.circle((cx - 0.3 * s, cy + 0.18 * s), 0.22 * s, color="ink", width=0.9, fill=tint("ink", 0.85))
    c.circle((cx + 0.25 * s, cy + 0.2 * s), 0.28 * s, color="ink", width=0.9, fill=tint("ink", 0.85))
    c.circle((cx + 0.05 * s, cy + 0.32 * s), 0.18 * s, color="ink", width=0.9, fill="white")
