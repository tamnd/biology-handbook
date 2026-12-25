"""Helpers shared by the figures of F1, Chapter 14, "The weight of life"."""

from bhb.figlib import tint

CODE = "F1"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def tree(c, cx, cy, s=1.0):
    """A simple broadleaf tree: a trunk and a round crown."""
    c.rounded_rect(cx - 0.12 * s, cy - 0.9 * s, cx + 0.12 * s, cy + 0.2 * s, 0.08 * s, color="ink", width=1.0,
                   fill=tint("ink", 0.8))
    c.circle((cx, cy + 0.65 * s), 0.6 * s, color="ink", width=1.0, fill=tint("ink", 0.88))


def person(c, cx, cy, s=1.0):
    """A small standing figure: a head and a body."""
    c.circle((cx, cy + 0.55 * s), 0.18 * s, color="ink", width=1.0, fill="white")
    c.path([(cx, cy + 0.37 * s), (cx, cy - 0.3 * s)], color="ink", width=1.1)
    c.path([(cx - 0.22 * s, cy + 0.1 * s), (cx + 0.22 * s, cy + 0.1 * s)], color="ink", width=1.0)
    c.path([(cx, cy - 0.3 * s), (cx - 0.18 * s, cy - 0.75 * s)], color="ink", width=1.0)
    c.path([(cx, cy - 0.3 * s), (cx + 0.18 * s, cy - 0.75 * s)], color="ink", width=1.0)


def deer(c, cx, cy, s=1.0):
    """A small four-legged animal in outline, to stand for a wild mammal."""
    c.rounded_rect(cx - 0.4 * s, cy - 0.05 * s, cx + 0.4 * s, cy + 0.25 * s, 0.1 * s, color="ink", width=1.0,
                   fill="white")
    c.circle((cx + 0.5 * s, cy + 0.35 * s), 0.13 * s, color="ink", width=1.0, fill="white")
    c.segment((cx + 0.46 * s, cy + 0.45 * s), (cx + 0.42 * s, cy + 0.65 * s), color="ink", width=0.8)
    c.segment((cx + 0.56 * s, cy + 0.45 * s), (cx + 0.6 * s, cy + 0.65 * s), color="ink", width=0.8)
    for dx in (-0.32, -0.12, 0.12, 0.32):
        c.segment((cx + dx * s, cy - 0.05 * s), (cx + dx * s, cy - 0.35 * s), color="ink", width=0.8)


def microbes(c, cx, cy, s=1.0):
    """A small cluster of rods, to stand for bacteria."""
    for dx, dy, a in ((-0.3, 0.2, 0), (0.1, 0.3, 1), (0.25, -0.1, 0), (-0.1, -0.2, 1), (-0.35, -0.25, 0)):
        if a == 0:
            c.rounded_rect(cx + dx * s - 0.16 * s, cy + dy * s - 0.06 * s, cx + dx * s + 0.16 * s,
                           cy + dy * s + 0.06 * s, 0.06 * s, color="ink", width=0.8, fill="white")
        else:
            c.rounded_rect(cx + dx * s - 0.06 * s, cy + dy * s - 0.16 * s, cx + dx * s + 0.06 * s,
                           cy + dy * s + 0.16 * s, 0.06 * s, color="ink", width=0.8, fill="white")
