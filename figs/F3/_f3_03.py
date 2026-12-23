"""Helpers shared by the figures of F3, Chapter 3, "Functional groups"."""

CODE = "F3"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)

# one colour of the kit for each functional group, used in every figure of the chapter
GROUPS = {
    "hydroxyl group": "dna",       # blue
    "carbonyl group": "protein",   # purple
    "carboxyl group": "energy",    # dark red
    "amino group": "signal",       # magenta
    "thiol group": "wall",         # olive
    "phosphate group": "rna",      # orange
}


def w(frac: float) -> float:
    """The print width in inches for a figure block of width=frac, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)
