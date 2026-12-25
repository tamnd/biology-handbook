"""Helpers shared by the figures of F4, Chapter 3, "Chance as a tool"."""

import math

from _f4_01 import w  # noqa: F401

CODE = "F4"


def coin(c, cx, cy, r=0.42, face="", color="ink"):
    """A coin, a circle with an optional face letter, used for the chance device."""
    c.circle((cx, cy), r, width=1.1, color=color)
    c.circle((cx, cy), r * 0.72, width=0.7, color=color)
    if face:
        c.text((cx, cy), face, pos="center", size="footnotesize", color=color)


def smallpot(c, cx, cy, hw=0.42, hh=0.3, h=0.55, color="ink"):
    """A small pot with one seedling, for a tray of many pots."""
    c.path([(cx - hw, cy + hh), (cx + hw, cy + hh), (cx + hw * 0.7, cy - hh), (cx - hw * 0.7, cy - hh)],
           color=color, width=1.0, closed=True)
    c.segment((cx, cy + hh), (cx, cy + hh + h), color=color, width=1.0)
    c.spline([(cx, cy + hh + h * 0.6), (cx - 0.22, cy + hh + h * 0.85), (cx - 0.04, cy + hh + h * 0.45)],
             color=color, width=0.8, closed=True)
    c.spline([(cx, cy + hh + h * 0.8), (cx + 0.22, cy + hh + h), (cx + 0.04, cy + hh + h * 0.6)],
             color=color, width=0.8, closed=True)


def mark(c, cx, cy, s=0.3, crossed=False, color="ink"):
    """A small feeding spoon mark. If crossed, a stroke marks none given."""
    c.circle((cx, cy), s * 0.5, color=color, width=0.9)
    c.segment((cx + s * 0.4, cy - s * 0.1), (cx + s * 1.2, cy - s * 0.55), color=color, width=0.9)
    if crossed:
        c.segment((cx - s * 0.8, cy - s * 0.8), (cx + s * 0.8, cy + s * 0.8), color="accent", width=1.1)


def eye(c, cx, cy, r=0.3, barred=False, color="ink"):
    """An eye, open, or with a bar across it to mark that it cannot see the group."""
    c.spline([(cx - r, cy), (cx, cy + r * 0.7), (cx + r, cy), (cx, cy - r * 0.7), (cx - r, cy)],
             color=color, width=1.0, closed=True)
    c.circle((cx, cy), r * 0.35, color=color, width=0.9)
    if barred:
        c.segment((cx - r * 1.3, cy - r * 0.9), (cx + r * 1.3, cy + r * 0.9), color="accent", width=1.2)


def bubble(c, cx, cy, hw, hh, tipx, tipy, color="mutedtext"):
    """A thought bubble, a rounded box with a small tail toward (tipx, tipy)."""
    c.rounded_rect(cx - hw, cy - hh, cx + hw, cy + hh, 0.12, color=color, width=0.9, fill="white")
    for k, rr in ((0.0, 0.08), (0.45, 0.055)):
        bx = cx + (tipx - cx) * (0.4 + k)
        by = cy + (tipy - cy) * (0.4 + k) - hh * 0.2
        c.circle((bx, by), rr, color=color, width=0.8, fill="white")


def person(c, cx, cy, s=0.5, color="ink"):
    """A small standing figure: a head and a body."""
    c.circle((cx, cy + s), s * 0.42, color=color, width=1.0)
    c.segment((cx, cy + s * 0.6), (cx, cy - s * 0.6), color=color, width=1.0)
    c.segment((cx, cy + s * 0.3), (cx - s * 0.5, cy), color=color, width=1.0)
    c.segment((cx, cy + s * 0.3), (cx + s * 0.5, cy), color=color, width=1.0)


def arrow_path(c, x0, y0, x1, y1, color="muted", width=1.0, dash="solid"):
    c.path([(x0, y0), (x1, y1)], color=color, width=width, dash=dash, arrow="->")
