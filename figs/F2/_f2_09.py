"""Helpers shared by the figures of F2, Chapter 9, "Gases"."""

import math

CODE = "F2"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)

WATER = "water"            # the blue of the biology kit, for liquid and water
AIR = "muted"              # grey for air molecules in general


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def pressure(h, p0=100.0, scale=7.6):
    """Air pressure at height h in km, as a fraction of p0, falling exponentially with scale height `scale` km."""
    return p0 * math.exp(-h / scale)


def saturation(p_mmhg):
    """Oxygen saturation (per cent) from the Severinghaus 1979 dissociation equation, p in mmHg."""
    return 100.0 / (23400.0 / (p_mmhg ** 3 + 150.0 * p_mmhg) + 1.0)


def sat_kpa(p_kpa):
    """Oxygen saturation (per cent) as a function of oxygen partial pressure in kPa."""
    return saturation(p_kpa / 0.1333224)


def scatter(xy_box, n, seed=1):
    """A reproducible spread of n dots in the box (x0, y0, x1, y1). Returns a list of (x, y)."""
    x0, y0, x1, y1 = xy_box
    out = []
    s = seed
    for _ in range(n):
        s = (1103515245 * s + 12345) % 2147483648
        rx = s / 2147483648
        s = (1103515245 * s + 12345) % 2147483648
        ry = s / 2147483648
        out.append((x0 + rx * (x1 - x0), y0 + ry * (y1 - y0)))
    return out
