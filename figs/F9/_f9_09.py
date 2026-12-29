"""Helpers shared by the figures of F9, Chapter 9, "Eugenics". No figure of this chapter shows a person: names stand in
plain boxes, and documents are drawn as sheets with a short report of what they say.
"""

CODE = "F9"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
STEP = 0.36                # the distance of two lines of text, in drawing units (about half an inch each)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def words(c, x, y, lines, color="ink", pos="center", step=STEP):
    """Lines of text, one below the other; the middle of the block is at height y."""
    y0 = y + step * (len(lines) - 1) / 2
    for k, line in enumerate(lines):
        c.text((x, y0 - k * step), "\\strut " + line, pos=pos, size="footnotesize", color=color, math=False)


def box(c, x0, y0, x1, y1, lines, color="muted", fill="white", ink="ink", width=1.0, step=STEP):
    """A box from (x0, y0) to (x1, y1) with lines of text in the middle."""
    c.rounded_rect(x0, y0, x1, y1, 0.1, color=color, fill=fill, width=width)
    words(c, (x0 + x1) / 2, (y0 + y1) / 2, lines, color=ink, step=step)


def sheet(c, x0, y0, x1, y1, title, lines, rule=0.62):
    """A sheet of paper with a cut corner, a title and lines of text."""
    k = 0.3
    c.polygon([(x0, y0), (x1, y0), (x1, y1 - k), (x1 - k, y1), (x0, y1)], color="muted", width=1.0, fill="white")
    c.polygon([(x1 - k, y1), (x1 - k, y1 - k), (x1, y1 - k)], color="muted", width=0.8, fill="white")
    c.text((x0 + 0.15, y1 - 0.32), "\\strut " + title, pos="right", size="footnotesize", math=False)
    c.segment((x0 + 0.15, y1 - rule), (x1 - 0.15, y1 - rule), color="muted", width=0.6)
    words(c, (x0 + x1) / 2, (y0 + y1 - rule) / 2, lines)


def arrow(c, p, q, color="muted", width=1.0, dash="solid"):
    c.segment(p, q, color=color, width=width, dash=dash, arrow="->")
