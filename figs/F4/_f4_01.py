"""Helpers shared by the figures of F4, Chapter 1, "A fair question"."""

CODE = "F4"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


# ------------------------------------------------------------------ small schematic shapes, drawn in canvas units
def pot(c, cx, cy, hw=0.9, hh=0.6, color="ink"):
    """A small plant pot, a trapezium narrower at the base."""
    c.path([(cx - hw, cy + hh), (cx + hw, cy + hh), (cx + hw * 0.7, cy - hh), (cx - hw * 0.7, cy - hh)],
           color=color, width=1.1, closed=True)


def seedling(c, cx, cy, h=1.3, color="ink"):
    """A seedling, a stem with two leaves, standing on the pot rim at (cx, cy)."""
    c.segment((cx, cy), (cx, cy + h), color=color, width=1.1)
    c.spline([(cx, cy + h * 0.7), (cx - 0.5, cy + h * 0.95), (cx - 0.1, cy + h * 0.55)],
             color=color, width=0.9, closed=True)
    c.spline([(cx, cy + h * 0.85), (cx + 0.5, cy + h * 1.1), (cx + 0.1, cy + h * 0.7)],
             color=color, width=0.9, closed=True)


def tray(c, cx, cy, n=3, color="ink", h=1.3):
    """A row of n seedlings in one pot, centred on (cx, cy) at the pot rim."""
    pot(c, cx, cy, hw=1.2, hh=0.55, color=color)
    xs = [cx + (k - (n - 1) / 2) * 0.55 for k in range(n)]
    for x in xs:
        seedling(c, x, cy + 0.3, h=h, color=color)


def spoon(c, cx, cy, s=0.45, color="ink", crossed=False):
    """A small feeding spoon. If crossed, a stroke through it marks none given."""
    c.circle((cx, cy), s * 0.5, color=color, width=1.0)
    c.segment((cx + s * 0.4, cy - s * 0.1), (cx + s * 1.3, cy - s * 0.6), color=color, width=1.0)
    if crossed:
        c.segment((cx - s * 0.9, cy - s * 0.9), (cx + s * 0.9, cy + s * 0.9), color="accent", width=1.2)


def ruler(c, cx, cy, half=1.1, color="ink"):
    """A short measuring ruler, a bar with ticks."""
    c.rounded_rect(cx - half, cy - 0.22, cx + half, cy + 0.22, 0.05, color=color, width=1.0)
    k = -4
    while k <= 4:
        x = cx + k * half / 4
        c.segment((x, cy + 0.22), (x, cy + 0.02), color=color, width=0.7)
        k += 1


def box(c, cx, cy, hw, hh, color="ink", fill=None):
    """A rounded box for a flow diagram."""
    c.rounded_rect(cx - hw, cy - hh, cx + hw, cy + hh, 0.12, color=color, width=1.0, fill=fill)
