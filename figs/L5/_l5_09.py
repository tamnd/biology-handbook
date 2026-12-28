"""Helpers shared by the figures of L5, Chapter 9, "Signs of the unseen". One unit of a canvas is one inch on the page.

A print is drawn from points in centimetres, toes to the top, middle near (0, 0); `put` moves, turns and scales it. The
sizes follow the photographs with a scale that the caption of fig:l5-09-four-tracks names. An animal from above looks to
the right and is about one unit long."""

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "L5"
MUD = tint("membrane", 0.80)
DENT = tint("membrane", 0.30)
RIM = tint("membrane", 0.05)
LIGHT = tint("membrane", 0.93)
LEAF = tint("plastid", 0.55)
LEAFLINE = tint("plastid", 0.10)
MINE = tint("plastid", 0.93)
GREY = tint("ink", 0.45)
PALE = tint("ink", 0.82)
STONE = tint("ink", 0.90)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def mark(c, x, y, k, r=0.095):
    """A numbered mark: a filled disc with a white number."""
    c.circle((x, y), r, color=None, fill="accent", n=30)
    c.text((x, y), f"\\textbf{{{k}}}", color="white")


def put(x, y, s, angle=0.0, flip=False):
    return lambda pts: sh.place(np.asarray(pts, dtype=float), (x, y), angle, s, flip)


def oval(x, y, a, b=0.0, turn=0.0, n=28):
    return sh.place(sh.blob(a, b or a, rough=0, n=n), (x, y), turn)


def closed(*pts, n=8):
    return sh.spline(list(pts), n, closed=True)


def even(pts, n=80):
    """A smooth line through the points with n equal steps."""
    p = sh.spline(list(pts), 24)
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
    t = np.linspace(0, d[-1], n)
    return np.stack([np.interp(t, d, p[:, 0]), np.interp(t, d, p[:, 1])], axis=1)


# ------------------------------------------------------------------------------------------------ prints, in cm
def dog_print():
    """6.9 cm long with the claws and 6.0 cm wide."""
    toes = [oval(-1.05, 1.95, 0.72, 1.02, 4), oval(1.05, 1.95, 0.72, 1.02, -4), oval(-2.32, 0.35, 0.66, 0.98, 16), oval(2.32, 0.35, 0.66, 0.98, -16)]
    pad = closed((0, -0.35), (0.75, -0.75), (1.35, -1.65), (1.95, -2.35), (1.75, -3.0), (0.95, -2.95), (0, -2.62), (-0.95, -2.95), (-1.75, -3.0), (-1.95, -2.35),
                 (-1.35, -1.65), (-0.75, -0.75))
    claws = [np.array(p) for p in ([(-1.2, 3.12), (-1.0, 3.12), (-1.13, 3.72)], [(1.2, 3.12), (1.0, 3.12), (1.13, 3.72)],
                                   [(-2.82, 1.42), (-2.58, 1.50), (-2.86, 1.98)], [(2.82, 1.42), (2.58, 1.50), (2.86, 1.98)])]
    return [*toes, pad], claws


def cat_print():
    """3.1 cm long and 3.1 cm wide, no claws, three lobes at the rear edge."""
    toes = [oval(-0.42, 1.05, 0.30, 0.42, 6), oval(0.46, 1.0, 0.30, 0.42, -6), oval(-1.17, 0.35, 0.28, 0.40, 22), oval(1.18, 0.28, 0.28, 0.40, -22)]
    pad = closed((-0.32, 0.12), (0, 0.18), (0.32, 0.12), (0.82, -0.62), (0.84, -1.05), (0.48, -1.18), (0.25, -1.06), (0, -1.16), (-0.25, -1.06), (-0.48, -1.18),
                 (-0.84, -1.05), (-0.82, -0.62))
    return [*toes, pad], []


