"""Helpers shared by the figures of F2, Chapter 16, "Redox and metals"."""

CODE = "F2"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def atom(c, x, y, r=0.4, label="", color="ink", fill="light"):
    """A round atom or ion, centred at (x, y), with a label inside."""
    c.circle((x, y), r, color=color, width=1.0, fill=fill)
    if label:
        c.text((x, y), label, pos="center", size="footnotesize", color=color)


def electron(c, x, y, r=0.1, color="accent"):
    """A small filled dot that stands for one electron."""
    c.circle((x, y), r, color=color, width=0.8, fill=color)


def down_arrow(c, x, y0, y1, color="ink", width=1.1):
    """A plain arrow from (x, y0) down to (x, y1)."""
    c.arrow((x, y0), (x, y1), color=color, width=width)
