"""C1, Chapter 11, fig:lab-setup. The same block of onion from each bulb, three warm treatments and a cold control,
and a phone over a slide to look. A drawing of our own, not to scale."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from bhb.figlib.bio import not_to_scale
from _c1_11 import MATRIX, PORE, box, lead

CODE = "C1"

CUPS = [("water", "water"), ("baking soda", "water"), ("lemon", "water"), ("cold", "water")]
WATER, FLESH = "water", "plastid"


@figure("c1-11-lab-setup", size=(5.2, 2.2), aspect="equal",
        alt="Three scenes, not to scale. Left, an onion with a wedge cut out and a small block of the soft inner "
            "flesh marked. Middle, four cups on a tray, labelled water, water with baking soda, water with lemon, "
            "and cold, each holding a block of flesh. Right, a phone with a clip lens over a slide that holds a smear "
            "of cells in a drop of water.")
def lab_setup(c):
    inches(c, 5.2, 2.2)
    # Left: an onion with a wedge cut out, and the block of soft flesh.
    at = np.array([0.72, 1.12])
    body = shape.blob(0.56, 0.5)
    neck = shape.tube(np.array([(0.0, 0.36), (0.0, 0.52), (0.01, 0.66), (-0.01, 0.82)]), np.array([0.5, 0.24, 0.12, 0.1]))
    skin = shape.resample(shape.union([body, neck], 0.06), step=0.02)
    turn = np.degrees(np.arctan2(skin[:, 1], skin[:, 0]))
    first = int(np.argmin(np.where(turn > 30, turn, 999)))
    skin = np.roll(skin, -first, axis=0)
    turn = np.roll(turn, -first)
    keep = skin[np.abs(turn) > 30] + at
    tip = at + [0.02, 0]
    c.polygon(np.vstack([[tip], keep]), fill=tint(MATRIX, 0.7), color="ink", width=1.2)
    for r in (0.14, 0.24, 0.34, 0.44):
        u = np.radians(np.linspace(36, 324, 80))
        c.polyline(np.stack([at[0] + r * np.cos(u), at[1] + 0.9 * r * np.sin(u)], axis=1), color=MATRIX, width=0.8)
    for k in range(5):
        x = at[0] + 0.04 * (k - 2)
        c.segment((x, at[1] - 0.5), (x + 0.02 * (k - 2), at[1] - 0.6), color="muted", width=0.7)
    box(c, 1.02, 1.04, 1.18, 1.2, fill=tint("accent", 0.5), color="accent", width=1.0)
    lead(c, (0.95, 0.4), (1.1, 1.02))
    lines(c, (0.8, 0.4), r"a block of the\\soft flesh", pos="below", gap=1)
    # Middle: four cups on a tray.
    c.rounded_rect(1.62, 0.66, 3.66, 0.74, 0.03, fill=tint("ink", 0.7), color="ink", width=0.8)
    for k, words in enumerate(("water", r"with\\soda", r"with\\lemon", "cold")):
        x = 1.88 + 0.505 * k
        c.polygon([(x - 0.13, 0.75), (x + 0.13, 0.75), (x + 0.176, 1.1), (x - 0.176, 1.1)], fill=tint(PORE, 0.75), color=None)
        c.path([(x - 0.19, 1.2), (x - 0.13, 0.75), (x + 0.13, 0.75), (x + 0.19, 1.2)], color="ink", width=1.2)
        c.segment((x - 0.176, 1.1), (x + 0.176, 1.1), color=PORE, width=0.9)
        box(c, x - 0.065, 0.78, x + 0.065, 0.91, fill=tint("accent", 0.5), color="accent", width=0.9)
        lines(c, (x, 0.6), words, pos="below", gap=0)
        if k < 3:
            for u in (-0.07, 0.07):
                c.path(shape.spline(np.array([(x + u, 1.25), (x + u + 0.025, 1.32), (x + u - 0.025, 1.4), (x + u, 1.47)])), color="muted", width=0.8)
    c.text((2.385, 1.58), "warm", pos="above", gap=0)
    c.segment((1.72, 1.56), (3.06, 1.56), color="muted", width=0.7)
    # Right: the phone with its clip lens over the slide, from the side.
    x = 4.12
    c.rounded_rect(x - 0.3, 1.62, x + 0.3, 1.71, 0.03, fill=tint("ink", 0.6), color="ink", width=1.0)
    c.polygon([(x - 0.07, 1.42), (x + 0.07, 1.42), (x + 0.1, 1.62), (x - 0.1, 1.62)], fill=tint(PORE, 0.8), color="ink", width=1.0)
    t = np.linspace(0, np.pi, 24)
    c.polygon(np.stack([x + 0.16 * np.cos(t), 1.0 + 0.09 * np.sin(t)], axis=1), fill=tint(PORE, 0.6), color=PORE, width=0.9)
    for u, v in ((-0.08, 1.03), (-0.02, 1.055), (0.04, 1.025), (0.09, 1.04)):
        c.circle((x + u, v), 0.018, fill="accent", color=None)
    box(c, x - 0.32, 0.93, x + 0.32, 0.99, fill=tint(PORE, 0.85), color="ink", width=0.9)
    for y, words, q in ((1.75, "phone", (x + 0.3, 1.68)), (1.45, "clip lens", (x + 0.08, 1.5)), (1.15, r"cells in\\a drop", (x + 0.12, 1.05)), (0.8, "slide", (x + 0.3, 0.95))):
        lead(c, (4.5, y), q)
        lines(c, (4.52, y), words, pos="right", align="left", gap=0)
