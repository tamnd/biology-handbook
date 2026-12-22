"""C1, Chapter 6, fig:tonicity-animal. A red blood cell in three waters. It swells and bursts in hypotonic water, keeps its dented disc in isotonic water, and shrinks and crinkles in hypertonic water. The wall-less cell has no defence. A drawing of our own, not to scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_06 import WATER, crooked, water

CODE = "C1"

CELL = "energy"      # the red blood cell, the same red as the bio kit


def disc(c, p, r, dimple=True):
    """A red blood cell seen flat: a round disc, paler in the middle where it is thin."""
    c.circle(p, r, fill=tint(CELL, 0.4), color=CELL)
    if dimple:
        c.circle(p, 0.42 * r, fill=tint(CELL, 0.62), color=None)


def crenated(c, p, r):
    """A shrunken cell with a spiky, crinkled edge."""
    t = np.linspace(0, 2 * np.pi, 20, endpoint=False)
    rr = r * (1 + 0.16 * (np.arange(20) % 2))
    pts = np.stack([p[0] + rr * np.cos(t), p[1] + rr * np.sin(t)], axis=1)
    c.polygon(pts, fill=tint(CELL, 0.4), color=CELL)


def burst(c, p, r):
    """A cell that has split: a broken ring and its contents leaking out, marked in the accent."""
    t = np.linspace(0.6, 2 * np.pi - 0.1, 30)
    pts = np.stack([p[0] + r * np.cos(t), p[1] + r * np.sin(t)], axis=1)
    c.path(pts, color="accent", width=1.4)
    rng = np.random.default_rng(5)
    for _ in range(9):
        a = rng.uniform(-0.3, 0.9)
        d = rng.uniform(1.1, 1.9) * r
        c.circle((p[0] + d * np.cos(a), p[1] + d * np.sin(a)), 0.16,
                 fill=tint(CELL, 0.4), color="accent")


def waters_in(c, p, r):
    for a in (40, 140, 220, 320):
        q = (p[0] + 2.4 * np.cos(np.radians(a)), p[1] + 2.4 * np.sin(np.radians(a)))
        s = (p[0] + (r + 0.3) * np.cos(np.radians(a)), p[1] + (r + 0.3) * np.sin(np.radians(a)))
        crooked(c, q, s, color=WATER, amp=0.14, waves=2, width=1.0)


def waters_out(c, p, r):
    for a in (40, 140, 220, 320):
        s = (p[0] + (r + 0.3) * np.cos(np.radians(a)), p[1] + (r + 0.3) * np.sin(np.radians(a)))
        q = (p[0] + 2.4 * np.cos(np.radians(a)), p[1] + 2.4 * np.sin(np.radians(a)))
        crooked(c, s, q, color=WATER, amp=0.14, waves=2, width=1.0)


PANELS = 3


@figure("c1-06-tonicity-animal", size=(4.77, 1.85), panels=3,
        alt="Three red blood cells in a row. Left, in hypotonic water, a cell swollen into a ball with another drawn burst, water arrows pointing in. Middle, in isotonic water, a normal dented disc with equal arrows both ways. Right, in hypertonic water, a shrunken crinkled cell with water arrows pointing out.")
def tonicity_animal(lo, iso, hi):
    # Hypotonic: water in, the cell swells to a ball and bursts (the accent marks the burst).
    disc(lo, (-1.4, 0.2), 1.3, dimple=False)
    waters_in(lo, (-1.4, 0.2), 1.3)
    burst(lo, (1.7, 0.1), 1.0)
    lo.text((1.7, -1.6), "bursts", pos="center", color="accent")
    lo.caption = "hypotonic: swells, bursts"
    # Isotonic: equal both ways, the normal dented disc keeps its shape.
    disc(iso, (0.0, 0.2), 1.3)
    crooked(iso, (-2.2, 0.6), (-1.5, 0.6), color=WATER, amp=0.12, waves=2)
    crooked(iso, (-1.5, -0.2), (-2.2, -0.2), color=WATER, amp=0.12, waves=2)
    crooked(iso, (2.2, 0.6), (1.5, 0.6), color=WATER, amp=0.12, waves=2)
    crooked(iso, (1.5, -0.2), (2.2, -0.2), color=WATER, amp=0.12, waves=2)
    iso.caption = "isotonic: no change"
    # Hypertonic: water out, the cell shrinks and crinkles.
    crenated(hi, (0.0, 0.2), 0.95)
    waters_out(hi, (0.0, 0.2), 0.95)
    hi.caption = "hypertonic: shrinks"
