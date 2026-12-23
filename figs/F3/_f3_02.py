"""Helpers shared by the figures of F3, Chapter 2, "Reading the drawings".

The molecules of the table (glucose, ethanol, cholesterol and so on) are drawn at true size with bhb.figlib.mol.
The small teaching molecules (a plain chain, a ring, a double bond) are drawn by hand in units of one bond length,
so that the figure can mark a corner, an end or a hidden hydrogen.
"""

import math

CODE = "F3"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def zigzag(n: int, start=(0.0, 0.0), step: float = 1.0, first_up: bool = True):
    """The corners of a carbon chain of n atoms, drawn as a zigzag of bonds of length `step`. Each bond turns 30
    degrees up or down from the horizontal, so the inner angle is about 120 degrees, as a chemist draws it."""
    pts = [tuple(start)]
    up = first_up
    for _ in range(n - 1):
        ang = math.radians(30 if up else -30)
        x, y = pts[-1]
        pts.append((x + step * math.cos(ang), y + step * math.sin(ang)))
        up = not up
    return pts


def double(c, p, q, gap: float = 0.12, color="ink", width: float = 1.3):
    """A double bond from p to q: two parallel lines a short way apart."""
    px, py = p
    qx, qy = q
    tx, ty = qx - px, qy - py
    length = math.hypot(tx, ty)
    nx, ny = -ty / length, tx / length
    for s in (+1, -1):
        c.segment((px + s * gap * nx, py + s * gap * ny), (qx + s * gap * nx, qy + s * gap * ny),
                  color=color, width=width)


def wedge(c, p, q, wide: float = 0.18, color="ink"):
    """A solid wedge from the narrow end p to the wide end q: a bond that comes toward the reader."""
    px, py = p
    qx, qy = q
    tx, ty = qx - px, qy - py
    length = math.hypot(tx, ty)
    nx, ny = -ty / length, tx / length
    c.polygon([p, (qx + wide / 2 * nx, qy + wide / 2 * ny), (qx - wide / 2 * nx, qy - wide / 2 * ny)],
              fill=color, color=color, width=0.6)


def hashes(c, p, q, wide: float = 0.20, count: int = 6, color="ink"):
    """A hashed wedge from the narrow end p to the wide end q: a bond that goes away from the reader."""
    px, py = p
    qx, qy = q
    tx, ty = qx - px, qy - py
    length = math.hypot(tx, ty)
    nx, ny = -ty / length, tx / length
    for k in range(1, count + 1):
        s = k / count
        half = wide / 2 * s
        mx, my = px + s * tx, py + s * ty
        c.segment((mx + half * nx, my + half * ny), (mx - half * nx, my - half * ny), color=color, width=1.1)
