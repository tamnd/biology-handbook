"""C1, Chapter 7, fig:opening-plate (index.md). A nerve cell and a liver cell at one scale, each with its nucleus drawn
large and open. The same coil of DNA thread is in both nuclei; different loops glow in the read colour. A drawing of
our own. Not to scale between the cell and the enlarged nucleus."""

import numpy as np

from bhb.figlib import FULL, figure, tint

from _c1_07 import DNA, READ, SKIN

CODE = "C1"


def coil(cx, cy, r0, r1, turns, n=520):
    """One coil of thread: a spiral from r0 out to r1 over `turns` turns, the same in both nuclei."""
    t = np.linspace(0, turns * 2 * np.pi, n)
    r = np.linspace(r0, r1, n)
    wob = 1 + 0.06 * np.sin(7 * t)
    return np.stack([cx + r * wob * np.cos(t), cy + r * wob * np.sin(t)], axis=1)


def nucleus(c, cx, cy, rn, lit):
    """A round nucleus with the shared coil inside; the loops whose index is in `lit` glow in the read colour."""
    c.circle((cx, cy), rn, fill="white", color=SKIN, width=1.4)
    pts = coil(cx, cy, rn * 0.12, rn * 0.9, 6.5)
    c.polyline(pts, color=DNA, width=1.0)
    # A loop is one short stretch of the same thread; the lit stretches use the read colour.
    span = len(pts) // 7
    for i in lit:
        seg = pts[i * span:(i + 1) * span + 1]
        c.polyline(seg, color=READ, width=2.4)
    return rn


@figure("c1-07-opening-plate", size=(FULL, 2.8),
        alt="A nerve cell with a round body and one long thin arm, beside a plump block liver cell, at one scale. Each "
            "cell holds a large round nucleus with the same coil of DNA thread. Different short loops glow red in the "
            "two cells.")
def opening_plate(c):
    # Left: a nerve cell, a round body about 20 micrometres with one long thin arm leaving the frame.
    nx, ny = -6.0, 0.0
    c.circle((nx, ny), 4.3, fill=tint("light", 0.25), color="ink", width=1.2)
    for ang in (110, 140, 165):
        d = np.radians(ang)
        tip = (nx + 7.0 * np.cos(d), ny + 7.0 * np.sin(d))
        c.segment((nx + 4.0 * np.cos(d), ny + 4.0 * np.sin(d)), tip, color="ink", width=1.0)
    # The long thin arm (the axon) leaves the frame at the lower left.
    c.polyline([(nx - 2.8, ny - 3.2), (nx - 7.0, ny - 4.6), (nx - 11.5, ny - 5.0)], color="ink", width=1.6)
    c.text((nx, -5.1), "nerve cell", pos="below")
    nucleus(c, nx, ny, 3.1, lit=(1, 4))

    # Right: a liver cell, a plump block about 20 micrometres.
    lx, ly = 6.0, 0.0
    c.rounded_rect(lx - 4.2, ly - 4.0, lx + 4.2, ly + 4.0, 1.3, fill=tint("light", 0.25), color="ink", width=1.2)
    c.text((lx, -5.1), "liver cell", pos="below")
    nucleus(c, lx, ly, 3.1, lit=(0, 3, 5))

    c.text((0, 5.1), "same thread, different loops read", pos="above", color=READ)
    c.label((0, -6.0), r"\itshape not to scale", pos="below", math=False, color="muted")
