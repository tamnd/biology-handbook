"""A1, Chapter 4, fig:a1-04-trichoplax-meal (05-a-flat-animal-without-organs.md). A meal of Trichoplax in the four steps of
mech:a1-04-outside-meal, in a cut from the side. The algae and the layers are too thick."""

import numpy as np

from _a1_04 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

PANELS = 4           # one panel for each step of mech:a1-04-outside-meal

W, H = 2.55, 1.42
GROUND = 0.42
ALGAE = (-0.42, 0.02, 0.45)
FAT = (-0.6, -0.41, -0.2, 0.03, 0.24, 0.46, 0.62)


def back(u, half):
    """How thick the plate is at the place u, from -half to half."""
    return np.clip(1 - np.abs(u / half) ** 6, 0, 1) ** 0.5


def plate(c, x, y, half=0.92, sag=0.0, burst=False):
    """The animal from the side, its lower side at the height y. sag pulls the two edges down to the ground."""
    u = np.linspace(-half, half, 61)
    fall = -sag * np.abs(u / half) ** 5
    low, high = y + fall, y + fall + 0.05 + 0.3 * back(u, half)
    mid = low + 0.55 * (high - low)
    c.polygon(np.vstack([np.stack([x + u, low], 1), np.stack([x + u, high], 1)[::-1]]), fill=tint("light", 0.55), color="ink", width=0.9)
    c.polygon(np.vstack([np.stack([x + u, low], 1), np.stack([x + u, mid], 1)[::-1]]), fill=tint("membrane", 0.72), color="ink", width=0.5)
    c.path(np.stack([x + u, high - 0.055], 1)[4:-4], color="ink", width=0.5)
    for k in range(5, 56, 2):                                                 # the cells of the lower side
        c.segment((x + u[k], low[k]), (x + u[k], mid[k]), color="muted", width=0.4)
    for v in np.linspace(-0.68, 0.68, 7):                                     # the fibre cells with their arms
        k = int(np.argmin(np.abs(u - v)))
        m = (mid[k] + high[k] - 0.055) / 2
        for dx, dy in ((-0.08, 0.05), (0.08, 0.05), (-0.08, -0.05), (0.08, -0.05)):
            c.segment((x + v, m), (x + v + dx, m + dy), color="ink", width=0.6)
        c.circle((x + v, m), 0.022, color=None, fill="ink", n=10)
    for v in FAT:                                                             # the fat cells with their drops
        k = int(np.argmin(np.abs(u - v)))
        if burst and min(abs(v - q) for q in ALGAE) < 0.05:
            continue
        c.circle((x + v, (low[k] + mid[k]) / 2), 0.05, color="ink", width=0.6, fill="accent", n=18)
    for k in range(5, 56, 2):                                                 # the hairs
        d = 0.025 if sag == 0 else 0.0
        c.path([(x + u[k], low[k]), (x + u[k] - d, low[k] - 0.06)], color="ink", width=0.5)


def alga(c, x, y=GROUND + 0.085):
    c.circle((x, y), 0.075, color="ink", width=0.8, fill=tint("plastid", 0.35), n=24)


def glass(c):
    c.polygon([(0.03, GROUND - 0.07), (W - 0.03, GROUND - 0.07), (W - 0.03, GROUND), (0.03, GROUND)], fill=tint("light", 0.3), color="ink", width=0.6)


@figure("a1-04-trichoplax-meal", size=(w(1), 3.4), panels=PANELS, cols=2,
        alt="Four panels with a flat animal cut from the side on glass. It glides towards three algae; it lies over them with its"
            " edges on the ground; drops leave the fat cells above the algae and the algae burst; small arrows lead from the"
            " soup into the lower layer.")
def trichoplax_meal(a, b, d, e):
    for c in (a, b, d, e):
        c.view(0, W, 0, H)
        glass(c)
    plate(a, 0.98, GROUND + 0.075)
    for k in range(3):
        alga(a, 2.05 + 0.18 * k)
    a.path([(1.35, 0.98), (1.95, 0.98)], color="accent", width=1.3, arrow="->")
    a.text((2.21, 0.72), "\\strut algae")
    a.text((0.62, 1.2), "\\strut upper layer")
    a.segment((0.62, 1.1), (0.7, 0.83), color="muted", width=0.6)
    a.text((0.98, 0.17), "\\strut lower layer with hairs")
    a.caption = "it glides"
    x = W / 2
    over = GROUND + 0.23
    for c in (b, d, e):
        plate(c, x, over, sag=0.2, burst=c is not b)
    for v in ALGAE:
        alga(b, x + v)
    b.text((x + 0.62, 1.28), "\\strut fat cell")
    b.segment((x + 0.6, 1.18), (x + 0.47, 0.8), color="muted", width=0.6)
    b.text((x - 0.62, 1.28), "\\strut fibre cell")
    b.segment((x - 0.6, 1.18), (x - 0.46, 0.94), color="muted", width=0.6)
    b.caption = "it stops"
    rs = np.random.RandomState(5)
    for v in ALGAE:
        for m in (-1, 1):                                                     # the two halves of a burst alga
            t = np.radians(np.linspace(100, 260, 14))
            arc = np.stack([0.07 * np.cos(t) - 0.035, 0.07 * np.sin(t)], 1) * (m, 1)
            d.path(arc + (x + v, GROUND + 0.085), color="ink", width=1.2)
        for _ in range(3):
            d.circle((x + v + rs.uniform(-0.05, 0.05), over - 0.035 - rs.uniform(0, 0.05)), 0.02, color="ink", width=0.4, fill="accent", n=10)
        for _ in range(7):
            d.circle((x + v + rs.uniform(-0.15, 0.15), GROUND + rs.uniform(0.02, 0.13)), 0.011, color=None, fill="plastid", n=8)
    d.text((x, 1.25), "\\strut drops from fat cells")
    d.segment((x + 0.03, 1.15), (x + 0.03, 0.76), color="muted", width=0.6)
    d.caption = "food breaks"
    for _ in range(60):
        e.circle((x + rs.uniform(-0.72, 0.72), GROUND + rs.uniform(0.02, 0.12)), 0.011, color=None, fill="plastid", n=8)
    for v in (-0.41, 0.03, 0.46):
        e.path([(x + v, GROUND + 0.05), (x + v, over + 0.16)], color="accent", width=1.2, arrow="->")
    e.text((x, 0.17), "\\strut soup of broken algae")
    e.caption = "it takes up"
