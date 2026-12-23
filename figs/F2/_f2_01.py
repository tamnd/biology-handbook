"""Helpers shared by the figures of F2, Chapter 1, "The elements of life"."""

import math

import numpy as np

from bhb.figlib import tint

CODE = "F2"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


# ---------------------------------------------------------------------------------------- nuclei and clouds

def nucleus(c, cx, cy, protons, neutrons, r=0.34, spread=0.78):
    """A little cluster of protons (accent) and neutrons (muted), packed by the sunflower rule, centred at (cx, cy).
    r is the radius of one particle; the cluster grows as the square root of the count. Returns the cluster radius."""
    n = protons + neutrons
    kinds = ["p"] * protons + ["n"] * neutrons
    gold = math.pi * (3 - math.sqrt(5))
    step = r * spread * 2.0
    rad = 0.0
    spots = []
    for i in range(n):
        d = step * math.sqrt(i + 0.5)
        a = i * gold
        spots.append((cx + d * math.cos(a), cy + d * math.sin(a)))
        rad = max(rad, d)
    # draw far particles first so near ones sit on top
    order = sorted(range(n), key=lambda i: -(spots[i][0] ** 2 + spots[i][1] ** 2))
    for i in order:
        x, y = spots[i]
        if kinds[i] == "p":
            c.circle((x, y), r, fill=tint("accent", 0.65), color="ink", width=0.5)
        else:
            c.circle((x, y), r, fill=tint("muted", 0.55), color="ink", width=0.5)
    return rad + r


def cloud(c, cx, cy, radius, seed=0, dots=240, size=0.7, color="signal"):
    """A faint stippled haze for the electron cloud: dots that crowd near the centre and thin out, inside `radius`."""
    rng = np.random.default_rng(seed)
    d = np.abs(rng.normal(0.0, radius * 0.42, dots * 2))
    d = d[d < radius][:dots]
    a = rng.uniform(0, 2 * math.pi, len(d))
    pts = np.stack([cx + d * np.cos(a), cy + d * np.sin(a)], axis=1)
    c.stipple(pts, size=size, color=color, least=0.2)


def proton_legend(c, x, y):
    """A small key: a proton and a neutron with their words, drawn at (x, y) going down."""
    c.circle((x, y), 0.34, fill=tint("accent", 0.65), color="ink", width=0.5)
    c.text((x + 0.55, y), "proton, charge +1", pos="right", size="footnotesize")
    c.circle((x, y - 0.9), 0.34, fill=tint("muted", 0.55), color="ink", width=0.5)
    c.text((x + 0.55, y - 0.9), "neutron, no charge", pos="right", size="footnotesize")
