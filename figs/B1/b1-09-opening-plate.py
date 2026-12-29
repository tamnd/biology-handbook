"""B1, Chapter 9, fig:b1-09-opening-plate (index.md). One gene in a bacterium of the sea and in a bacterium of the gut."""

import numpy as np

from _b1_09 import FAINT, GREY, SEA, SHADE, cell, lead, loop, oval, ring, say, turn, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.10


def blade(c, x, y, s, lean, seed):
    """One thin ruffled blade of red seaweed on a short stalk."""
    rs = sh.rng("blade", seed)
    t = np.linspace(0, 1, 34)
    half = 0.30 * s * np.sin(np.pi * np.clip(t, 0, 1) ** 0.62) ** 0.6
    mid = np.stack([x + lean * t ** 1.6 + 0.05 * s * np.sin(7 * t), y + 0.12 + 1.25 * s * t], axis=1)
    a = mid + np.stack([half * (1 + 0.16 * np.sin(38 * t + rs.uniform(0, 6))), 0 * t], axis=1)
    b = mid - np.stack([half * (1 + 0.16 * np.sin(41 * t + rs.uniform(0, 6))), 0 * t], axis=1)
    c.spline(np.vstack([a, b[::-1]]), closed=True, fill=tint("accent", 0.45), color="accent", width=0.9)
    for k in (0.3, 0.55):
        c.spline([mid[4], mid[14] + [half[14] * k, 0], mid[26] + [half[26] * k * 0.6, 0]], color="accent", width=0.5)
    c.spline([(x, y), (x + 0.01, y + 0.08), tuple(mid[2])], color="accent", width=2.2, cap="round")


def lens(c, x, y, r, fill):
    c.circle((x, y), r, fill=fill, color="ink", width=1.6)


def roll(c, x, y, s):
    """A piece of a rice roll in a sheet of dried seaweed."""
    side = np.vstack([[(x - 0.36 * s, y)], np.stack([x + 0.36 * s * np.cos(np.linspace(np.pi, 2 * np.pi, 30)), y - 0.34 * s + 0.16 * s * np.sin(np.linspace(np.pi, 2 * np.pi, 30))], axis=1), [(x + 0.36 * s, y)]])
    c.polygon(side, fill=tint("ink", 0.25), color="ink", width=0.9)
    c.polygon(oval(x, y, 0.36 * s, 0.16 * s), fill=tint("ink", 0.25), color="ink", width=0.9)
    c.polygon(oval(x, y, 0.32 * s, 0.135 * s), fill="white", color=None)
    rs = sh.rng("rice", 1)
    for _ in range(46):
        u = rs.uniform(-1, 1, 2)
        if 0.40 < np.hypot(*u) < 0.92:
            p = np.array([x, y]) + u * [0.31 * s, 0.13 * s]
            c.polygon(turn(sh.capsule(0.055 * s, 0.024 * s, n=12), *p, rs.uniform(0, 180)), fill="white", color="muted", width=0.35)
    c.polygon(oval(x - 0.04 * s, y, 0.09 * s, 0.045 * s), fill=tint("accent", 0.55), color="accent", width=0.6)
    c.polygon(oval(x + 0.09 * s, y + 0.005, 0.05 * s, 0.03 * s), fill=tint("plastid", 0.5), color="plastid", width=0.6)


@figure("b1-09-opening-plate", size=(W, H), aspect="equal",
        alt="Two scenes side by side. Left: red seaweed with thin ruffled blades on a rock under water. A round lens beside it shows a rod-shaped bacterium with a "
            "loop of blue DNA, and one stretch of the loop is a thick red block. Right: two pieces of a rice roll in dark seaweed on a plate, and a lens that shows "
            "a second rod-shaped bacterium. Its blue loop has another shape, and it holds the same thick red block. An arrow leads from the sea to the plate.")
def plate(c):
    c.view(0, W, 0, H)
    # the sea
    c.polygon([(0, 0), (2.55, 0), (2.55, 2.92), (0, 2.92)], fill=SEA, color=None)
    c.spline([(0, 2.92), (0.32, 2.96), (0.64, 2.90), (0.96, 2.96), (1.28, 2.90), (1.60, 2.96), (1.92, 2.90), (2.24, 2.96), (2.55, 2.92)], color="water", width=1.2)
    c.spline([(0, 0.0), (0.0, 0.32), (0.30, 0.46), (0.72, 0.50), (1.10, 0.38), (1.42, 0.16), (1.55, 0.0)], fill=tint("ink", 0.55), color="ink", width=0.9)
    blade(c, 0.34, 0.44, 0.95, -0.05, 1)
    blade(c, 0.98, 0.42, 0.92, 0.10, 3)
    blade(c, 0.66, 0.47, 1.18, 0.02, 2)
    x, y = 1.86, 1.62
    c.path([(1.10, 1.10), (1.36, 1.38)], color="ink", width=0.8)
    lens(c, x, y, 0.62, "white")
    cell(c, x, y, 1.02, 0.46, 18)
    loop(c, ring(x, y, 0.37, 0.145, 18, lobes=8), gene=(18, 58))
    c.circle((1.08, 1.08), 0.03, color="ink", width=0.8)
    say(c, 0.66, 2.24, "red seaweed")
    say(c, 1.78, 0.80, "bacterium")
    say(c, 1.78, 0.64, "of the sea")
    # the plate
    px = 3.20
    c.polygon(oval(px + 0.02, 0.62, 0.62, 0.19), fill="white", color="ink", width=1.0)
    c.polygon(oval(px + 0.02, 0.645, 0.46, 0.12), color="muted", width=0.5)
    roll(c, px - 0.20, 0.98, 0.85)
    roll(c, px + 0.27, 0.86, 0.85)
    say(c, px + 0.02, 0.25, "rice rolls")
    c.arrow((2.62, 1.62), (3.72, 1.62), color="ink", width=1.6)
    say(c, 3.13, 1.84, "a meal")
    x = 4.40
    lens(c, x, 1.62, 0.62, "white")
    cell(c, x, 1.62, 1.00, 0.50, -14, fill=tint("wall", 0.80))
    loop(c, ring(x, 1.62, 0.36, 0.17, -14, lobes=11, amp=0.16), gene=(200, 236))
    say(c, x, 0.80, "bacterium")
    say(c, x, 0.64, "of the gut")
    c.spline([(1.98, 1.76), (2.42, 2.60), (3.10, 2.82)], color="accent", width=0.8, dash="dashed")
    c.spline([(4.08, 1.60), (3.86, 2.12), (3.62, 2.72)], color="accent", width=0.8, dash="dashed")
    say(c, 3.40, 2.90, "the same gene")
