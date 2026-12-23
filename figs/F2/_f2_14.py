"""Helpers shared by the figures of F2, Chapter 14, "Acids and bases"."""

CODE = "F2"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def water(c, x, y, s=1.0, hydronium=False, label=None, color="ink"):
    """A schematic water molecule centred at (x, y): a large O with two small H. If `hydronium`, add a third H.
    `label` places a charge or name below."""
    c.circle((x, y), 0.26 * s, color=color, width=0.9, fill="light")
    c.text((x, y), "O", pos="center", size="footnotesize", color=color)
    hs = [(-0.34, 0.26), (0.34, 0.26)]
    if hydronium:
        hs.append((0.0, -0.40))
    for dx, dy in hs:
        c.path([(x, y), (x + dx * s, y + dy * s)], color=color, width=0.7)
        c.circle((x + dx * s, y + dy * s), 0.12 * s, color=color, width=0.7, fill="white")
        c.text((x + dx * s, y + dy * s), "H", pos="center", size="scriptsize", color=color)
    if label:
        c.label((x, y - 0.62 * s), label, pos="center", size="footnotesize", color=color)


def proton(c, x, y, r=0.13, color="accent"):
    """A small circle marked H+ for a proton on the move."""
    c.circle((x, y), r, color=color, width=0.8, fill="white")
    c.text((x, y), "H+", pos="center", size="scriptsize", color=color)


def beaker(c, x, y, half=0.9, height=1.4, color="ink", width=0.9):
    """A beaker with its base centred at (x, y). Returns the inside box (x0, y0, x1, y1)."""
    x0, x1 = x - half, x + half
    y1 = y + height
    c.path([(x0, y1), (x0, y), (x1, y), (x1, y1)], color=color, width=width)
    return x0, y, x1, y1
