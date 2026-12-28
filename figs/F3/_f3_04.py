"""Helpers of the figures of F3, Chapter 4, "Chains that turn"."""

import math

import numpy as np
from _f3_kit import Part, chem
from bhb.figlib import tint


def newman(c, at, front, back, r=0.3, far=0.52, words=None, color="accent"):
    """A Newman projection: the front carbon is the dot in the middle, the back one the circle. `front` and `back` are
    the angles of the bonds; words has the letters at the ends, by ("front", 0) and so on."""
    p, words = Part(c, at), words or {}
    for a in back:
        t = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
        p.segment(r * t, far * t, color="muted", width=1.3)
    p.circle((0, 0), r, color="muted", width=1.3, fill="white")
    for a in front:
        t = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
        p.segment((0, 0), far * t, color=color, width=1.5)
    p.point((0, 0), color=color, r=2.2)
    for angles, name in ((front, "front"), (back, "back")):
        for i, a in enumerate(angles):
            if (name, i) in words:
                t = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
                chem(p, (far + 0.11) * t, words[name, i], color=color if name == "front" else "ink")
    return p


def ice(c, p, s=0.3):
    """A block of solid."""
    x, y = p
    d = 0.32 * s
    c.polygon(
        [(x - s / 2, y - s / 2), (x + s / 2, y - s / 2), (x + s / 2, y + s / 2), (x - s / 2, y + s / 2)],
        color="ink",
        width=1.0,
        fill=tint("energy", 0.72),
    )
    c.polygon(
        [
            (x - s / 2, y + s / 2),
            (x + s / 2, y + s / 2),
            (x + s / 2 + d, y + s / 2 + d),
            (x - s / 2 + d, y + s / 2 + d),
        ],
        color="ink",
        width=1.0,
        fill=tint("energy", 0.86),
    )
    c.polygon(
        [
            (x + s / 2, y - s / 2),
            (x + s / 2 + d, y - s / 2 + d),
            (x + s / 2 + d, y + s / 2 + d),
            (x + s / 2, y + s / 2),
        ],
        color="ink",
        width=1.0,
        fill=tint("energy", 0.6),
    )


def drop(c, p, s=0.2):
    """A drop of oil: a round with a point on top."""
    x, y = p
    a = np.linspace(math.radians(150), math.radians(390), 25)
    c.path(
        [(x, y + 2 * s), *[(x + s * math.cos(t), y + s * math.sin(t)) for t in a]],
        color="ink",
        width=1.0,
        fill=tint("energy", 0.55),
        closed=True,
    )
