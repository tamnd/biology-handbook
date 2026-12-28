"""Helpers shared by the figures of G1, Chapter 12, "Changed chromosomes"."""

import numpy as np

from bhb.figlib import tint

CODE = "G1"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def hbar(c, x0, x1, y, hw=0.12, colour="ink", fill=None, width=1.0):
    """A chromosome drawn as a horizontal capsule from x0 to x1, centred on the line y."""
    c.rounded_rect(x0, y - hw, x1, y + hw, hw, color=colour, width=width, fill=fill)


def bands(c, xs, y, hw=0.12, colour="ink", width=1.4):
    """Dark cross-bands on a horizontal chromosome: a short vertical stroke at each x in xs."""
    for x in xs:
        c.segment((x, y - hw + 0.015), (x, y + hw - 0.015), color=colour, width=width)


def centromere(c, x, y, colour="ink", r=0.06):
    """The centromere of a chromosome: a filled dot of radius r on the bar."""
    c.circle((x, y), r, color=colour, width=0.8, fill=colour)


def gene_letters(c, pairs, y, pos="above", size="footnotesize", colour="ink"):
    """A row of gene letters: pairs is a list of (x, letter)."""
    dy = 0.2 if pos == "above" else -0.2
    for x, letter in pairs:
        c.text((x, y + dy), letter, pos=pos, size=size, color=colour)


def fly(c, x, y, eye="round", s=1.0):
    """A fruit fly seen from above. eye="round" draws a large round red eye; eye="slit" draws a narrow Bar eye."""
    c.spline([(x, y - 0.52 * s), (x + 0.17 * s, y - 0.22 * s), (x + 0.15 * s, y + 0.18 * s),
              (x, y + 0.32 * s), (x - 0.15 * s, y + 0.18 * s), (x - 0.17 * s, y - 0.22 * s)],
             color="ink", width=1.0, closed=True, fill=tint("ink", 0.72))
    c.spline([(x + 0.02 * s, y + 0.06 * s), (x + 0.42 * s, y + 0.14 * s), (x + 0.46 * s, y - 0.22 * s),
              (x + 0.1 * s, y - 0.14 * s)], color="muted", width=0.8, closed=True, fill="white")
    c.spline([(x - 0.02 * s, y + 0.06 * s), (x - 0.42 * s, y + 0.14 * s), (x - 0.46 * s, y - 0.22 * s),
              (x - 0.1 * s, y - 0.14 * s)], color="muted", width=0.8, closed=True, fill="white")
    c.circle((x, y + 0.42 * s), 0.13 * s, color="ink", width=1.0, fill="white")
    if eye == "slit":
        for dx in (-0.09 * s, 0.09 * s):
            c.rounded_rect(x + dx - 0.018 * s, y + 0.40 * s, x + dx + 0.018 * s, y + 0.52 * s,
                           0.018 * s, color="ink", width=0.8, fill="accent")
    else:
        c.circle((x - 0.09 * s, y + 0.46 * s), 0.07 * s, color="ink", width=0.8, fill="accent")
        c.circle((x + 0.09 * s, y + 0.46 * s), 0.07 * s, color="ink", width=0.8, fill="accent")


def tick(c, x, y, ok=True, s=0.12):
    """A tick (ok) or a cross (not ok) mark centred at (x, y)."""
    if ok:
        c.path([(x - s, y), (x - 0.3 * s, y - 0.7 * s), (x + s, y + 0.8 * s)], color="ink", width=1.3)
    else:
        c.segment((x - s, y - s), (x + s, y + s), color="ink", width=1.3)
        c.segment((x - s, y + s), (x + s, y - s), color="ink", width=1.3)


def tube(c, pts, hw, fill="white", colour="ink", edge=0.022):
    """A chromosome of half width hw that follows the points pts, with round ends."""
    c.spline(pts, color=colour, real=2 * hw, cap="round")
    c.spline(pts, color=fill, real=2 * (hw - edge), cap="round")


def looped(c, x0, xa, xb, x1, y, hw, up=1, r=0.24, fill="white", loop=None):
    """A horizontal chromosome from x0 to x1 whose stretch between xa and xb bulges out as a round loop of the
    radius r, up (up=1) or down (up=-1). loop is the colour of the stretch in the loop."""
    xm = (xa + xb) / 2
    a = np.radians(np.linspace(232, -52, 25))
    ring = [(xm + r * np.cos(t), y + up * (1.05 * r + r * np.sin(t))) for t in a]
    left = [(x0, y), ((x0 + xa) / 2, y), (xa - 0.12, y)]
    right = [(xb + 0.12, y), ((xb + x1) / 2, y), (x1, y)]
    c.spline(left + ring + right, color="ink", real=2 * hw, cap="round")
    c.spline(left + ring + right, color=fill, real=2 * hw - 0.044, cap="round")
    if loop:
        c.spline(ring, color=loop, real=2 * hw - 0.044)


def inversion_loop(c, x, y, r, arm, g, colours=("ink", "accent"), width=1.6):
    """The pairing of a normal and an inverted chromosome. The axis of the arms is at y, the ring of radius r stands
    on it at x, the arms reach arm to each side, and the two chromosomes lie 2 g apart. The normal one goes round the
    ring clockwise; the inverted one crosses over itself at the foot of the ring and goes round the other way, so the
    genes of the reversed stretch meet."""
    oy = y + g + 0.9 * r
    th = np.degrees(np.arccos(0.9))
    b = r * np.sin(np.radians(th))
    out = [(x + r * np.cos(np.radians(a)), oy + r * np.sin(np.radians(a))) for a in np.linspace(270 - th, -90 + th, 40)]
    c.path([(x - arm, y + g), (x - b, y + g), *out, (x + b, y + g), (x + arm, y + g)], color=colours[0], width=width)
    q = r - 2 * g
    inn = [(x + q * np.cos(np.radians(a)), oy + q * np.sin(np.radians(a))) for a in np.linspace(-90 + th, 270 - th, 40)]
    c.path([(x - arm, y - g), (x - b, y - g), *inn, (x + b, y - g), (x + arm, y - g)], color=colours[1], width=width)
    return oy


def cross_of_four(c, x, y, arms, hw, g, dark, lite):
    """The four chromosomes of a translocation heterozygote paired in a cross round the break point (x, y). Each one
    is bent at the break point and lies along two arms: the two normal ones across the cross from each other, the two
    translocated ones across the other way. arms holds the lengths up, right, down and left."""
    up, right, down, left = arms
    for sx, sy, h, v, kh, kv in ((1, 1, right, up, dark, dark), (-1, -1, left, down, lite, lite),
                                 (-1, 1, left, up, lite, dark), (1, -1, right, down, dark, lite)):
        k = (x + sx * g, y + sy * g)
        pv, ph = (k[0], y + sy * v), (x + sx * h, k[1])
        kw = dict(width=0.4, real=2 * hw, cap="round")
        inner = dict(width=0.3, real=2 * hw - 0.044, cap="round")
        c.spline([pv, k], color="ink", **kw)
        c.spline([k, ph], color="ink", **kw)
        c.spline([k, ph], color=kh, **inner)
        c.spline([pv, k], color=kv, **inner)


def block(c, x0, x1, y, hw, fill):
    """A stretch of a horizontal chromosome with straight ends, from x0 to x1, in its own colour."""
    c.polygon([(x0, y - hw), (x1, y - hw), (x1, y + hw), (x0, y + hw)], fill=fill, color="ink", width=0.8)
