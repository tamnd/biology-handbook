"""C1, Chapter 6, fig:opening-plate. Two bowls of cut cucumber. The salt stays outside, the water comes out of the cells, and the bowl goes wet. A drawing of our own, not to scale."""

import numpy as np

from bhb.figlib import FULL, figure, tint

from _c1_06 import SOLUTE, WATER, crooked

CODE = "C1"


def ellipse(cx, cy, a, b, n=72):
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return np.stack([cx + a * np.cos(t), cy + b * np.sin(t)], axis=1)


def slice_disc(c, cx, cy, a, b):
    """A cucumber slice: a pale ring with a few seeds."""
    c.polygon(ellipse(cx, cy, a, b), fill=tint("light", 0.3), color="muted")
    c.polygon(ellipse(cx, cy, a * 0.72, b * 0.72), color="muted", width=0.6)
    for ang in (90, 210, 330):
        p = (cx + a * 0.4 * np.cos(np.radians(ang)), cy + b * 0.4 * np.sin(np.radians(ang)))
        c.point(p, color="muted", r=1.2)


def bowl(c, cx):
    t = np.linspace(np.pi, 2 * np.pi, 48)
    pts = np.stack([cx + 4.3 * np.cos(t), 0.3 + 2.4 * np.sin(t)], axis=1)
    c.polyline(pts, color="ink", width=1.3)
    c.segment((cx - 4.3, 0.3), (cx + 4.3, 0.3), color="ink", width=1.3)


@figure("c1-06-opening-plate", size=(FULL, 2.6),
        alt="Two bowls of cut cucumber side by side. The left bowl, just cut, is dry with firm round slices. The right bowl, an hour after salt, holds limp thin slices in a pool of water, with salt grains on the slices and a crooked arrow marked water out.")
def opening_plate(c):
    bowl(c, -5.5)
    bowl(c, 5.5)
    # Left bowl: just cut, firm and dry, slices stacked neatly.
    for i, (dx, dy) in enumerate(((-1.7, -0.6), (1.7, -0.6), (0, -0.2))):
        slice_disc(c, -5.5 + dx, dy, 1.5, 1.5)
    c.text((-5.5, -2.6), "just cut: firm and dry", pos="below")
    # Right bowl: an hour after salt, limp and thin slices in a pool of water.
    c.polygon(np.stack([np.linspace(1.8, 9.2, 30),
                        0.3 - 1.9 * np.sin(np.linspace(0, np.pi, 30))], axis=1),
              fill=tint(WATER, 0.4), color=WATER, width=0.8)
    c.text((5.5, -1.7), "pool of water", pos="center", color=WATER)
    for dx, dy in ((-1.8, -0.1), (1.8, -0.1), (0, 0.35)):
        slice_disc(c, 5.5 + dx, dy, 1.5, 0.78)
    # Salt grains sit on the slices, never inside them.
    rng = np.random.default_rng(6)
    for _ in range(9):
        x = 5.5 + rng.uniform(-2.6, 2.6)
        y = rng.uniform(0.2, 0.9)
        c.polygon(ellipse(x, y, 0.1, 0.1, 4), fill=tint(SOLUTE, 0.3), color=SOLUTE, width=0.6)
    c.label((7.8, 1.0), r"\text{salt}", pos="right", color=SOLUTE, math=False)
    c.text((5.5, -2.6), "an hour after salt: limp and wet", pos="below")
    # The water leaves a cell for the pool: the key move, marked in the accent.
    crooked(c, (5.0, 0.3), (4.4, -1.1), color=WATER, amp=0.18, waves=3)
    c.label((4.2, -0.5), r"\text{water out}", pos="left", color="accent", math=False)