def civet_print():
    """4.0 cm wide, five toes in an arc before a broad naked pad."""
    toes = [oval(-1.68, -0.25, 0.30, 0.36, 42), oval(-1.36, 0.80, 0.34, 0.42, 26), oval(-0.50, 1.45, 0.35, 0.44, 8), oval(0.48, 1.45, 0.35, 0.44, -8),
            oval(1.36, 0.80, 0.34, 0.42, -26)]
    pad = closed((-0.55, 0.50), (0, 0.62), (0.60, 0.50), (1.28, -0.12), (1.52, -0.90), (1.12, -1.48), (0.42, -1.36), (0, -1.50), (-0.52, -1.36), (-1.08, -1.42),
                 (-1.30, -0.90), (-0.98, -0.12))
    claws = [np.array(p) for p in ([(-0.62, 2.0), (-0.50, 2.02), (-0.60, 2.22)], [(0.50, 2.02), (0.62, 2.0), (0.60, 2.22)], [(1.60, 1.28), (1.70, 1.20), (1.76, 1.42)])]
    return [*toes, pad], claws


def toe(line, wide, swell=0.16, k=3):
    """A bird's toe: a tube with k swollen joints that ends in a point."""
    p = even(line, 60)
    t = np.linspace(0, 1, 60)
    wide = wide * (1 + swell * np.cos(2 * np.pi * k * t)) * np.where(t > 0.86, np.clip((1 - t) / 0.14, 0.10, 1) ** 0.7, 1)
    return sh.tube(p, wide)


def heron_print():
    """14 cm long: three thin toes forward, a long hind toe nearly in one line with the middle toe."""
    parts = [toe([(0, 0), (-0.15, 4), (-0.05, 8.4)], 0.62, k=4), toe([(0, 0), (-2.5, 2.9), (-4.7, 5.5)], 0.58), toe([(0, 0), (2.9, 2.6), (5.3, 4.8)], 0.58, k=4),
             toe([(0, 0), (0.45, -2.8), (0.55, -5.6)], 0.62)]
    web = closed((0, 0.2), (1.25, 1.35), (0.72, 1.55), (0.1, 1.9), n=5)
    return [web, oval(0.03, 0.02, 0.44), *parts], []


def pigeon_print():
    """5.2 cm long: three toes forward and one behind."""
    return [oval(0, 0, 0.30), toe([(0, 0), (0.05, 1.5), (0, 3.2)], 0.46), toe([(0, 0), (-1.1, 1.0), (-2.0, 1.9)], 0.44), toe([(0, 0), (1.15, 0.85), (2.15, 1.6)], 0.44),
            toe([(0, 0), (0.15, -1.0), (0.2, -2.0)], 0.40, k=2)], []


def rat_hind():
    """3.5 cm long, five toes: three forward, one out to each side."""
    toes = [sh.capsule(1.25, 0.34)] * 5
    at = [((-1.02, 0.30), 145), ((-0.52, 1.10), 104), ((0.0, 1.22), 90), ((0.52, 1.10), 76), ((1.02, 0.30), 35)]
    parts = [sh.place(p, q, a) for p, (q, a) in zip(toes, at, strict=True)]
    parts += [oval(-0.42, 0.18, 0.21), oval(0.42, 0.18, 0.21), oval(0.0, 0.40, 0.21), oval(-0.36, -0.42, 0.19, 0.25), oval(0.34, -0.62, 0.19, 0.30)]
    parts.append(closed((-0.28, -0.75), (0.28, -0.95), (0.30, -1.45), (0, -1.72), (-0.30, -1.45), n=6))
    return parts, []


def rat_fore():
    """1.9 cm long, four toes like a star."""
    at = [((-0.62, 0.22), 160), ((-0.27, 0.66), 111), ((0.27, 0.66), 69), ((0.62, 0.22), 20)]
    parts = [sh.place(sh.capsule(0.66, 0.24), q, a) for q, a in at]
    parts += [oval(-0.28, 0.04, 0.16), oval(0.28, 0.04, 0.16), oval(0.0, 0.18, 0.16), oval(-0.24, -0.48, 0.17, 0.21), oval(0.24, -0.48, 0.17, 0.21)]
    return parts, []


