"""C1, Chapter 6, fig:opening-plate. Two bowls of cut cucumber. The salt stays outside, the water comes out of the cells, and the bowl goes wet. A drawing of our own, not to scale."""

import numpy as np

from _c1_kit import inches
from bhb.figlib import FULL, figure, tint
from _c1_06 import SOLUTE, WATER, crooked, water


CODE = "C1"


def ellipse(cx, cy, a, b, n=72):
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return np.stack([cx + a * np.cos(t), cy + b * np.sin(t)], axis=1)


def bowl(c, x):
    """A glass bowl cut open, with its rim at y = 1.45."""
    t = np.linspace(np.pi, 2 * np.pi, 48)
    c.polyline(np.stack([x + 1.15 * np.cos(t), 1.45 + 0.92 * np.sin(t)], axis=1), color="ink", width=1.6)


def slice_disc(c, x, y, a, thick, droop=0.0, turn=0.0):
    """A cucumber slice seen from the side and above: a pale top with a few seeds, and its rim below."""
    b = 0.36 * a

    def put(p, q, drop=0.0):
        u, v = p, q - droop * (p / a) ** 2 - drop
        r = np.radians(turn)
        return x + u * np.cos(r) - v * np.sin(r), y + u * np.sin(r) + v * np.cos(r)
    top = [put(a * np.cos(t), b * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 48, endpoint=False)]
    low = [put(a * np.cos(t), b * np.sin(t), thick) for t in np.linspace(np.pi, 2 * np.pi, 24)]
    c.polygon([put(-a, 0)] + low + [put(a, 0)], fill=tint("plastid", 0.35), color="plastid", width=0.9)
    c.polygon(top, fill=tint("plastid", 0.8), color="plastid", width=0.9)
    for k in range(6):
        t = np.pi * k / 3 + 0.3
        c.point(put(0.45 * a * np.cos(t), 0.45 * b * np.sin(t)), color="muted", r=0.9)


@figure("c1-06-opening-plate", size=(5.3, 2.35),
        alt="Two bowls of cut cucumber side by side. The left bowl, just cut, is dry with firm round slices. The right bowl, an hour after salt, holds limp thin slices in a pool of water, with salt grains on the slices and a crooked arrow marked water out.")
def opening_plate(c):
    inches(c, 5.3, 2.35)
    left, right = 1.2, 3.86
    # Just cut: thick, stiff slices in a dry bowl.
    for dx, y, turn in ((-0.28, 1.0, 12), (0.3, 0.98, -8), (0.02, 1.18, 3), (-0.5, 1.42, -6), (0.5, 1.4, 10), (0, 1.58, -4)):
        slice_disc(c, left + dx, y, 0.4, 0.13, turn=turn)
    bowl(c, left)
    c.text((left, 0.22), "just cut: firm and dry", pos="center")
    # An hour after the salt: thin, limp slices in a pool of water.
    level = 1.12
    t = np.linspace(np.pi + np.arcsin((1.45 - level) / 0.92), 2 * np.pi - np.arcsin((1.45 - level) / 0.92), 40)
    c.polygon(np.stack([right + 1.15 * np.cos(t), 1.45 + 0.92 * np.sin(t)], axis=1), fill=tint(WATER, 0.45), color=WATER,
              width=0.8)
    for dx, y, turn in ((-0.42, 1.12, 8), (0.42, 1.1, -10), (0.0, 1.24, 2)):
        slice_disc(c, right + dx, y, 0.38, 0.04, droop=0.12, turn=turn)
    bowl(c, right)
    for dx, dy in ((-0.62, 1.22), (-0.45, 1.18), (-0.3, 1.24), (-0.12, 1.29), (0.05, 1.23), (0.16, 1.3), (0.38, 1.17), (0.55, 1.12)):
        c.polygon(ellipse(right + dx, dy, 0.03, 0.03, 4), fill=tint(SOLUTE, 0.3), color=SOLUTE, width=0.6)
    c.segment((right + 0.16, 1.32), (right + 0.3, 1.74), color="muted", width=0.5)
    c.text((right + 0.3, 1.74), "salt", pos="above", gap=1.5, color=SOLUTE)
    # The water leaves a cell for the pool: the key move, marked in the accent.
    crooked(c, (right - 0.2, 1.14), (right - 0.2, 0.68), color="accent", amp=0.035, waves=3, width=1.3)
    c.segment((right - 0.24, 0.92), (right - 0.62, 1.74), color="muted", width=0.5)
    c.text((right - 0.62, 1.74), "water out", pos="above", gap=1.5, color="accent")
    c.text((right + 0.26, 0.76), "pool of water", pos="center", color="ink")
    c.text((right, 0.22), "an hour after salt: limp and wet", pos="center")
