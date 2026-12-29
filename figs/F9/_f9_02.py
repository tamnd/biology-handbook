"""Helpers shared by the figures of F9, Chapter 2, "Bodies"."""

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


def drop(c, x, y, r, fill, color="ink", width=1.0):
    """A drop of blood with its round part of radius r centred on (x, y)."""
    c.spline([(x, y + 2.1 * r), (x + 0.62 * r, y + 0.85 * r), (x + r, y), (x + 0.7 * r, y - 0.72 * r), (x, y - r),
              (x - 0.7 * r, y - 0.72 * r), (x - r, y), (x - 0.62 * r, y + 0.85 * r)],
             color=color, width=width, closed=True, fill=fill)


def heart_rooms(c, x0=0.5, y0=0.5, wide=2.8, high=2.8, wall=0.8, names=True):
    """The two large rooms as plain boxes with a thick wall between them. Seen from the front: the right side is at
    the left. Returns the middle of each room and the two faces of the wall."""
    xa, xb = x0 + wide, x0 + wide + wall
    rect(c, x0, y0, xa, y0 + high)
    rect(c, xb, y0, xb + wide, y0 + high)
    rect(c, xa, y0 - 0.15, xb, y0 + high + 0.15, fill="muted")
    if names:
        words(c, x0 + wide / 2, y0 + 0.55, ["right side"])
        words(c, xb + wide / 2, y0 + 0.55, ["left side"])
    return x0 + wide / 2, xb + wide / 2, xa, xb


def net(c, x0, x1, y0, y1, width=0.9, left="accent", right="ink", rows=5, cols=9):
    """A net of fine vessels between x0 and x1, with meshes: the left half in the colour of the artery, the right half
    dark. Row k reaches the height y0 + k (y1 - y0) / (rows - 1) at both ends."""
    dx, dy = (x1 - x0) / (cols - 1), (y1 - y0) / (rows - 1)
    mid = (cols - 1) // 2

    def node(i, k):
        lift = 0 if i in (0, cols - 1) else 0.22 * dy * (1 if (i + k) % 2 == 0 else -1)
        return (x0 + i * dx, y0 + k * dy + lift)

    for k in range(rows):
        c.path([node(i, k) for i in range(mid + 1)], color=left, width=width)
        c.path([node(i, k) for i in range(mid, cols)], color=right, width=width)
        for i in range(1, cols - 1):
            if k < rows - 1 and (i + k) % 2 == 0:
                c.segment(node(i, k), node(i, k + 1), color=left if i < mid else right, width=width)
