"""Helpers shared by the figures of F2, Chapter 2, "Electrons and the table"."""

import math

from bhb.figlib import tint  # noqa: F401

CODE = "F2"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)

# The standard capacity of each shell for the first twenty elements: 2, 8, 8, 2 (4s before 3d).
CAPS = [2, 8, 8, 8]


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


# ------------------------------------------------------------------------------------------ the periodic silhouette
# The occupied cells of a schematic main-group table, as (row, col) with row 1 at the top and columns 1..18. Period 1
# has only hydrogen and helium; periods 2 and 3 have the two left and six right columns; periods 4 to 7 are full. The
# f-block is left out, as it is in a schematic table.
def table_cells():
    cells = [(1, 1), (1, 18)]
    for row in (2, 3):
        cells += [(row, c) for c in (1, 2, 13, 14, 15, 16, 17, 18)]
    for row in (4, 5, 6, 7):
        cells += [(row, c) for c in range(1, 19)]
    return cells


# Where a few named elements sit, as symbol -> (row, col).
POS = {
    "H": (1, 1), "He": (1, 18),
    "Li": (2, 1), "Be": (2, 2), "B": (2, 13), "C": (2, 14), "N": (2, 15), "O": (2, 16), "F": (2, 17), "Ne": (2, 18),
    "Na": (3, 1), "Mg": (3, 2), "Al": (3, 13), "Si": (3, 14), "P": (3, 15), "S": (3, 16), "Cl": (3, 17), "Ar": (3, 18),
    "K": (4, 1), "Ca": (4, 2), "Mn": (4, 7), "Fe": (4, 8), "Co": (4, 9), "Cu": (4, 11), "Zn": (4, 12), "Se": (4, 16),
    "Mo": (5, 6), "I": (5, 17),
}


def draw_table(c, x0, y0, cell=0.3, fills=None, symbols=None, edge="muted", width=0.5):
    """Draw the schematic table with its lower structure. The top left cell is at (x0, y0); each cell is `cell` units.
    fills maps (row, col) -> a TikZ fill (use tint()); symbols maps (row, col) -> a short string drawn in the cell."""
    fills = fills or {}
    symbols = symbols or {}
    for (row, col) in table_cells():
        cx = x0 + (col - 1) * cell
        cy = y0 - (row - 1) * cell
        c.polygon([(cx, cy), (cx + cell, cy), (cx + cell, cy - cell), (cx, cy - cell)],
                  fill=fills.get((row, col)), color=edge, width=width)
        if (row, col) in symbols:
            c.text((cx + cell / 2, cy - cell / 2), symbols[(row, col)], pos="center",
                   color="white" if fills.get((row, col)) == tint("accent", 0.15) else "ink")


# ------------------------------------------------------------------------------------------ Bohr-style shell atoms
def shell_atom(c, cx, cy, shells, r0=0.26, dr=0.26, core_label=None, outer_color="ink"):
    """An atom as a small core with rings of dots, one ring per shell. `shells` is a list of electron counts, inner
    first. Each ring is spaced over the standard capacity of that shell, so a full ring is evenly packed and a
    part-full ring shows its gaps. The outer-shell dots are drawn larger."""
    c.circle((cx, cy), 0.07, color="ink", width=1.0, fill="ink")
    if core_label:
        c.text((cx, cy), core_label, pos="center", size="footnotesize", color="white")
    last = len(shells) - 1
    for i, count in enumerate(shells):
        r = r0 + i * dr
        c.circle((cx, cy), r, color="light", width=0.5)
        cap = CAPS[i] if i < len(CAPS) else 8
        for k in range(cap):
            if k >= count:
                continue
            a = math.radians(90 - k * 360 / cap)
            px, py = cx + r * math.cos(a), cy + r * math.sin(a)
            big = (i == last)
            c.point((px, py), color=outer_color if big else "ink", r=2.6 if big else 1.7)
    return r0 + last * dr


# ------------------------------------------------------------------------------------------ bars
def bar(c, x, y0, y1, width, fill="accent", edge="ink"):
    """A vertical bar from y0 to y1, centred on x."""
    c.polygon([(x - width / 2, y0), (x + width / 2, y0), (x + width / 2, y1), (x - width / 2, y1)],
              fill=fill, color=edge, width=0.8)


# ------------------------------------------------------------------------------------------ orbitals
def p_orbital(c, cx, cy, ux, uy, lobe=0.42, color="ink", width=1.0, fill=None):
    """A p orbital as two lobes along the direction (ux, uy): two circles that meet at the core."""
    n = math.hypot(ux, uy)
    ux, uy = ux / n, uy / n
    for s in (1, -1):
        c.circle((cx + s * lobe * ux, cy + s * lobe * uy), lobe, color=color, width=width, fill=fill)
