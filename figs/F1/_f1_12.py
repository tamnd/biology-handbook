"""Helpers shared by the figures of F1, Chapter 12, "Growth"."""

import math

from bhb.figlib import tint

CODE = "F1"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def ladder_x(value: float, lo: float, hi: float, x0: float, x1: float) -> float:
    """The position on a logarithmic axis for a value, with lo at x0 and hi at x1."""
    f = (math.log10(value) - math.log10(lo)) / (math.log10(hi) - math.log10(lo))
    return x0 + f * (x1 - x0)


def bacterium(c, cx, cy, s=0.5):
    """A rod-shaped bacterium, a rounded capsule with a short tail."""
    c.rounded_rect(cx - 0.9 * s, cy - 0.32 * s, cx + 0.9 * s, cy + 0.32 * s, 0.32 * s, color="ink", width=1.1,
                   fill="white")
    c.segment((cx + 0.9 * s, cy), (cx + 1.5 * s, cy + 0.18 * s), color="ink", width=0.7)
    c.segment((cx + 0.9 * s, cy - 0.1 * s), (cx + 1.45 * s, cy - 0.28 * s), color="ink", width=0.7)


def earth(c, cx, cy, s=0.6):
    """A globe, a disc with two simple land shapes."""
    c.circle((cx, cy), s, color="ink", width=1.1, fill="white")
    c.path([(cx - 0.55 * s, cy + 0.3 * s), (cx - 0.1 * s, cy + 0.45 * s), (cx + 0.2 * s, cy + 0.1 * s),
            (cx - 0.2 * s, cy - 0.05 * s)], color="ink", width=0.8, closed=True, fill=tint("ink", 0.85))
    c.path([(cx + 0.1 * s, cy - 0.3 * s), (cx + 0.5 * s, cy - 0.5 * s), (cx + 0.55 * s, cy - 0.1 * s)],
           color="ink", width=0.8, closed=True, fill=tint("ink", 0.85))


def flask(c, cx, cy, s=0.6, level=0.35):
    """A conical flask with a liquid level, seen from the front."""
    top = cy + 1.2 * s
    c.path([(cx - 0.22 * s, top), (cx - 0.22 * s, top - 0.4 * s), (cx - 0.9 * s, cy - 0.6 * s),
            (cx + 0.9 * s, cy - 0.6 * s), (cx + 0.22 * s, top - 0.4 * s), (cx + 0.22 * s, top)],
           color="ink", width=1.1, closed=False)
    ly = cy - 0.6 * s + level * (1.6 * s)
    hw = 0.9 * s - (0.9 * s - 0.22 * s) * ((ly - (cy - 0.6 * s)) / (1.6 * s))
    c.segment((cx - hw, ly), (cx + hw, ly), color="ink", width=0.8)
