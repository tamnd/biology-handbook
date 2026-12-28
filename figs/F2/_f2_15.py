"""Helpers shared by the figures of F2, Chapter 15, "Buffers". All drawings are in inches."""

from _f2_14 import acid_colour, ion
from bhb.figlib import tint

CODE = "F2"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def base(c, x, y, r=0.075):
    """The conjugate base A minus, a particle that can take a proton."""
    ion(c, x, y, -1, r=r)


def acid(c, x, y, r=0.075):
    """The weak acid HA: the same particle with its proton."""
    c.circle((x + 1.5 * r, y + 0.75 * r), 0.72 * r, fill=tint("energy", 0.35), width=0.8)
    c.circle((x, y), 1.35 * r, fill=tint("water", 0.35), width=0.8)


def glass(c, x, y, wide, high, fill, full=0.7):
    """A tall glass with the middle of its foot at (x, y); `wide` is the width at the rim."""
    a, b = wide / 2, 0.82 * wide / 2
    t = b + (a - b) * full
    c.polygon([(x - t, y + full * high), (x - b, y), (x + b, y), (x + t, y + full * high)], fill=fill, color=None)
    c.segment((x - t, y + full * high), (x + t, y + full * high), color="water", width=0.9)
    c.path([(x - a, y + high), (x - b, y), (x + b, y), (x + a, y + high)], width=1.3)


def dropper(c, x, y, drops=2):
    """A dropper with its tip at (x, y) and some drops of acid under it."""
    c.polygon([(x - 0.02, y), (x + 0.02, y), (x + 0.055, y + 0.14), (x + 0.055, y + 0.36), (x - 0.055, y + 0.36),
               (x - 0.055, y + 0.14)], fill=tint("energy", 0.6), width=0.9)
    c.spline([(x - 0.05, y + 0.38), (x - 0.09, y + 0.48), (x, y + 0.6), (x + 0.09, y + 0.48), (x + 0.05, y + 0.38)], closed=True,
             fill=tint("ink", 0.4), width=0.9)
    for i in range(drops):
        drop(c, x, y - 0.13 - 0.16 * i, 0.04, tint("energy", 0.2))


def drop(c, x, y, r, fill):
    """A drop with the middle of its round part at (x, y)."""
    c.spline([(x, y + 2.1 * r), (x - 0.75 * r, y + 0.7 * r), (x - r, y - 0.1 * r), (x, y - r), (x + r, y - 0.1 * r),
              (x + 0.75 * r, y + 0.7 * r)], closed=True, fill=fill, width=0.8)


def gauge(c, x, y, high, lo, hi, marks, reading, wide=0.13):
    """An upright pH scale from `lo` at y to `hi` at y + high, with the numbers `marks` at its left and a pointer at its
    right at the pH `reading`. Returns the height of a pH value."""
    def at(ph):
        return y + high * (ph - lo) / (hi - lo)
    n = 40
    for i in range(n):
        a, b = y + high * i / n, y + high * min(i + 1.2, n) / n
        ph = lo + (hi - lo) * (i + 0.5) / n
        c.polygon([(x, a), (x + wide, a), (x + wide, b), (x, b)], fill=acid_colour(7 + (ph - 7) * (1 if hi - lo > 4 else 4)),
                  color=None)
    c.polygon([(x, y), (x + wide, y), (x + wide, y + high), (x, y + high)], width=1.0)
    for ph in marks:
        c.tick((x, at(ph)), (1, 0), length=3.0)
        c.text((x - 0.04, at(ph)), f"{ph:g}", pos="left")
    y0 = at(reading)
    c.polygon([(x + wide + 0.01, y0), (x + wide + 0.13, y0 + 0.055), (x + wide + 0.13, y0 - 0.055)], fill="accent",
              color=None)
    return at
