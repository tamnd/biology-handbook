"""C1, Chapter 6, fig:tonicity-animal. A red blood cell in three waters. It swells and bursts in hypotonic water, keeps its dented disc in isotonic water, and shrinks and crinkles in hypertonic water. The wall-less cell has no defence. A drawing of our own, not to scale."""

import numpy as np
from bhb.figlib import figure, tint
from _c1_06 import WATER, ball, crooked, water

CODE = "C1"

CELL = "energy"      # the red blood cell, the same red as the bio kit


PANELS = 3


def disc(c, p, r, dimple=True):
    """A red blood cell seen flat: a round disc, paler in the middle where it is thin."""
    c.circle(p, r, fill=tint(CELL, 0.4), color=CELL)
    if dimple:
        c.circle(p, 0.42 * r, fill=tint(CELL, 0.62), color=None)


def crenated(c, p, r):
    """A shrunken cell with a spiky, crinkled edge."""
    t = np.linspace(0, 2 * np.pi, 24, endpoint=False)
    rr = r * (1 + 0.2 * (np.arange(24) % 2))
    pts = np.stack([p[0] + rr * np.cos(t), p[1] + rr * np.sin(t)], axis=1)
    c.polygon(pts, fill=tint(CELL, 0.4), color=CELL)


def burst(c, p, r):
    """A cell that has split: a broken ring and its contents leaking out, marked in the accent."""
    t = np.linspace(0.6, 2 * np.pi - 0.35, 40)
    c.path(np.stack([p[0] + r * np.cos(t), p[1] + r * np.sin(t)], axis=1), color="accent", width=1.6)
    for x, y in ((-0.45, 0.3), (-0.1, -0.35), (0.25, 0.25), (0.6, -0.12), (0.95, 0.3), (1.2, -0.1), (1.45, 0.22), (1.55, -0.3)):
        c.circle((p[0] + x * r, p[1] + y * r), 0.12, fill=tint(CELL, 0.4), color="accent")


def waters(c, p, r, inward, angles=(40, 140, 220, 320)):
    for a in angles:
        u = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
        near, far = p + (r + 0.12) * u, p + (r + 0.95) * u
        crooked(c, *((far, near) if inward else (near, far)), color=WATER, amp=0.1, waves=2, width=1.0)


@figure("c1-06-tonicity-animal", size=(4.77, 2.0), ratios=(1.3, 1, 1), panels=3,
        alt="Three red blood cells in a row. Left, in hypotonic water, a cell swollen into a ball with another drawn burst, water arrows pointing in. Middle, in isotonic water, a normal dented disc with equal arrows both ways. Right, in hypertonic water, a shrunken crinkled cell with water arrows pointing out.")
def tonicity_animal(lo, iso, hi):
    lo.view(-3.3, 3.3, -2.2, 2.2)
    iso.view(-2.54, 2.54, -2.2, 2.2)
    hi.view(-2.54, 2.54, -2.2, 2.2)
    # Hypotonic: water in, the cell swells to a ball and bursts (the accent marks the burst).
    disc(lo, (-1.6, 0.1), 1.15, dimple=False)
    waters(lo, np.array([-1.6, 0.1]), 1.15, True)
    burst(lo, (1.35, 0.1), 1.05)
    lo.text((1.35, -1.75), "bursts", pos="center", color="accent")
    lo.caption = "hypotonic: swells, bursts"
    # Isotonic: as much water in as out, the normal dented disc keeps its shape.
    disc(iso, (0.0, 0.1), 1.0)
    waters(iso, np.array([0.0, 0.1]), 1.0, True, (25, 155))
    waters(iso, np.array([0.0, 0.1]), 1.0, False, (-25, 205))
    iso.caption = "isotonic: no change"
    # Hypertonic: water out, the cell shrinks and crinkles.
    crenated(hi, (0.0, 0.1), 0.72)
    waters(hi, np.array([0.0, 0.1]), 0.86, False)
    hi.caption = "hypertonic: shrinks"