def press(c, print_, q, fill=DENT, edge=RIM, width=0.5, light=0.018, claw="ink"):
    """A print pressed into the ground: a light rim at the lower right, the dent above it."""
    parts, claws = print_
    if light:
        for p in parts:
            c.polygon(q(p) + np.array([light, -light]), fill=LIGHT, color=None)
    for p in parts:
        c.polygon(q(p), fill=fill, color=edge, width=width * 2)
    for p in parts:         # the fills on top hide the seams between the toes
        c.polygon(q(p), fill=fill, color=None)
    for p in claws:
        c.polygon(q(p), fill=claw, color=None)


# ------------------------------------------------------------------------------------------------ animals from above, head right
def body_above(c, q, fill=PALE, color="ink", width=0.8, tail=0.45, slim=1.0, ears="point"):
    """A cat or a dog from above, about 1 long without the tail."""
    if tail:
        t = even([(-0.42, 0), (-0.42 - tail * 0.5, 0.05), (-0.42 - tail, -0.03)], 24)
        c.polygon(q(sh.tube(t, np.linspace(0.075, 0.035, 24))), fill=fill, color=color, width=width)
    k = slim
    c.polygon(q(closed((-0.46, 0), (-0.40, 0.12 * k), (-0.20, 0.15 * k), (0.05, 0.125 * k), (0.22, 0.14 * k), (0.32, 0.08), (0.34, 0), (0.32, -0.08), (0.22, -0.14 * k),
                       (0.05, -0.125 * k), (-0.20, -0.15 * k), (-0.40, -0.12 * k))), fill=fill, color=color, width=width)
    if ears == "point":
        for m in (1, -1):
            c.polygon(q([(0.36, 0.05 * m), (0.30, 0.135 * m), (0.45, 0.10 * m)]), fill=fill, color=color, width=width)
        c.polygon(q(closed((0.28, 0), (0.32, 0.09), (0.42, 0.105), (0.52, 0.06), (0.555, 0), (0.52, -0.06), (0.42, -0.105), (0.32, -0.09))), fill=fill, color=color, width=width)
    else:
        c.polygon(q(closed((0.28, 0), (0.32, 0.085), (0.42, 0.095), (0.52, 0.055), (0.66, 0.045), (0.69, 0), (0.66, -0.045), (0.52, -0.055), (0.42, -0.095), (0.32, -0.085))),
                  fill=fill, color=color, width=width)
        for m in (1, -1):
            c.polygon(q(closed((0.37, 0.07 * m), (0.42, 0.095 * m), (0.36, 0.17 * m), (0.29, 0.15 * m), n=5)), fill=fill, color=color, width=width)
        c.polygon(q(oval(0.685, 0, 0.018, 0.024, n=12)), fill="ink", color=None)


def cat_sits(c, q, fill=GREY, color="ink", width=0.8):
    """A cat that sits and looks at us, 1 high, feet at y = 0."""
    c.polygon(q(sh.tube(even([(0.20, 0.07), (0.42, 0.06), (0.50, 0.20), (0.42, 0.33)], 30), np.linspace(0.10, 0.05, 30))), fill=fill, color=color, width=width)
    c.polygon(q(closed((0, 0.62), (0.15, 0.58), (0.24, 0.32), (0.29, 0.10), (0.20, 0.0), (0, 0.0), (-0.20, 0.0), (-0.29, 0.10), (-0.24, 0.32), (-0.15, 0.58))), fill=fill, color=color,
              width=width)
    for m in (1, -1):
        c.path(q([(0.08 * m, 0.02), (0.075 * m, 0.26)]), color=color, width=width * 0.8)
        c.polygon(q([(0.07 * m, 0.86), (0.19 * m, 1.02), (0.205 * m, 0.78)]), fill=fill, color=color, width=width)
    c.polygon(q(oval(0, 0.74, 0.215, 0.18)), fill=fill, color=color, width=width)


