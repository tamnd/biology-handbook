"""Helpers shared by the figures of E1, Chapter 1, "What changes"."""

import math

from bhb.figlib import tint

CODE = "E1"
TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
BROWN = tint("ink", 0.45)  # the brown coat of a hare, drawn in grey


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def words(c, p, text, **kw):
    """A label that stands on the same line as its neighbours, whatever letters it has."""
    c.text(p, "\\strut " + text, pos="center", **kw)


def oval(x, y, a, b, turn=0.0, n=24):
    """The points of an ellipse with half axes a and b, turned by `turn` degrees."""
    t = math.radians(turn)
    out = []
    for k in range(n):
        s = 2 * math.pi * k / n
        p, q = a * math.cos(s), b * math.sin(s)
        out.append((x + p * math.cos(t) - q * math.sin(t), y + p * math.sin(t) + q * math.cos(t)))
    return out


def ladybird(c, x, y, r=0.4, black=False, faded=False):
    """A two-spot ladybird from above, head up. The red form is red with one black spot on each wing case; the black
    form is black with two red spots on each wing case. A faded beetle is a dead one: an outline with no fill."""
    body, spot = ("ink", "accent") if black else ("accent", "ink")
    edge = "muted" if faded else "ink"
    if not faded:
        for side in (-1, 1):
            for dy, out in ((0.5, 1.22), (0.0, 1.3), (-0.5, 1.22)):
                c.segment((x + side * 0.7 * r, y + dy * r), (x + side * out * r, y + (dy * 1.35) * r), color="ink",
                          width=0.6)
    c.spline(oval(x, y + 0.95 * r, 0.52 * r, 0.42 * r), color=edge, width=0.6, closed=True,
             fill="white" if faded else "ink")
    c.circle((x, y), r, color=edge, width=0.6, fill="white" if faded else body)
    c.segment((x, y + r), (x, y - r), color=edge if faded or not black else "white", width=0.5)
    if black:
        spots = [(0.46, 0.38, 0.27), (0.38, -0.42, 0.17)]
    else:
        spots = [(0.45, 0.0, 0.25)]
    for dx, dy, q in spots:
        for side in (-1, 1):
            c.circle((x + side * dx * r, y + dy * r), q * r, color=edge if faded else None, width=0.5,
                     fill="white" if faded else spot)


