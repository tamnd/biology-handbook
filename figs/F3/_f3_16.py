"""Helpers shared by the figures of F3, Chapter 16, "Who is it?"."""

CODE = "F3"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def stick(c, x, h, y0=0.0, color="ink", width=1.3):
    """A vertical line for a peak, from the baseline y0 up (or down) by h."""
    c.segment((x, y0), (x, y0 + h), color=color, width=width)


def dip(c, x, depth, top, half=0.14, color="ink", width=1.3):
    """A downward V for an infrared absorption band, centred at x, falling `depth` below the baseline `top`."""
    c.path([(x - half, top), (x, top - depth), (x + half, top)], color=color, width=width)


def ms_axis(c, mz0, mz1, xticks):
    """The axes of a mass spectrum: m/z along the page, relative count up it."""
    c.axes(mz0, mz1, 0, 100, xlabel=r"m/z", ylabel=r"\text{count}/\%",
           xticks=xticks, yticks=[0, 50, 100])


def ppm_pos(ppm):
    """Map a chemical shift in ppm to a left-to-right position, so a high shift sits on the left (the NMR habit)."""
    return 10.0 - 2.0 * ppm


def wn_pos(wavenumber):
    """Map an infrared wavenumber to a left-to-right position, so 4000 sits on the left and 500 on the right."""
    return (4000.0 - wavenumber) / 1000.0