# ------------------------------------------------------------------------------------------------ things
def feather(c, q, fill=GREY, width=0.7):
    """A feather 1 long along +x, quill at the left."""
    c.polygon(q(closed((0.22, 0.0), (0.30, 0.10), (0.60, 0.15), (0.88, 0.11), (1.0, 0.02), (0.88, -0.07), (0.58, -0.10), (0.32, -0.07))), fill=fill, color="ink", width=width)
    for u in (0.40, 0.52, 0.64, 0.76):
        c.path(q([(u, 0.01), (u + 0.09, 0.115)]), color="ink", width=0.4)
        c.path(q([(u, 0.01), (u + 0.09, -0.065)]), color="ink", width=0.4)
    c.path(q(even([(0.0, -0.03), (0.4, 0.01), (0.97, 0.02)], 20)), color="ink", width=1.0)


def nut(c, q, width=0.8):
    """A hazelnut 1 wide with a round gnawed hole."""
    c.polygon(q(closed((0, 0.56), (0.30, 0.46), (0.49, 0.10), (0.40, -0.30), (0.16, -0.47), (-0.16, -0.47), (-0.40, -0.30), (-0.49, 0.10), (-0.30, 0.46))), fill=tint("membrane", 0.45),
              color="ink", width=width)
    c.path(q(even([(-0.40, -0.28), (-0.14, -0.35), (0.16, -0.35), (0.40, -0.28)], 16)), color="ink", width=width * 0.7)
    c.polygon(q(oval(0.05, 0.08, 0.215, 0.20)), fill=tint("membrane", 0.85), color="ink", width=width * 0.8)
    c.polygon(q(oval(0.05, 0.08, 0.15, 0.135)), fill=tint("ink", 0.10), color=None)


def leaf(c, q, fill=LEAF, width=0.9, veins=7):
    """A leaf 1 long along +x and 0.44 wide, stalk at the left."""
    c.path(q([(-0.10, -0.03), (0.02, 0)]), color=LEAFLINE, width=width * 1.8)
    c.polygon(q(leaf_edge()), fill=fill, color=LEAFLINE, width=width)
    c.path(q([(0, 0), (0.98, 0)]), color=LEAFLINE, width=width * 0.9)
    for u in np.linspace(0.12, 0.80, veins):
        for m in (1, -1):
            reach = float(np.interp(u + 0.10, *leaf_half())) * 0.86
            c.path(q(even([(u, 0), (u + 0.05, 0.55 * reach * m), (u + 0.12, reach * m)], 8)), color=tint("plastid", 0.35), width=width * 0.5)


def leaf_half():
    p = sh.spline([(0, 0), (0.12, 0.10), (0.32, 0.20), (0.55, 0.215), (0.78, 0.15), (0.93, 0.05), (1.0, 0)], 10)
    return p[:, 0], p[:, 1]


def leaf_edge():
    x, y = leaf_half()
    return np.concatenate([np.stack([x, y], axis=1), np.stack([x, -y], axis=1)[::-1][1:-1]])


def small_mine(c, q, width=2.0):
    """The pale winding line on a small leaf."""
    p = even([(0.18, 0.03), (0.28, 0.10), (0.36, 0.04), (0.45, 0.14), (0.54, 0.05), (0.62, 0.14), (0.74, 0.07), (0.83, 0.09)], 60)
    c.polygon(q(sh.tube(p, np.linspace(0.008, 0.042, 60))), fill="white", color=LEAFLINE, width=0.4)


def camera(c, q, width=0.9):
    """A camera trap from the front, 1 high, with its strap."""
    for y in (0.26, -0.22):
        c.path(q([(-0.58, y), (0.58, y)]), color=GREY, width=width * 2.4)
    c.rounded_rect(*q([(-0.37, -0.5)])[0], *q([(0.37, 0.5)])[0], 0.05, fill=tint("plastid", 0.30), color="ink", width=width)
    c.polygon(q(oval(0, 0.18, 0.145)), fill="white", color="ink", width=width)
    c.polygon(q(oval(0, 0.18, 0.075)), fill="ink", color=None)
    c.polygon(q(oval(0, -0.24, 0.17, 0.10)), fill=tint("rna", 0.55), color="ink", width=width * 0.8)
