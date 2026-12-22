"""C1, Chapter 3, fig:across-scales. From one cell to a forest, across all three domains. Not to scale."""

import numpy as np

from bhb.figlib import FULL, bio, figure

import _c1_03 as k

CODE = "C1"

STOPS = (0, 9, 18, 27, 36)


def small_euk(c, at, r, accent_mito=False, mito=True):
    cx, cy = at
    k.membrane_circle(c, at, r, 0.08 * r, fill=k.CYTO)
    c.circle((cx - 0.15 * r, cy + 0.1 * r), 0.3 * r, color=k.DNA, width=0.0, fill=k.DNA)
    if mito:
        col = "accent" if accent_mito else "ink"
        for ang in (300, 40, 110):
            p = (cx + 0.55 * r * np.cos(np.radians(ang)), cy + 0.55 * r * np.sin(np.radians(ang)))
            o = k.blob(p, 0.26 * r, 0.11 * r, int(ang), wobble=0.04, n=24)
            c.path(o, color=col, width=0.8, closed=True, fill="#F3D9D2" if accent_mito else "#F5F5F5")


@figure("c1-03-across-scales", size=(FULL, 2.3),
        alt="Five stops on a line. A single bacterium; a eukaryote cell whose mitochondria are marked in the accent as "
            "former bacteria; many eukaryote cells making a tissue; a whole tree beside a whole animal; and a patch of "
            "soil and gut where bacteria, archaea and eukaryotes live together. A tag at each stop names the domains.")
def across_scales(c):
    for a, b in zip(STOPS[:-1], STOPS[1:]):
        c.arrow((a + 3.2, 0), (b - 3.2, 0), color="muted")
    # 1. a single bacterium
    k.draw_bacterium(c, (STOPS[0], 0), 3.0, 1.3, seed=7, flagella=2, tail_len=2.4)
    # 2. a eukaryote cell; the accent marks the mitochondria, the trace of the bacterial guest
    small_euk(c, (STOPS[1], 0), 2.6, accent_mito=True)
    c.text((STOPS[1], 3.0), "mitochondria: former bacteria", pos="above", color="accent")
    # 3. a tissue of many eukaryote cells
    rng = np.random.default_rng(5)
    for gx in (-2, 0, 2):
        for gy in (-2, 0, 2):
            p = (STOPS[2] + gx + rng.uniform(-0.3, 0.3), gy + rng.uniform(-0.3, 0.3))
            poly = k.blob(p, 1.1, 1.1, abs(int(10 * gx + gy)) + 1, wobble=0.18, n=18)
            c.path(poly, color=k.MEMBRANE, width=0.6, closed=True, fill=k.CYTO)
            c.circle(p, 0.3, color=k.DNA, width=0.0, fill=k.DNA)
    # 4. a whole tree beside a whole animal
    tx = STOPS[3] - 1.4
    c.segment((tx, -3), (tx, 0), color=k.WALL, width=1.4)
    c.circle((tx, 1.4), 1.6, color=k.CHLORO, width=1.0, fill="#DDEBDD")
    ax = STOPS[3] + 2.0
    c.path([(ax - 1.1, -2.2), (ax - 1.1, -0.6), (ax - 0.4, 0.2), (ax + 0.9, 0.2), (ax + 1.1, -0.6),
            (ax + 1.1, -2.2)], color="ink", width=0.9, closed=True, fill="#EFEBE4")
    c.circle((ax + 1.0, 0.7), 0.5, color="ink", width=0.9, fill="#EFEBE4")
    for dx in (-0.8, -0.3, 0.6, 1.0):
        c.segment((ax + dx, -2.2), (ax + dx, -3.0), color="ink", width=0.8)
    # 5. a patch of soil and gut with all three domains
    px = STOPS[4]
    c.rounded_rect(px - 2.6, -2.6, px + 2.6, 2.6, 0.5, color="muted", width=0.7, fill="#F3EFE6")
    k.draw_bacterium(c, (px - 1.2, 1.3), 1.6, 0.6, seed=2, flagella=0)
    c.path(k.blob((px + 1.2, 1.1), 0.9, 0.5, 9, wobble=0.22, n=28), color=k.WALL, width=0.7, closed=True, fill=k.CYTO)
    small_euk(c, (px - 0.2, -1.1), 1.3, mito=False)
    c.text((px + 1.2, 1.1), "", pos="center")
    tags = ("Bacteria", "Eukaryotes", "Eukaryotes", "Eukaryotes", "all three domains")
    for x, t in zip(STOPS, tags):
        c.text((x, -4.3), t, pos="below", color="muted")
