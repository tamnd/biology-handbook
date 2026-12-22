"""Shared helpers for the figures of C1, chapter 10, Skeleton and motors. The drawings are schematic and our own.

One colour keeps one meaning across the whole chapter, and no part is told by its colour alone: each one has a
label, a shape or a mark too. The threads and the motors are proteins, so they take the protein plum. The rust-red
accent marks the one key thing of each figure. Water and a loose molecule take the water blue. A chloroplast disc
takes the plastid green. A membrane takes the membrane brown. Everything else is ink and grey.

Two kinds of arrow keep the contrast of Chapter 2: diffusion is a thin crooked arrow (crooked), and a flow or a
motor is a long smooth arrow (smooth_arrow). One unit of the canvas is one micrometre where a figure has a
micrometre scale bar, and one nanometre where the bar says nm.
"""

import numpy as np

from bhb.figlib import tint

# One colour, one meaning, through the whole chapter.
THREAD = "protein"      # actin, intermediate filaments, microtubules and the motors: all proteins (plum)
WATER = "water"         # a loose molecule and the diffusion it makes (blue)
PLASTID = "plastid"     # a chloroplast disc in the waterweed cell (green)
MEMBRANE = "membrane"   # a lipid membrane, the wall of a cargo sac (brown)


def crooked(c, p, q, color=WATER, amp=0.22, waves=4, width=0.9, arrow="->"):
    """A thin crooked arrow: the diffusion arrow of Chapter 2. A loose molecule wanders, so its arrow is short and
    crooked. Set arrow="" for a bare crooked track."""
    p = np.asarray(p, float)
    q = np.asarray(q, float)
    d = q - p
    length = float(np.hypot(*d))
    if length == 0:
        return
    u = d / length
    nrm = np.array([-u[1], u[0]])
    m = waves * 2
    pts = [p + (i / m) * d + nrm * amp * (0.0 if i in (0, m) else (1.0 if i % 2 else -1.0)) for i in range(m + 1)]
    c.path(pts, color=color, width=width, arrow=arrow)


def random_walk(rng, start, steps, step=0.3):
    """The track of a loose molecule: a crooked path that doubles back and makes little ground."""
    p = np.asarray(start, float)
    out = [p.copy()]
    for _ in range(steps):
        p = p + rng.normal(0, step, 2)
        out.append(p.copy())
    return np.array(out)


def smooth_arrow(c, p, q, color="ink", width=1.4, label=None, pos="auto", at=1.0):
    """A long smooth arrow: an ordered, carried or pulled movement."""
    return c.arrow(p, q, color=color, width=width, label=label, pos=pos, at=at)


def bead(c, p, r, color=THREAD, k=0.45, edge=None):
    """One round subunit of a thread."""
    c.circle(p, r, fill=tint(color, k), color=edge or color, width=0.7)


def twisted_cord(c, x0, x1, y, width, color=THREAD, period=1.1, r=None):
    """Two strands of round beads twisted gently around each other: an actin filament, drawn straight."""
    r = r or width / 4
    xs = np.arange(x0, x1 + 1e-9, r * 1.05)
    amp = (width / 2 - r)
    for s in (1, -1):
        for x in xs:
            yy = y + s * amp * np.cos(2 * np.pi * (x - x0) / period)
            bead(c, (x, yy), r, color=color, k=0.5 if s > 0 else 0.32)


def rope(c, x0, x1, y, width, color=THREAD, bend=0.0):
    """A thick rope of many long chains wound together: an intermediate filament. bend lifts the middle to show it
    is floppy."""
    n = max(8, int((x1 - x0) / (width / 2)))
    xs = np.linspace(x0, x1, n)
    sag = bend * np.sin(np.pi * (xs - x0) / (x1 - x0))
    for frac in (-0.5, -0.17, 0.17, 0.5):
        phase = frac * 8
        ys = y + sag + frac * width + 0.14 * width * np.sin(2 * np.pi * (xs - x0) / 2.2 + phase)
        c.path(np.stack([xs, ys], axis=1), color=color, width=1.1, smooth=True)
    top = np.stack([xs, y + sag + width / 2], axis=1)
    bot = np.stack([xs, y + sag - width / 2], axis=1)
    c.path(np.vstack([top, bot[::-1]]), color=None, fill=tint(color, 0.82), closed=True, smooth=True)


def hollow_tube(c, x0, x1, y, outer, inner, color=THREAD, rows=13):
    """A wide straight hollow tube, its wall built of lengthwise rows of paired beads: a microtubule, drawn straight
    and stiff. outer and inner are the outer and inner widths."""
    wall = (outer - inner) / 2
    r = wall / 2
    for yc in (y + inner / 2 + r, y - inner / 2 - r):
        for x in np.arange(x0 + r, x1, 2 * r + 0.02):
            bead(c, (x, yc), r, color=color, k=0.5)
    # the two wall edges and the hollow channel
    for dy in (outer / 2, inner / 2, -inner / 2, -outer / 2):
        c.segment((x0, y + dy), (x1, y + dy), color=color, width=0.8)


def mt_ring(c, cx, cy, outer, inner, color=THREAD, rows=13):
    """The ring of `rows` protofilaments seen end on, a cut-away of a microtubule."""
    rout, rin = outer / 2, inner / 2
    rmid = (rout + rin) / 2
    rbead = (rout - rin) / 2
    c.circle((cx, cy), rout, color=color, width=0.8)
    c.circle((cx, cy), rin, color=color, width=0.8, fill="white")
    for a in np.linspace(0, 2 * np.pi, rows, endpoint=False):
        bead(c, (cx + rmid * np.cos(a), cy + rmid * np.sin(a)), rbead, color=color, k=0.5)


def scalebar(c, at, long, text, pos="below"):
    """A scale bar: a thick line `long` units wide, with its length in words below it."""
    p = np.asarray(at, float)
    q = p + (long, 0)
    c.segment(p, q, color="ink", width=1.8)
    c.tick(p, (0, 1), length=3)
    c.tick(q, (0, 1), length=3)
    c.label((p + q) / 2, text, pos=pos, gap=2.6)


def ground(c, x0, x1, y, teeth=22):
    """A flat surface, hatched below a line: the ground a cell crawls on."""
    c.segment((x0, y), (x1, y), color="muted", width=1.0)
    for x in np.linspace(x0, x1, teeth):
        c.segment((x, y), (x - 0.18, y - 0.22), color="muted", width=0.5)


def signal_rings(c, at, n=5, step=1.0, color="muted"):
    """Faint rings that fade with distance: a chemical signal that a bacterium gives off."""
    for i in range(1, n + 1):
        k = 0.2 + 0.72 * i / n
        c.circle(at, i * step, color=tint(color, k), width=0.7)
