"""Helpers shared by the figures of F4, Chapter 16, "The honest report"."""

from bhb.figlib import tint

CODE = "F4"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def padlock(c, x, y, s=1.0):
    """A small closed padlock centred at (x, y)."""
    c.rounded_rect(x - 0.12 * s, y - 0.14 * s, x + 0.12 * s, y + 0.04 * s, 0.03 * s, width=0.9)
    c.spline([(x - 0.07 * s, y + 0.04 * s), (x - 0.07 * s, y + 0.11 * s), (x, y + 0.16 * s),
              (x + 0.07 * s, y + 0.11 * s), (x + 0.07 * s, y + 0.04 * s)], width=0.9)
    c.point((x, y - 0.04 * s), r=1.0)


def labelled_box(c, x, y, hw, hh, lines, size="scriptsize", fill=None):
    """A rounded box centred at (x, y) with half-width hw and half-height hh, holding centred lines of text."""
    c.rounded_rect(x - hw, y - hh, x + hw, y + hh, 0.05, color="mutedtext", width=0.9,
                   fill=tint(fill, 0.9) if fill else tint("ink", 0.97))
    top = y + 0.2 * (len(lines) - 1)
    for k, t in enumerate(lines):
        c.text((x, top - 0.4 * k), t, pos="center", size=size)


def plan_doc(c, x, y, s=1.0):
    """A ruled document with a padlock, the sealed plan, centred at (x, y)."""
    c.rounded_rect(x - 0.3 * s, y - 0.4 * s, x + 0.3 * s, y + 0.4 * s, 0.04 * s, width=0.9, fill=tint("ink", 0.96))
    for yy in (0.24, 0.1, -0.04):
        c.segment((x - 0.19 * s, y + yy * s), (x + 0.19 * s, y + yy * s), color="mutedtext", width=0.6)
    padlock(c, x, y - 0.24 * s, 0.7 * s)


def fork_icon(c, x, y, s=1.0):
    """A small branching tree, the garden of forking paths."""
    root = (x - 0.28 * s, y)
    a = (x - 0.02 * s, y + 0.14 * s)
    b = (x - 0.02 * s, y - 0.14 * s)
    c.segment(root, a, color="muted", width=0.8)
    c.segment(root, b, color="muted", width=0.8)
    for start in (a, b):
        c.segment(start, (start[0] + 0.26 * s, start[1] + 0.1 * s), color="muted", width=0.8)
        c.segment(start, (start[0] + 0.26 * s, start[1] - 0.1 * s), color="muted", width=0.8)
    for dy in (0.24, 0.04, -0.04, -0.24):
        c.point((x + 0.26 * s, y + dy * s), r=1.2)


def target_icon(c, x, y, s=1.0):
    """A bull's-eye drawn around a hole that was already there, with an arrow curving in."""
    c.circle((x, y), 0.26 * s, width=0.9)
    c.circle((x, y), 0.14 * s, width=0.9)
    c.point((x, y), r=1.6, color="accent")
    c.path([(x + 0.4 * s, y + 0.34 * s), (x + 0.12 * s, y + 0.1 * s)], color="accent", width=0.9, arrow="->")


def interval_icon(c, x, y, s=1.0):
    """A point with a horizontal confidence bar through it."""
    c.segment((x - 0.28 * s, y), (x + 0.28 * s, y), width=1.0)
    c.segment((x - 0.28 * s, y - 0.06 * s), (x - 0.28 * s, y + 0.06 * s), width=1.0)
    c.segment((x + 0.28 * s, y - 0.06 * s), (x + 0.28 * s, y + 0.06 * s), width=1.0)
    c.point((x, y), r=1.9, color="accent")


def share_icon(c, x, y, s=1.0):
    """A folder passed between two hands, drawn as a folder with an arrow in and an arrow out."""
    c.rounded_rect(x - 0.17 * s, y - 0.12 * s, x + 0.17 * s, y + 0.12 * s, 0.03 * s, width=0.9, fill=tint("ink", 0.94))
    c.segment((x - 0.17 * s, y + 0.12 * s), (x - 0.04 * s, y + 0.12 * s), width=0.9)
    c.path([(x - 0.52 * s, y), (x - 0.22 * s, y)], color="muted", width=0.9, arrow="->")
    c.path([(x + 0.22 * s, y), (x + 0.52 * s, y)], color="muted", width=0.9, arrow="->")


def tick(c, x, y, s=1.0):
    """A tick mark in the accent colour."""
    c.path([(x - 0.12 * s, y), (x - 0.03 * s, y - 0.1 * s), (x + 0.14 * s, y + 0.14 * s)], color="accent", width=1.4)


def cross(c, x, y, s=1.0):
    """A cross mark in the accent colour."""
    c.segment((x - 0.13 * s, y - 0.13 * s), (x + 0.13 * s, y + 0.13 * s), color="accent", width=1.4)
    c.segment((x - 0.13 * s, y + 0.13 * s), (x + 0.13 * s, y - 0.13 * s), color="accent", width=1.4)
