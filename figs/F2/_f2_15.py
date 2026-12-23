"""Helpers shared by the figures of F2, Chapter 15, "Buffers"."""

CODE = "F2"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def glass(c, x, y, half=0.55, h=2.0, level=1.4, color="ink", width=0.9, fill=None):
    """A tall glass centred on x, its base at y, a little wider at the rim than the foot. Fills to `level` when a
    fill colour is given. Returns the rim height."""
    foot = half * 0.82
    left = [(x - foot, y), (x - half, y + h)]
    right = [(x + foot, y), (x + half, y + h)]
    if fill is not None:
        topw = foot + (half - foot) * (level / h)
        c.region([(x - foot, y), (x + foot, y), (x + topw, y + level), (x - topw, y + level)], color=fill, k=0.35)
        c.path([(x - topw, y + level), (x + topw, y + level)], color=color, width=0.6)
    c.path(left, color=color, width=width)
    c.path(right, color=color, width=width)
    c.path([(x - foot, y), (x + foot, y)], color=color, width=width)
    return y + h


def dropper(c, x, top, bottom, color="accent"):
    """A dropper above a glass, its nozzle at (x, bottom), with a falling drop below it."""
    c.rounded_rect(x - 0.12, bottom + 0.1, x + 0.12, top, 0.08, color="ink", width=0.8, fill="light")
    c.polygon([(x - 0.1, bottom + 0.1), (x + 0.1, bottom + 0.1), (x, bottom - 0.08)], color="ink", width=0.8,
              fill="light")
    c.point((x, bottom - 0.28), color=color, r=2.2)


def ph_gauge(c, x, y0, y1, reading, lo=2.0, hi=12.0, color="ink", mark="accent", label=True):
    """A vertical pH gauge from pH `lo` at y0 to pH `hi` at y1, with a pointer at `reading`."""
    def yof(p):
        return y0 + (y1 - y0) * (p - lo) / (hi - lo)
    c.path([(x, y0), (x, y1)], color=color, width=1.0)
    for p in (lo, (lo + hi) / 2, hi):
        yy = yof(p)
        c.path([(x - 0.07, yy), (x + 0.07, yy)], color=color, width=0.8)
        if label:
            c.text((x - 0.12, yy), f"pH {p:g}", pos="left", size="scriptsize", color="mutedtext")
    yr = yof(reading)
    c.polygon([(x + 0.06, yr), (x + 0.28, yr + 0.1), (x + 0.28, yr - 0.1)], color=mark, width=0.8, fill="white")
    return yof