def herd(c, x0, y0, blacks, total, cols, dx=1.0, dy=1.1, r=0.36):
    """`total` beetles in rows of `cols`, `blacks` of them black and spread through the rows, from the upper left."""
    order = sorted(range(total), key=lambda k: (k * 7) % total if total % 7 else (k * 5) % total)
    dark = set(order[:blacks])
    for k in range(total):
        ladybird(c, x0 + dx * (k % cols), y0 - dy * (k // cols), r=r, black=k in dark)


HARE = [(-1.0, -0.42), (-1.06, 0.0), (-0.88, 0.36), (-0.45, 0.52), (0.05, 0.46), (0.4, 0.42), (0.58, 0.62),
        (0.8, 0.7), (1.02, 0.58), (1.12, 0.4), (1.0, 0.24), (0.78, 0.18), (0.66, -0.05), (0.62, -0.42), (0.2, -0.5),
        (-0.4, -0.52)]
EAR = [(0.68, 0.62), (0.5, 0.95), (0.42, 1.3), (0.55, 1.36), (0.72, 1.05), (0.82, 0.66)]


def hare(c, x, y, s=0.5, brown=True, width=0.8):
    """A sitting hare from the side, facing right, on a body about 2s wide. The two coats differ in fill."""
    fill = BROWN if brown else "white"

    def at(pts, dx=0.0):
        return [(x + s * (a + dx), y + s * b) for a, b in pts]
    c.spline(at(EAR, 0.16), color="ink", width=width, closed=True, fill=fill)
    c.spline(at(HARE), color="ink", width=width, closed=True, fill=fill)
    c.spline(at(EAR), color="ink", width=width, closed=True, fill=fill)
    c.circle((x + 0.88 * s, y + 0.5 * s), 0.06 * s, color=None, fill="ink")
    c.circle((x - 1.05 * s, y - 0.12 * s), 0.16 * s, color="ink", width=0.6 * width, fill="white")
    c.segment((x + 0.32 * s, y - 0.5 * s), (x + 0.8 * s, y - 0.5 * s), color="ink", width=1.4 * width)
    c.segment((x - 0.7 * s, y - 0.52 * s), (x - 0.1 * s, y - 0.52 * s), color="ink", width=1.4 * width)


def moth(c, x, y, s=0.5, fill="white", spots=0, edge="ink", width=0.8):
    """A resting moth from above: two fore wings that meet over the body, head up. `spots` pale spots on a wing."""
    for side in (-1, 1):
        wing = [(0.05, 0.55), (0.45, 0.35), (0.95, -0.35), (0.72, -0.62), (0.3, -0.6), (0.05, -0.45)]
        c.polygon([(x + side * s * a, y + s * b) for a, b in wing], fill=fill, color=edge, width=width)
        for a, b in [(0.36, 0.1), (0.62, -0.32), (0.3, -0.36)][:spots]:
            c.circle((x + side * s * a, y + s * b), 0.09 * s, color="ink", width=0.4, fill="white")
        c.segment((x + side * 0.03 * s, y + 0.75 * s), (x + side * 0.3 * s, y + 1.02 * s), color=edge, width=0.6)
    c.spline(oval(x, y + 0.08 * s, 0.09 * s, 0.68 * s), color=edge, width=0.6, closed=True, fill="ink")


def bar(c, x, y0, y1, width, fill="accent", edge="ink"):
    """An upright bar from y0 to y1, centred on x."""
    c.polygon([(x - width / 2, y0), (x + width / 2, y0), (x + width / 2, y1), (x - width / 2, y1)],
              fill=fill, color=edge, width=0.7)


def mustard(c, x, y, h=1.0, open_flowers=True):
    """A small mustard plant rooted at (x, y): two leaves, and a head of flowers or of closed buds."""
    c.segment((x, y), (x, y + h), color="ink", width=1.0)
    for side, at in ((-1, 0.3), (1, 0.45)):
        c.spline(oval(x + side * 0.22 * h, y + (at + 0.07) * h, 0.22 * h, 0.075 * h, turn=side * 22), color="ink",
                 width=0.7, closed=True, fill=tint("ink", 0.8))
    for a, b in ((-0.13, 0.98), (0.13, 0.98), (0.0, 1.1)):
        px, py = x + a * h, y + b * h
        if open_flowers:
            for t in (45, 135, 225, 315):
                c.circle((px + 0.055 * h * math.cos(math.radians(t)), py + 0.055 * h * math.sin(math.radians(t))),
                         0.05 * h, color="ink", width=0.5, fill=tint("series2", 0.4))
        else:
            c.spline(oval(px, py, 0.04 * h, 0.07 * h), color="ink", width=0.6, closed=True, fill="white")


def leaf(c, x, y, h=1.0, fill=None):
    """A simple leaf with its stalk down, from y to y + h."""
    c.spline([(x, y + 0.18 * h), (x + 0.24 * h, y + 0.45 * h), (x + 0.16 * h, y + 0.78 * h), (x, y + h),
              (x - 0.16 * h, y + 0.78 * h), (x - 0.24 * h, y + 0.45 * h)], color="ink", width=0.8, closed=True,
             fill=fill or tint("ink", 0.8))
    c.segment((x, y), (x, y + 0.9 * h), color="ink", width=0.8)
    for t in (0.38, 0.55, 0.7):
        for side in (-1, 1):
            c.segment((x, y + t * h), (x + side * 0.13 * h, y + (t + 0.1) * h), color="ink", width=0.5)
