"""Helpers shared by the figures of F2, Chapter 14, "Acids and bases". All drawings are in inches."""

import math

from bhb.figlib import tint

CODE = "F2"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)

FILL = {"H": "white", "O": "#e3897c", "N": "#93b4e4", "Cl": "#a5cf95", "C": "#b9b9b9"}
SIZE = {"H": 0.085, "O": 0.15, "N": 0.155, "Cl": 0.19, "C": 0.16}


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def molecule(c, x, y, heart, hydrogens, moved=None, s=1.0, letters=True):
    """A heavy atom with its middle at (x, y) and hydrogen atoms at the angles `hydrogens`; the one at the angle
    `moved` is the proton that changes hands. Returns the places of the hydrogen atoms."""
    spots = {}
    for a in hydrogens:
        far = (SIZE[heart] + 0.055) * s
        spots[a] = (x + far * math.cos(math.radians(a)), y + far * math.sin(math.radians(a)))
        hot = a == moved
        c.circle(spots[a], SIZE["H"] * s, fill=tint("accent", 0.75) if hot else "white", color="accent" if hot else "ink",
                 width=1.2 if hot else 0.8)
    c.circle((x, y), SIZE[heart] * s, fill=FILL[heart], width=0.9)
    if letters:
        c.text((x, y), heart)
        for a, p in spots.items():
            c.text((p[0] + 0.02 * math.cos(math.radians(a)), p[1] + 0.02 * math.sin(math.radians(a))), "H",
                   color="accent" if a == moved else "ink")
    return spots


def hop(c, p, q, high=0.22, width=1.4):
    """A curved arrow from p to q, over the two; the proton goes this way."""
    pts = []
    for i in range(31):
        t = i / 30
        pts.append((p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t + high * math.sin(math.pi * t)))
    c.path(pts, color="accent", width=width, arrow="->")


def proton(c, x, y, r=0.15):
    """A small circle marked H+ for a proton on the move."""
    c.circle((x, y), r, color="accent", width=1.0, fill="white")
    c.label((x, y), r"\mathrm{H^+}", color="accent", pos="center")


def ion(c, x, y, sign, r=0.065):
    """A free ion: a small H+ for +1, and a larger negative ion for -1."""
    r = r if sign > 0 else 1.35 * r
    c.circle((x, y), r, fill=tint("energy", 0.35) if sign > 0 else tint("water", 0.35), width=0.8)
    c.segment((x - 0.55 * r, y), (x + 0.55 * r, y), width=0.9)
    if sign > 0:
        c.segment((x, y - 0.55 * r), (x, y + 0.55 * r), width=0.9)


def whole(c, x, y, r=0.065):
    """A whole acid molecule: the proton still joined to its negative partner."""
    c.circle((x - 0.9 * r, y), 1.35 * r, fill=tint("water", 0.35), width=0.8)
    c.circle((x + 1.05 * r, y), r, fill=tint("energy", 0.35), width=0.8)


def beaker(c, x, y, wide, high, full=0.86, fill=tint("water", 0.88)):
    """A beaker of liquid with the middle of its foot at (x, y)."""
    a = wide / 2
    c.polygon([(x - a, y), (x + a, y), (x + a, y + full * high), (x - a, y + full * high)], fill=fill, color=None)
    c.segment((x - a, y + full * high), (x + a, y + full * high), color="water", width=0.8)
    c.path([(x - a - 0.05, y + high), (x - a, y + high - 0.05), (x - a, y), (x + a, y), (x + a, y + high - 0.05),
            (x + a + 0.05, y + high)], width=1.2)


def acid_colour(ph):
    """A colour for a pH value: warm for an acid, white at 7, cool for a base."""
    a, b = ((217, 119, 87), (255, 255, 255)) if ph <= 7 else ((255, 255, 255), (96, 125, 190))
    t = ph / 7 if ph <= 7 else (ph - 7) / 7
    return "#" + "".join(f"{round(p + (q - p) * t):02x}" for p, q in zip(a, b))
