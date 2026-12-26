"""Helpers shared by the figures of F4, Chapter 8, "How sure are you"."""

import math

from _f4_01 import CODE, w  # noqa: F401

__all__ = ["CODE", "w", "bell", "tick_cross"]


def bell(cx, amp, sigma, base=0.0, x0=0.5, x1=9.5, n=96):
    """Points of a bell curve centred on cx, peak height amp over the baseline, width sigma, on a shared x scale."""
    pts = []
    k = 0
    while k <= n:
        x = x0 + (x1 - x0) * k / n
        y = base + amp * math.exp(-((x - cx) ** 2) / (2.0 * sigma * sigma))
        pts.append((x, y))
        k += 1
    return pts


def tick_cross(c, x, y, s=0.12):
    """A small cross to mark an interval that misses the true mean."""
    c.segment((x - s, y - s), (x + s, y + s), color="accent", width=1.0)
    c.segment((x - s, y + s), (x + s, y - s), color="accent", width=1.0)
