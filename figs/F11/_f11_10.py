"""Helpers shared by the figures of F11, Chapter 10, "Whose biodiversity?". The drawings are laid out in inches."""

import math

from bhb.figlib import tint

CODE = "F11"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
SIZE = "footnotesize"      # the kit raises it to 9 pt
LINE = 0.165               # inches from one line of words to the next


def hx(h):
    """A colour RRGGBB in the form that the drawing program takes as a fill."""
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return f"{{rgb,255:red,{r};green,{g};blue,{b}}}"


PAPER = hx("FBFAF6")
GROUND = hx("F0E4CD")


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def words(c, x, y, lines, pos="right", color="ink", step=LINE):
    """Lines of words under each other; the first stands at height y."""
    for k, line in enumerate((lines,) if isinstance(lines, str) else lines):
        c.text((x, y - k * step), line, pos=pos, size=SIZE, color=color)


def mid(c, x, y, lines, color="ink", step=LINE):
    """Lines of words in the middle of the point (x, y)."""
    lines = (lines,) if isinstance(lines, str) else lines
    words(c, x, y + (len(lines) - 1) * step / 2, lines, pos="center", color=color, step=step)


def box(c, x0, y0, x1, y1, fill=None, color="ink", width=1.0, dash="solid"):
    """A rectangle with square corners."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=color, width=width, fill=fill, dash=dash)


def oval(x, y, rx, ry, turn=0.0, n=40):
    """The points of an oval, turned by `turn` degrees."""
    t = math.radians(turn)
    pts = []
    for k in range(n):
        a = 2 * math.pi * k / n
        p, q = rx * math.cos(a), ry * math.sin(a)
        pts.append((x + p * math.cos(t) - q * math.sin(t), y + p * math.sin(t) + q * math.cos(t)))
    return pts


# ------------------------------------------------------------------------------------------ small drawings
def stem(c, x, y, h, r, spines=False):
    """One thick upright stem with its ribs, foot at y."""
    c.rounded_rect(x - r, y, x + r, y + h, r, color="ink", width=0.8, fill=tint("series3", 0.62))
    for d in (-0.45, 0.0, 0.45):
        c.segment((x + d * r, y + 0.05 * h + 0.02), (x + d * r, y + h - 0.6 * r), color="series3", width=0.6)
    if spines:
        n = int((h - 1.2 * r) / 0.075)
        for k in range(n):
            u = y + 0.5 * r + 0.075 * k
            for d in (-0.72, -0.22, 0.22, 0.72):
                c.segment((x + d * r, u), (x + d * r + (0.03 if d > 0 else -0.03), u + 0.022), color="ink", width=0.5)


def hoodia(c, x, y, s=1.0, flower=True):
    """A low plant of thick upright stems with one flat flower. No place is drawn, and none is meant."""
    for dx, h, r in ((-0.27, 0.42, 0.06), (0.26, 0.5, 0.06), (-0.13, 0.68, 0.068), (0.13, 0.62, 0.066), (0.0, 0.52, 0.068)):
        stem(c, x + dx * s, y, h * s, r * s, spines=s > 1)
    if flower:
        c.path(oval(x + 0.17 * s, y + 0.64 * s, 0.15 * s, 0.11 * s, -12), closed=True, color="ink", width=0.8,
               fill=hx("DFB29C"))
        c.path(oval(x + 0.17 * s, y + 0.64 * s, 0.035 * s, 0.027 * s), closed=True, color="ink", width=0.7,
               fill=hx("8A4F3C"))


def leaf(c, x, y, s=1.0):
    """A leaf on its stalk, tip up."""
    c.spline([(x, y - 0.22 * s), (x - 0.13 * s, y - 0.05 * s), (x - 0.1 * s, y + 0.12 * s), (x, y + 0.27 * s),
              (x + 0.1 * s, y + 0.12 * s), (x + 0.13 * s, y - 0.05 * s)], closed=True, color="ink", width=0.9,
             fill=tint("series3", 0.62))
    c.segment((x, y - 0.33 * s), (x, y + 0.2 * s), color="series3", width=0.9)
    for k in (-0.1, 0.0, 0.1):
        for d in (-1, 1):
            c.segment((x, y + k * s), (x + d * 0.07 * s, y + (k + 0.06) * s), color="series3", width=0.6)


def sheet(c, x, y, s=1.0, lines=3):
    """A sheet of paper with grey lines, its middle at (x, y)."""
    box(c, x - 0.16 * s, y - 0.2 * s, x + 0.16 * s, y + 0.2 * s, fill="white", width=0.9)
    for k in range(lines):
        h = y + (0.11 - 0.1 * k) * s
        c.segment((x - 0.1 * s, h), (x + 0.1 * s, h), color="muted", width=0.8)


def store(c, x, y, s=1.0):
    """A round store of data, its middle at (x, y)."""
    r, e, h = 0.24 * s, 0.07 * s, 0.17 * s
    low = [(x + r * math.cos(a), y - h + e * math.sin(a)) for a in [math.pi + math.pi * k / 20 for k in range(21)]]
    c.path([(x - r, y + h)] + low + [(x + r, y + h)], color="ink", width=1.0, fill="white")
    c.path(oval(x, y + h, r, e), closed=True, color="ink", width=1.0, fill=tint("ink", 0.85))
    for d in (0.02,):
        c.path([(x + r * math.cos(a), y + d * s + e * math.sin(a)) for a in
                [math.pi + math.pi * k / 20 for k in range(21)]], color="muted", width=0.8)


def door(c, x, y, s=1.0):
    """A door that stands open, its foot at y."""
    box(c, x - 0.14 * s, y, x + 0.14 * s, y + 0.42 * s, fill=tint("ink", 0.8), width=1.0)
    c.path([(x - 0.14 * s, y), (x + 0.04 * s, y - 0.06 * s), (x + 0.04 * s, y + 0.37 * s), (x - 0.14 * s, y + 0.42 * s)],
           closed=True, color="ink", width=1.0, fill="white")
    c.circle((x, y + 0.16 * s), 0.014 * s, color="ink", width=0.6, fill="ink")
