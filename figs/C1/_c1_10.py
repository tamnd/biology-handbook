"""Shared helpers for the figures of C1, chapter 10, Skeleton and motors. The drawings are schematic and our own.

One colour keeps one meaning across the whole chapter, and no part is told by its colour alone: each one has a
label, a shape or a mark too. The threads and the motors are proteins, so they take the protein plum. The rust-red
accent marks the one key thing of each figure. Water and a loose molecule take the water blue. A chloroplast disc
takes the plastid green. A membrane takes the membrane brown. Everything else is ink and grey.

Two kinds of arrow keep the contrast of Chapter 2: diffusion is a thin crooked arrow (crooked), and a flow or a
motor is a long smooth arrow. The canvases are in inches (_c1_kit); a scale bar gets its length from the drawing.
"""

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape

THREAD = "protein"      # actin, intermediate filaments, microtubules and the motors: all proteins (plum)
WATER = "water"         # a loose molecule and the diffusion it makes (blue)
PLASTID = "plastid"     # a chloroplast disc in the waterweed cell (green)
MEMBRANE = "membrane"   # a lipid membrane, the wall of a cargo sac (brown)


def lead(c, p, q):
    """A thin grey line from the words at `p` to the part at `q`."""
    c.segment(p, q, color="muted", width=0.5)


def crooked(c, p, q, color=WATER, amp=0.045, waves=4, width=0.9, arrow="->"):
    """A thin crooked arrow: the diffusion arrow of Chapter 2. A loose molecule wanders, so its arrow is short and
    crooked."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    n = np.array([-d[1], d[0]]) / np.hypot(*d)
    m = waves * 2 + 1
    pts = [p + i / m * d + n * amp * (0.0 if i in (0, m) else 1.0 if i % 2 else -1.0) for i in range(m + 1)]
    c.path(pts, color=color, width=width, arrow=arrow)


def random_walk(seed, start, steps, step):
    """The track of a loose molecule: a crooked path that doubles back."""
    rs = np.random.RandomState(seed)
    return np.vstack([[start], np.asarray(start, float) + np.cumsum(rs.normal(0, step, (steps, 2)), axis=0)])


def scalebar(c, at, long, text, pos="below"):
    """A scale bar: a thick line `long` inches wide with its middle at `at`, and its length in words."""
    x, y = at
    c.segment((x - long / 2, y), (x + long / 2, y), color="ink", width=1.8)
    c.label((x, y), text, pos=pos, gap=2.6)


def actin(c, x, y0, y1, wide):
    """An actin filament, upright: two strands of round beads twisted round each other. The strands cross every 36 nm,
    which is 5.1 widths."""
    r = 0.39 * wide
    amp, turn, step = wide / 2 - r, 36 / 7 * wide, 2 * r
    beads = []
    for s in (0, 1):
        for y in np.arange(y0 + r + s * r, y1 - r + 1e-9, step):
            v = np.pi * (y - y0) / turn + np.pi * s
            beads.append((np.sin(v), x + 1.9 * amp * np.cos(v), y))
    for z, bx, by in sorted(beads):
        c.circle((bx, by), r, fill=tint(THREAD, 0.45 if z > 0 else 0.68), color=THREAD, width=0.6)


def rope(c, x, y0, y1, wide, bow=0.0):
    """An intermediate filament, upright: a rope of many long chains wound together, with a gentle bend."""
    y = np.linspace(y0, y1, 60)
    u = (y - y0) / (y1 - y0)
    line = np.stack([x + bow * np.sin(2 * np.pi * u), y], axis=1)
    n = shape.normals(line)
    c.polygon(np.vstack([line + n * wide / 2, (line - n * wide / 2)[::-1]]), fill=tint(THREAD, 0.8), color=THREAD, width=0.8)
    turn = 4.2 * wide
    s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(line, axis=0).T))])
    for k in range(8):
        v = 2 * np.pi * (s / turn + k / 8)
        front = np.sin(v) > 0
        q = line + n * (wide / 2 * np.cos(v))[:, None]
        cut = np.flatnonzero(np.diff(front.astype(int))) + 1
        for part in np.split(np.arange(len(q)), cut):
            if front[part[0]] and len(part) > 2:
                c.polyline(q[part], color=THREAD, width=0.8)


def microtubule(c, x, y0, y1, wide):
    """A microtubule from the side, upright: lengthwise rows of paired beads, a light one and a dark one, seven rows
    of the thirteen towards the reader."""
    high = wide * 4 / 25
    n = int((y1 - y0) / high)
    c.polygon([(x - wide / 2, y0), (x + wide / 2, y0), (x + wide / 2, y0 + n * high), (x - wide / 2, y0 + n * high)], fill=tint(THREAD, 0.7),
              color=None)
    for k in (-3, 3, -2, 2, -1, 1, 0):
        a = 2 * np.pi * k / 13
        w = 0.225 * wide * max(np.cos(a), 0.25)
        cx = x + 0.444 * wide * np.sin(a)
        for j in range(n):
            c.polygon(shape.place(shape.blob(w / 2, high / 2, 0.0, n=18), (cx, y0 + (j + 0.5) * high)),
                      fill=tint(THREAD, 0.45 if j % 2 else 0.72), color=THREAD, width=0.4)


def mt_ring(c, at, outer, inner, rows=13, color=THREAD):
    """A microtubule seen end on: a ring of `rows` beads round the hollow. outer, inner: the two widths."""
    r, mid = (outer - inner) / 4, (outer + inner) / 4
    for a in np.linspace(90, 450, rows, endpoint=False):
        t = np.radians(a)
        c.circle((at[0] + mid * np.cos(t), at[1] + mid * np.sin(t)), r, fill=tint(color, 0.55), color=color, width=0.7)


def rail(c, p, q, wide=0.035):
    """A microtubule from far away: a thin straight tube."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    n = np.array([-d[1], d[0]]) / np.hypot(*d) * wide / 2
    c.polygon([p + n, q + n, q - n, p - n], fill=tint(THREAD, 0.6), color=THREAD, width=0.6)


