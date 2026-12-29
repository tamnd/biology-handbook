"""A2, Chapter 12, fig:a2-12-wall-to-scale. One alveolus among its neighbours, and a piece of its wall with true thicknesses."""

import numpy as np

from _a2_12 import AIR, PLASMA, RED, WALL, WATER, inch, lead, rect, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

ALT = ("Panel a: one alveolus, two hundred micrometres wide, with its neighbours and red cells in capillaries in the thin walls. "
       "Panel b: a small piece of the wall at a much larger scale, with a bar of one micrometre. From top to bottom: air, a thin film, a flat cell, a thin layer of fibres, the flat cell of the capillary, plasma, and the edge of a red blood cell. "
       "The red cell fills the lower part and is far thicker than all the layers of the wall together.")
W, H = w(1), 3.02
S = 1 / 112                   # panel a: inches for one micrometre
T = 1.02                      # panel b: inches for one micrometre
BOX = (0.05, 0.36, 2.55, 2.90)
ALPHA, STEP = 200, 212        # width of an alveolus and distance of two middles, micrometres


def cut(ring, box):
    """The part of a convex ring inside a box."""
    x0, y0, x1, y1 = box
    for axis, edge, sign in ((0, x0, 1), (0, x1, -1), (1, y0, 1), (1, y1, -1)):
        out = []
        for p, q in zip(ring, np.roll(ring, -1, axis=0), strict=True):
            a, b = sign * (p[axis] - edge), sign * (q[axis] - edge)
            if a >= 0:
                out.append(p)
            if (a >= 0) != (b >= 0):
                out.append(p + (q - p) * a / (a - b))
        if len(out) < 3:
            return None
        ring = np.array(out)
    return ring


def sac(x, y, wide, seed):
    """A rounded hexagon of the given width between two flat sides."""
    rng = np.random.default_rng(seed)
    t = np.linspace(0, 2 * np.pi, 120, endpoint=False)
    flat = np.abs((t + np.pi / 6) % (np.pi / 3) - np.pi / 6)
    r = wide / 2 * np.minimum(1 / np.cos(flat), 1.085)
    r = r - 1.6 * np.abs(np.sin(9 * t + rng.uniform(0, 6)))      # the capillaries bulge into the air
    return np.stack([x + r * np.cos(t), y + r * np.sin(t)], 1)


@figure("a2-12-wall-to-scale", size=(W, H), alt=ALT)
def wall_to_scale(c):
    inch(c, W, H)
    x0, y0, x1, y1 = BOX
    rect(c, x0, y0, x1, y1, fill=WALL, color=None)
    mid = np.array([(x0 + x1) / 2, (y0 + y1) / 2])
    middles = [np.array([STEP * (i + j / 2), STEP * j * np.sqrt(3) / 2]) for i in range(-2, 3) for j in range(-2, 3)]
    for k, m in enumerate(middles):
        ring = cut(mid + S * sac(*m, ALPHA, k), BOX)
        if ring is not None:
            c.polygon(ring, fill=AIR, color="ink", width=0.7)
    # red cells in the walls: on the lines half way between two middles
    rng = np.random.default_rng(4)
    for i, a in enumerate(middles):
        for b in middles[i + 1:]:
            d = b - a
            if not np.isclose(np.hypot(*d), STEP):
                continue
            along = np.array([-d[1], d[0]]) / STEP
            for t in np.linspace(-46, 46, 9) + rng.uniform(-2.2, 2.2, 9):
                if rng.random() < 0.30:
                    continue
                p = mid + S * ((a + b) / 2 + t * along)
                if x0 + 0.05 < p[0] < x1 - 0.05 and y0 + 0.05 < p[1] < y1 - 0.05:
                    c.polygon(sh.place(sh.blob(3.9 * S, 2.3 * S, rough=0, n=24), p, np.degrees(np.arctan2(along[1], along[0]))), fill=RED, color="energy", width=0.4)
    rect(c, x0, y0, x1, y1, fill=None, width=0.8)
    say(c, mid[0], mid[1] + 0.12, "air")
    c.segment((mid[0] - 25 * S, mid[1] - 0.20), (mid[0] + 25 * S, mid[1] - 0.20), width=2.0)
    say(c, mid[0], mid[1] - 0.34, "50 µm")
    say(c, mid[0], 0.12, "(a)~one alveolus")

    # panel b: thicknesses in micrometres from the air down
    x0, x1 = 2.90, 4.28
    top, low = 2.90, 0.36
    layers = [(0.10, WATER, "film"), (0.22, tint("membrane", 0.60), "flat cell"), (0.16, tint("rna", 0.55), "fibres"),
              (0.22, tint("membrane", 0.40), "capillary cell"), (0.40, PLASMA, "plasma")]
    rect(c, x0, low, x1, top, fill=AIR, color=None)
    xs = np.linspace(x0, x1, 50)

    def edge(y, k):
        return np.stack([xs, y + 0.016 * np.sin(4.2 * (xs - x0) + 0.5 * k)], 1)

    y = 2.36
    ends = []
    for k, (thick, fill, name) in enumerate(layers):
        a, b = edge(y, 0.4 * k), edge(y - thick * T, 0.4 * (k + 1))
        c.polygon(np.vstack([a, b[::-1]]), fill=fill, color=None)
        c.path(a, width=0.7)
        ends.append((y - thick * T / 2, name))
        y -= thick * T
    skin = np.stack([xs, y + 0.016 * np.sin(4.2 * (xs - x0) + 2.0) - 0.10 * ((xs - (x0 + x1) / 2) / 0.69) ** 2 * 0.6], 1)
    c.polygon(np.vstack([edge(y, 2.0), [[x1, y - 0.2], [x0, y - 0.2]]]), fill=PLASMA, color=None)
    c.polygon(np.vstack([skin, [[x1, low], [x0, low]]]), fill=RED, color=None)
    c.path(skin, color="ink", width=1.2)
    rect(c, x0, low, x1, top, fill=None, width=0.8)
    ends = [(2.62, "air"), *ends, (0.62, "red cell")]
    for (yy, name), at in zip(ends, (2.62, 2.42, 2.22, 2.02, 1.82, 1.42, 0.62), strict=True):
        lead(c, (x1 - 0.10, yy), (x1 + 0.03, yy), (x1 + 0.10, at))
        say(c, x1 + 0.13, at, name, pos="right", gap=0)
    c.segment((x0 + 0.17, 0.98), (x0 + 0.17 + T, 0.98), width=2.0)
    say(c, x0 + 0.17 + T / 2, 0.82, "1 µm")
    say(c, (x0 + x1) / 2, 0.12, "(b)~a piece of the wall")
