"""Helpers shared by the figures of G1, Chapter 1, "Like and unlike"."""

import math

CODE = "G1"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007). A smaller width would shrink the labels below 9 point."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def flower(c, x, y, r=0.3, colour="ink", filled=False):
    """A small five-petal flower centred at (x, y). A filled flower stands for the coloured form, an open one for
    the white form."""
    for a in range(0, 360, 72):
        px = x + r * math.cos(math.radians(a + 90))
        py = y + r * math.sin(math.radians(a + 90))
        fill = colour if filled else "white"
        c.circle((px, py), r * 0.5, color=colour, width=1.0, fill=fill)
    c.circle((x, y), r * 0.34, color=colour, width=1.0, fill=colour if filled else "white")


def plant(c, x, y, colour="ink", filled=False, h=0.9):
    """A flower on a short stem, rooted at (x, y)."""
    c.segment((x, y), (x, y + h), color="muted", width=1.2)
    c.segment((x, y + h * 0.45), (x - 0.22, y + h * 0.62), color="muted", width=1.0)
    c.segment((x, y + h * 0.55), (x + 0.22, y + h * 0.72), color="muted", width=1.0)
    flower(c, x, y + h + 0.28, r=0.26, colour=colour, filled=filled)


def bar(c, x, y0, y1, width, fill="accent", edge="ink"):
    """A vertical bar from y0 to y1, centred on x."""
    c.polygon([(x - width / 2, y0), (x + width / 2, y0), (x + width / 2, y1), (x - width / 2, y1)],
              fill=fill, color=edge, width=0.8)


def common_flower(c, x, y, s=0.26, colour="ink"):
    """The common snapdragon: a flower with a left and a right half that mirror each other, drawn as two upper lobes
    and three lower lobes about a faint vertical axis."""
    c.segment((x, y + 1.15 * s), (x, y - 1.15 * s), color="light", width=0.5)
    c.circle((x - 0.45 * s, y + 0.55 * s), 0.5 * s, color=colour, width=1.0, fill="white")
    c.circle((x + 0.45 * s, y + 0.55 * s), 0.5 * s, color=colour, width=1.0, fill="white")
    c.circle((x - 0.62 * s, y - 0.4 * s), 0.45 * s, color=colour, width=1.0, fill="white")
    c.circle((x, y - 0.62 * s), 0.45 * s, color=colour, width=1.0, fill="white")
    c.circle((x + 0.62 * s, y - 0.4 * s), 0.45 * s, color=colour, width=1.0, fill="white")
    c.circle((x, y), 0.3 * s, color=colour, width=1.0, fill=colour)


def peloric_flower(c, x, y, s=0.26, colour="ink", filled=False):
    """The peloric snapdragon: a regular star of five equal petals set round the centre, with no left or right."""
    f = colour if filled else "white"
    for a in range(0, 360, 72):
        px = x + s * math.cos(math.radians(a + 90))
        py = y + s * math.sin(math.radians(a + 90))
        c.circle((px, py), 0.55 * s, color=colour, width=1.0, fill=f)
    c.circle((x, y), 0.4 * s, color=colour, width=1.0, fill=f)


def bean(c, x, y, length=0.5, height=0.28, colour="ink", fill=None):
    """A single bean, an oval lying flat, centred at (x, y)."""
    a, b = length / 2, height / 2
    pts = [(x + a * math.cos(math.radians(t)), y + b * math.sin(math.radians(t))) for t in range(0, 360, 20)]
    c.spline(pts, color=colour, width=1.0, closed=True, fill=fill)


def tag(c, x, y, s=0.16, colour="ink"):
    """A small luggage tag, the picture of one unit of heredity."""
    c.rounded_rect(x - s, y - 0.58 * s, x + s, y + 0.58 * s, 0.22 * s, color=colour, width=1.0)
    c.circle((x - 0.68 * s, y), 0.13 * s, color=colour, width=0.8)
    c.segment((x - 0.3 * s, y), (x + 0.6 * s, y), color=colour, width=0.6)
