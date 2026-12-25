"""Helpers shared by the figures of F1, Chapter 16, "Where a number comes from"."""

from bhb.figlib import tint

CODE = "F1"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def document(c, cx, cy, s=1.0, lines=3, fill=None):
    """A sheet of paper with a folded corner and a few text lines, to stand for a paper or a page."""
    hw, hh = 0.42 * s, 0.56 * s
    fold = 0.16 * s
    pts = [(cx - hw, cy - hh), (cx - hw, cy + hh), (cx + hw - fold, cy + hh),
           (cx + hw, cy + hh - fold), (cx + hw, cy - hh)]
    c.path(pts, color="ink", width=1.0, closed=True, fill=(fill if fill is not None else "white"))
    c.path([(cx + hw - fold, cy + hh), (cx + hw - fold, cy + hh - fold), (cx + hw, cy + hh - fold)],
           color="ink", width=0.8)
    for k in range(lines):
        y = cy + 0.28 * s - 0.24 * s * k
        c.segment((cx - hw + 0.12 * s, y), (cx + hw - 0.16 * s, y), color="muted", width=0.7)


def magnifier(c, cx, cy, s=1.0):
    """A small magnifying glass."""
    c.circle((cx, cy), 0.3 * s, color="ink", width=1.1)
    c.segment((cx + 0.22 * s, cy - 0.22 * s), (cx + 0.45 * s, cy - 0.45 * s), color="ink", width=1.4)


def warning(c, x, y, s=0.26):
    c.path([(x, y + s), (x + s, y - s * 0.7), (x - s, y - s * 0.7), (x, y + s)], width=1.2, closed=True)
    c.text((x, y - 0.12), "!", size="footnotesize")


def drawer(c, cx, cy, s=1.0):
    """A small filing drawer, to stand for the number file."""
    hw, hh = 0.42 * s, 0.3 * s
    c.rounded_rect(cx - hw, cy - hh, cx + hw, cy + hh, 0.04 * s, color="ink", width=1.0, fill=tint("ink", 0.95))
    c.segment((cx - hw, cy), (cx + hw, cy), color="muted", width=0.7)
    c.point((cx, cy + 0.15 * s), color="ink", r=1.3)
    c.point((cx, cy - 0.15 * s), color="ink", r=1.3)
