"""Helpers shared by the figures of C1, Chapter 1, "See a cell"."""

import math

CODE = "C1"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007). A smaller width would shrink the labels below 9 point."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def hexagon(cx: float, cy: float, r: float):
    """The six corners of a pointy-top hexagon of circumradius r, centred at (cx, cy)."""
    return [(cx + r * math.sin(math.radians(a)), cy + r * math.cos(math.radians(a))) for a in range(0, 360, 60)]


def honeycomb(c, x0, y0, cols, rows, r, color="ink", width=0.7, mark=None, thick=False):
    """A field of hexagonal cells (cork, seen end on). r is the circumradius in micrometres; one cell is sqrt(3)*r
    across. `mark` is an (col, row) cell drawn in the accent. With `thick` each cell gets an inner wall, as the heavy
    walls Hooke drew. The cell at the centre of the field is returned as its corner list."""
    dx = math.sqrt(3) * r
    dy = 1.5 * r
    cells = [(col, row) for row in range(rows) for col in range(cols)]
    for col, row in sorted(cells, key=lambda q: q == mark):          # the marked cell last, over its neighbours
        cx = x0 + col * dx + (dx / 2 if row % 2 else 0)
        cy = y0 + row * dy
        accent = mark is not None and (col, row) == mark
        col_ = "accent" if accent else color
        wid = 1.6 if accent else width
        c.polygon(hexagon(cx, cy, r), color=col_, width=wid)
        if thick and not accent:
                c.polygon(hexagon(cx, cy, r * 0.82), color="muted", width=0.4)
    return dx, dy


def field(c, centre, radius, color="ink"):
    """A round field of view, as seen through one lens."""
    c.circle(centre, radius, color=color, width=1.4)


def ladder_y(value_um: float, lo_um: float, hi_um: float, y0: float, y1: float) -> float:
    """The height on a logarithmic ladder for a length in micrometres, with lo at y0 and hi at y1."""
    f = (math.log10(value_um) - math.log10(lo_um)) / (math.log10(hi_um) - math.log10(lo_um))
    return y0 + f * (y1 - y0)
