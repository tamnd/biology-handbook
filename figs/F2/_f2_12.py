"""Helpers shared by the figures of F2, Chapter 12, "Rates"."""

import math

CODE = "F2"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def level(c, x0, x1, y, color="ink", width=0.9):
    """A horizontal energy level line from x0 to x1 at height y."""
    c.path([(x0, y), (x1, y)], color=color, width=width)


def barrier(c, xr, xp, yr, yp, ypeak, xpeak=None, color="accent", width=1.2, n=80):
    """A smooth energy path from a reactant level (xr, yr) over a peak at height ypeak to a product level (xp, yp).
    Drawn as a spline through points so one hill joins the two flats."""
    if xpeak is None:
        xpeak = 0.5 * (xr + xp)
    pts = []
    for i in range(n + 1):
        x = xr + (xp - xr) * i / n
        if x <= xpeak:
            t = (x - xr) / (xpeak - xr)
            y = yr + (ypeak - yr) * 0.5 * (1 - math.cos(math.pi * t))
        else:
            t = (x - xpeak) / (xp - xpeak)
            y = ypeak + (yp - ypeak) * 0.5 * (1 - math.cos(math.pi * t))
        pts.append((x, y))
    c.path(pts, color=color, width=width)
    return pts


def protein(c, x, y, s=1.0, color="ink", width=0.9, fill="white"):
    """A rounded folded-protein blob centred at (x, y) with a notch (active site) in its top, scaled by s.
    Returns the centre of the notch."""
    r = 0.6 * s
    pts = []
    n = 40
    notch_lo, notch_hi = 60, 120     # degrees where the notch bites in
    for i in range(n + 1):
        a = 360 * i / n
        rr = r * (1 + 0.12 * math.sin(math.radians(3 * a)))
        if notch_lo <= a <= notch_hi:
            rr *= 0.55
        pts.append((x + rr * math.cos(math.radians(a)), y + rr * math.sin(math.radians(a))))
    c.spline(pts, color=color, width=width, closed=True, fill=fill)
    return (x + 0.1 * s, y + 0.5 * r)