def sac(c, at, r=0.12):
    """A sac of cargo: a round bag of membrane."""
    c.circle(at, r, fill=tint(MEMBRANE, 0.65), color=MEMBRANE, width=1.0)


def motor(c, foot, angle=0.0, load=0.12, size=1.0, sack=True):
    """A motor with two heads on a rail at `foot`, with a sac on its stalk. The rail runs in the direction `angle`."""
    u = np.array([np.cos(np.radians(angle)), np.sin(np.radians(angle))])
    v = np.array([-u[1], u[0]])
    foot = np.asarray(foot, float)
    hub = foot + 0.13 * size * v
    top = foot + 0.22 * size * v
    for s in (-1, 1):
        head = foot + s * 0.055 * size * u + 0.035 * size * v
        c.segment(head, hub, color=THREAD, width=1.0)
        c.circle(tuple(head), 0.035 * size, fill=tint(THREAD, 0.4), color=THREAD, width=0.7)
    c.segment(hub, top, color=THREAD, width=1.0)
    if sack:
        sac(c, tuple(top + load * v), load)
    return top + load * v


def neutrophil(c, at, long=1.6, angle=0.0, fibres="accent", inside=True, nucleus=True):
    """A crawling neutrophil from above: a broad ruffled front at the right, a narrow tail at the left, a nucleus of
    joined lobes, and a fan of actin threads behind the front edge. Gives a function from the axes of the cell (the
    length runs from -0.5 to 0.5) to the canvas."""
    def put(q):
        return shape.place(np.asarray(q, float).reshape(-1, 2) * long, at, angle)
    skin = [(-0.5, -0.02), (-0.44, 0.07), (-0.3, 0.14), (-0.12, 0.24), (0.06, 0.34), (0.2, 0.42), (0.29, 0.40), (0.33, 0.33), (0.41, 0.31),
            (0.43, 0.2), (0.48, 0.14), (0.46, 0.04), (0.5, -0.04), (0.45, -0.13), (0.45, -0.23), (0.37, -0.27), (0.33, -0.36), (0.22, -0.38),
            (0.08, -0.33), (-0.1, -0.25), (-0.28, -0.17), (-0.44, -0.1)]
    c.spline([tuple(p) for p in put(skin)], closed=True, fill=tint("ink", 0.93), color="ink", width=1.3)
    if inside:
        for a in np.linspace(-62, 62, 15):
            t = np.radians(a)
            r = 0.415 if abs(a) < 35 else 0.38
            c.segment(*put([(0.02 + 0.27 * np.cos(t), 0.27 * np.sin(t)), (0.02 + r * np.cos(t), r * np.sin(t))]), color=fibres, width=0.9)
    if not nucleus:
        return lambda x, y: put([(x, y)])[0]
    lobes = [shape.place(shape.blob(0.075, 0.062), p, a) for p, a in (((-0.24, 0.02), 20), ((-0.1, 0.1), -20), ((0.04, 0.02), 30), ((-0.08, -0.1), 0))]
    links = [shape.tube(np.array(q, float), 0.05) for q in ([(-0.24, 0.02), (-0.1, 0.1)], [(-0.1, 0.1), (0.04, 0.02)], [(0.04, 0.02), (-0.08, -0.1)])]
    c.polygon(put(shape.union(lobes + links, 0.008)), fill=tint("dna", 0.7), color="dna", width=0.8)
    return lambda x, y: put([(x, y)])[0]


def bacterium(c, at, long=0.28, angle=0.0):
    """A rod-shaped bacterium."""
    c.polygon(shape.place(shape.capsule(long, 0.42 * long), at, angle), fill=tint("ink", 0.6), color="ink", width=1.0)


def signal_rings(c, at, radii):
    """Rings that fade with the distance: the chemical signal that a bacterium gives off."""
    for i, r in enumerate(radii):
        c.circle(at, r, color=tint("ink", 0.45 + 0.42 * i / max(len(radii) - 1, 1)), width=0.8)
