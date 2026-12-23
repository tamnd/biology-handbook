"""Helpers shared by the figures of F2, Chapter 13, "Equilibrium"."""

CODE = "F2"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def flask(c, x, y, s=1.0, color="ink", width=0.9):
    """A round-bottomed flask with its neck top at (x, y + 1.7*s). The body is centred a little below (x, y)."""
    neck = 0.22 * s
    top = y + 1.7 * s
    c.path([(x - neck, top), (x - neck, y + 0.7 * s)], color=color, width=width)
    c.path([(x + neck, top), (x + neck, y + 0.7 * s)], color=color, width=width)
    c.circle((x, y + 0.2 * s), 0.6 * s, color=color, width=width)
    # the shoulders joining neck to body
    c.path([(x - neck, y + 0.7 * s), (x - 0.52 * s, y + 0.42 * s)], color=color, width=width)
    c.path([(x + neck, y + 0.7 * s), (x + 0.52 * s, y + 0.42 * s)], color=color, width=width)


def beam(c, cx, cy, tilt, half=1.1, color="ink", width=0.9):
    """A balance beam of half-length `half`, centred on the pivot (cx, cy), tilted by `tilt` units (positive tilts
    the right pan down). Returns the two pan centres (left, right)."""
    import math
    ang = math.atan2(-tilt, half)
    dx, dy = half * math.cos(ang), half * math.sin(ang)
    left = (cx - dx, cy - dy)
    right = (cx + dx, cy + dy)
    # the stand
    c.path([(cx, cy), (cx, cy - 1.0)], color=color, width=width)
    c.polygon([(cx - 0.18, cy - 1.0), (cx + 0.18, cy - 1.0), (cx, cy - 0.7)], color=color, width=width, fill="light")
    # the beam
    c.path([left, right], color=color, width=width)
    c.point((cx, cy), color=color, r=1.6)
    return left, right


def pan(c, p, s=0.34, color="ink", width=0.8):
    """A small hanging pan centred below the point p."""
    x, y = p
    c.path([(x, y), (x - s, y - 0.4)], color=color, width=0.6)
    c.path([(x, y), (x + s, y - 0.4)], color=color, width=0.6)
    c.path([(x - s, y - 0.4), (x + s, y - 0.4)], color=color, width=width)
