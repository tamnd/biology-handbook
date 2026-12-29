"""Helpers shared by the figures of F9, Chapter 14, "How to do history"."""

CODE = "F9"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def words(c, x, y, lines, step=0.5, color="mutedtext", size="footnotesize"):
    """Lines of text, one below the other, centred on (x, y)."""
    y0 = y + step * (len(lines) - 1) / 2
    for k, line in enumerate(lines):
        c.text((x, y0 - k * step), "\\strut " + line, pos="center", size=size, color=color)


def box(c, x, y, wd, ht, lines, step=0.5, color="muted", fill="white", ink="ink", width=1.0):
    """A box centred on (x, y) with lines of text in it."""
    c.rounded_rect(x - wd / 2, y - ht / 2, x + wd / 2, y + ht / 2, 0.12, color=color, fill=fill, width=width)
    words(c, x, y, lines, step, color=ink)


def rect(c, x0, y0, x1, y1, fill="white", color="ink", width=1.0):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width)


def sheet(c, x0, y0, x1, y1, lines=5, gap=None, color="ink", fill="white", margin=0.22, bar=1.6):
    """A page with grey lines in place of words. gap = (first line, last line) that are left empty."""
    rect(c, x0, y0, x1, y1, fill=fill, color=color)
    step = (y1 - y0) / (lines + 1)
    for k in range(lines):
        if gap and gap[0] <= k <= gap[1]:
            continue
        y = y1 - step * (k + 1)
        end = x1 - margin - (0.35 * (x1 - x0) if k == lines - 1 else 0)
        c.segment((x0 + margin, y), (end, y), color="muted", width=bar)


def scale(x0, x1, v0, v1):
    """The map from a year or a day to a place on a horizontal line, to equal scale."""
    return lambda v: x0 + (x1 - x0) * (v - v0) / (v1 - v0)

