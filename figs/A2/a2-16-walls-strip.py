"""A2, Chapter 16, fig:a2-16-walls-strip (section 1). The four crossings of an oxygen molecule: into the blood, into the red cell, into the fibre, into the mitochondrion."""

import numpy as np

from _a2_16 import AIR, GREY, PALE, SHADE, line, oval, oxygen, say, w
from bhb.figlib import figure, tint

PANELS = 4
W, H = w(1), 3.55
BLOOD = tint("energy", 0.88)
CELL = tint("energy", 0.62)
WALL = tint("membrane", 0.55)
FIBRE = tint("energy", 0.78)


def frame(c):
    c.view(-1.28, 1.28, -0.66, 0.66)


def cell(c, x, y, s=1.0, angle=0.0):
    """A red cell cut across: thick at the rim and thin in the middle."""
    t = np.linspace(0, 2 * np.pi, 72, endpoint=False)
    r = np.sin(t) * (0.55 + 0.45 * np.cos(t) ** 2 * 1.6)
    p = np.c_[0.40 * np.cos(t), 0.145 * r] * s
    k, q = np.cos(np.radians(angle)), np.sin(np.radians(angle))
    c.polygon(p @ np.array([[k, q], [-q, k]]) + np.array([x, y]), fill=CELL, color="ink", width=0.8)


def band(c, y0, y1, fill, x0=-1.28, x1=1.28, color=None, width=0.8):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width)


@figure("a2-16-walls-strip", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="A strip of four panels with one oxygen molecule, drawn as a pair of red dots, in each. Panel a: the molecule moves from an air space above through a thin "
            "wall into the blood below. Panel b: it enters a red cell, which is thin in the middle. Panel c: it leaves a red cell in a vessel, crosses the wall and "
            "enters a striped muscle fibre below. Panel d: it enters a mitochondrion with a folded inner membrane. A drop marks water, and a grey arrow marks carbon "
            "dioxide on the way out.")
def strip(a, b, d, e):
    for c in (a, b, d, e):
        frame(c)
    c = a
    band(c, 0.02, 0.66, AIR); band(c, -0.05, 0.02, WALL, color="ink", width=0.5); band(c, -0.66, -0.05, BLOOD)
    cell(c, -0.75, -0.36); cell(c, 0.80, -0.34, angle=8)
    oxygen(c, -0.05, 0.42); oxygen(c, -0.05, -0.32)
    c.arrow((-0.05, 0.33), (-0.05, -0.21), color="ink", width=1.2)
    for x, y in ((-0.95, 0.30), (0.42, 0.52), (-0.50, 0.55)):
        oxygen(c, x, y, r=0.035, fill=SHADE)
    say(c, 0.72, 0.28, "air"); say(c, -0.05, -0.53, "blood")
    c.caption = "air to blood"
    c = b
    band(c, -0.66, 0.66, BLOOD)
    cell(c, 0.10, -0.08, s=2.3)
    oxygen(c, -0.55, 0.50); oxygen(c, -0.45, -0.08)
    c.arrow((-0.54, 0.41), (-0.47, 0.03), color="ink", width=1.2)
    for x, y in ((-0.20, -0.10), (0.35, -0.05), (0.62, -0.14), (0.66, 0.05), (0.08, -0.06)):
        for u, v in ((-0.035, -0.035), (0.035, -0.035), (-0.035, 0.035), (0.035, 0.035)):
            c.circle((x + u, y + v), 0.036, fill="white", color="ink", width=0.5)
    c.path([(0.36, 0.01), (0.42, 0.42)], width=0.6)
    say(c, 0.46, 0.50, "haemoglobin")
    c.caption = "into the red cell"
    c = d
    band(c, 0.14, 0.66, BLOOD); band(c, 0.09, 0.14, WALL, color="ink", width=0.5)
    band(c, -0.66, 0.0, FIBRE, color="ink", width=0.8)
    for x in np.arange(-1.15, 1.28, 0.23):
        c.segment((x, -0.66), (x, 0.0), color=tint("energy", 0.50), width=1.6)
    cell(c, -0.10, 0.40)
    oxygen(c, 0.22, 0.38); oxygen(c, 0.36, -0.30)
    c.arrow((0.25, 0.29), (0.34, -0.19), color="ink", width=1.2)
    c.rounded_rect(-0.98, -0.44, -0.16, -0.22, 0.05, color=None, fill="white")
    say(c, -0.57, -0.33, "muscle fibre"); say(c, 0.85, 0.40, "blood")
    c.caption = "into the muscle fibre"
    c = e
    band(c, -0.66, 0.66, FIBRE)
    c.polygon(oval(0.0, -0.05, 0.86, 0.42), fill=tint("energy", 0.55), color="ink", width=1.0)
    top = [(-0.76, -0.05), (-0.60, 0.18), (-0.45, 0.22), (-0.42, -0.10), (-0.36, 0.25), (-0.10, 0.29), (-0.06, -0.08), (0.0, 0.29), (0.26, 0.25), (0.30, -0.10), (0.37, 0.22), (0.58, 0.14), (0.76, -0.05)]
    low = [(0.60, -0.26), (0.48, -0.33), (0.42, -0.12), (0.34, -0.38), (0.14, -0.41), (0.10, -0.18), (0.03, -0.41), (-0.20, -0.40), (-0.24, -0.16), (-0.32, -0.37), (-0.56, -0.28)]
    c.spline(top + low, color="ink", width=0.9, fill=tint("energy", 0.86), closed=True)
    oxygen(c, -0.95, 0.48); oxygen(c, -0.55, 0.05)
    c.arrow((-0.89, 0.40), (-0.61, 0.13), color="ink", width=1.2)
    x, y = 0.12, -0.01
    c.polygon(np.array([(x, y + 0.11), (x + 0.045, y + 0.03), (x + 0.065, y - 0.03), (x + 0.045, y - 0.08), (x, y - 0.10), (x - 0.045, y - 0.08), (x - 0.065, y - 0.03), (x - 0.045, y + 0.03)]),
              fill=tint("water", 0.30), color="ink", width=0.6)
    c.arrow((-0.43, 0.04), (0.0, -0.01), color="ink", width=1.0)
    c.arrow((0.60, 0.05), (1.00, 0.44), color=GREY, width=2.0)
    say(c, 0.35, 0.52, r"$\mathrm{CO_2}$ out"); say(c, 0.72, -0.56, "water")
    c.path([(0.55, -0.52), (0.18, -0.10)], width=0.6)
    c.caption = "into the mitochondrion"
