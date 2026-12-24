"""Helpers shared by the figures of F1, Chapter 6, "Crowds"."""

import math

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


def blob(c, cx, cy, r, color="ink", fill="white", seed=0.0, width=1.0):
    """A rounded, slightly irregular blob, for a protein."""
    pts = []
    n = 9
    for i in range(n):
        a = 2 * math.pi * i / n
        wob = 1.0 + 0.16 * math.sin(3 * a + seed)
        pts.append((cx + r * wob * math.cos(a), cy + r * wob * math.sin(a)))
    pts.append(pts[0])
    c.spline(pts, color=color, width=width, closed=True, fill=fill)


def ribosome(c, cx, cy, r, color="ink", fill="white"):
    """Two stacked subunits, a large one below and a small one above."""
    c.circle((cx, cy - 0.25 * r), r, color=color, width=1.0, fill=fill)
    c.circle((cx, cy + 0.85 * r), 0.62 * r, color=color, width=1.0, fill=fill)


def rna(c, x0, y0, length, color="ink"):
    """A short wavy strand, for a nucleic acid."""
    pts = []
    for k in range(9):
        t = k / 8.0
        pts.append((x0 + t * length, y0 + 0.9 * math.sin(4 * math.pi * t)))
    c.spline(pts, color=color, width=1.0)


def crowd(c, x0, y0, x1, y1, step, r, seed=0.0, fill="white", skip=None):
    """Fill a box with blobs on a jittered grid. `skip` leaves room near a point (px, py, pr)."""
    nx = int((x1 - x0) / step)
    ny = int((y1 - y0) / step)
    i = 0
    for ix in range(nx + 1):
        for iy in range(ny + 1):
            jx = 0.33 * step * math.sin(2.3 * ix + 1.7 * iy + seed)
            jy = 0.33 * step * math.cos(1.9 * ix - 2.1 * iy + seed)
            cx = x0 + ix * step + jx
            cy = y0 + iy * step + jy
            if cx < x0 or cx > x1 or cy < y0 or cy > y1:
                continue
            if skip is not None:
                px, py, pr = skip
                if (cx - px) ** 2 + (cy - py) ** 2 < pr ** 2:
                    continue
            rr = r * (0.8 + 0.3 * math.sin(3.1 * ix + 2.7 * iy + seed))
            blob(c, cx, cy, rr, seed=i + seed, fill=fill)
            i += 1
