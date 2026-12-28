"""Helpers shared by the figures of E1, Chapter 15, "Species that shape each other".

Every canvas of the chapter is drawn in inches, so a length in a program is a length on paper. A shape is written once
in its own units and placed with `at(points, x, y, s)`."""

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "E1"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)

SKIN = "membrane"          # the brown family of the biology kit: the newt, the fig, the moth
BELLY = "rna"           # orange: the underside of the newt, pollen and nectar
LEAF = "plastid"           # the green family: ferns, spurs, unripe figs
LINE = 0.165               # the distance of two lines of a label, in inches


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def at(pts, x, y, s=1.0, mirror=False, angle=0.0):
    """The points of a shape in its own units, put at (x, y) with the scale s."""
    return sh.place(pts, (x, y), angle, s, mirror)


def lines(c, x, y, words, **kw):
    """The lines of a label under each other, the first at the height y."""
    for k, one in enumerate(words):
        c.text((x, y - LINE * k), "\\strut " + one, **kw)


def ellipse(a, b, n=36, x=0.0, y=0.0):
    """The outline of an ellipse with the half axes a and b."""
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return np.stack([x + a * np.cos(t), y + b * np.sin(t)], axis=1)


def along(line, places, values):
    """A width that runs through the values at the places (0 to 1) of a line."""
    s = sh.steps(line)
    return np.interp(s / s[-1], places, values)


def belt(line, wide, lo, hi):
    """The strip of a tube between the fractions lo and hi of its half width (1 is the left side of the line)."""
    n = sh.normals(line)
    h = np.asarray(wide)[:, None] / 2
    return np.vstack([line + n * h * hi, (line + n * h * lo)[::-1]])


# ------------------------------------------------------------------------------------------------ newt and snake
NEWT = [(-0.92, 0.98), (-1.12, 0.78), (-1.1, 0.5), (-0.88, 0.32), (-0.5, 0.25), (0.0, 0.27), (0.42, 0.33), (0.68, 0.52),
        (0.8, 0.78), (0.86, 1.06)]


def newt(c, x, y, s, mirror=False, detail=True):
    """A rough-skinned newt from the side, with chin and tail bent up. It looks to the right; its feet are at y."""
    line = sh.spline(np.array(NEWT), n=10)
    wide = along(line, [0, 0.12, 0.33, 0.45, 0.58, 0.72, 0.8, 0.88, 0.95, 1.0],
                 [0.03, 0.1, 0.17, 0.3, 0.33, 0.27, 0.2, 0.27, 0.22, 0.13])
    edge = 0.8 if detail else 0.6
    back, front = tint(SKIN, 0.18), tint(SKIN, 0.05)
    for leg in ([(-0.42, 0.24), (-0.3, 0.1), (-0.42, 0.02)], [(0.5, 0.34), (0.68, 0.16), (0.62, 0.02)]):      # far legs
        c.polygon(at(sh.tube(sh.spline(np.array(leg), n=6), 0.09), x, y, s, mirror), fill=front, color="ink", width=0.5)
    c.polygon(at(sh.tube(line, wide), x, y, s, mirror), fill=back, color="ink", width=edge)
    c.polygon(at(belt(line[6:-1], wide[6:-1], 0.35, 0.97), x, y, s, mirror), fill=tint(BELLY, 0.25), color=None)
    c.path(at(sh.tube(line, wide), x, y, s, mirror), color="ink", width=edge, closed=True)
    for leg in ([(-0.55, 0.28), (-0.74, 0.12), (-0.62, 0.02)], [(0.36, 0.34), (0.3, 0.14), (0.44, 0.02)]):     # near legs
        c.polygon(at(sh.tube(sh.spline(np.array(leg), n=6), 0.1), x, y, s, mirror), fill=back, color="ink", width=0.6)
        if detail:
            fx, fy = leg[-1]
            for d in (-0.09, 0.0, 0.09, 0.15):
                c.path(at([(fx, fy + 0.01), (fx + d, fy - 0.045)], x, y, s, mirror), color="ink", width=0.9)
    if detail:                                                                                                # warts
        rs = np.random.RandomState(3)
        n = sh.normals(line)
        for _ in range(75):
            k = rs.randint(28, len(line) - 6)
            p = line[k] + n[k] * wide[k] / 2 * rs.uniform(-0.85, 0.2)
            c.circle(at([p], x, y, s, mirror)[0], 0.011 * s, color=None, fill="ink", n=8)
    c.circle(at([(0.755, 1.0)], x, y, s, mirror)[0], 0.035 * s, color="ink", width=0.5, fill=tint(BELLY, 0.3), n=14)
    c.circle(at([(0.755, 1.0)], x, y, s, mirror)[0], 0.016 * s, color=None, fill="ink", n=10)


SNAKE = [(2.45, 0.28), (2.05, 0.12), (1.4, 0.12), (0.7, 0.1), (0.2, 0.2), (0.12, 0.42), (0.5, 0.56), (1.1, 0.5), (1.55, 0.6),
         (1.62, 0.9), (1.25, 1.06), (0.78, 1.08), (0.5, 1.3), (0.42, 1.62), (0.2, 1.84), (-0.08, 1.86)]


def snake(c, x, y, s, mirror=False):
    """A garter snake with light stripes, its body in loops and its head raised. It looks to the left."""
    line = sh.spline(np.array(SNAKE), n=12)
    wide = along(line, [0, 0.25, 0.55, 0.85, 0.925, 0.965, 1.0], [0.02, 0.13, 0.19, 0.15, 0.11, 0.15, 0.08])
    c.polygon(at(sh.tube(line, wide), x, y, s, mirror), fill=tint("ink", 0.22), color="ink", width=0.7)
    stop = -14
    for lo, hi in ((-0.75, -0.5), (-0.12, 0.13), (0.5, 0.75)):
        c.polygon(at(belt(line[4:stop], wide[4:stop], lo, hi), x, y, s, mirror), fill=tint(BELLY, 0.6), color=None)
    c.circle(at([(-0.0, 1.885)], x, y, s, mirror)[0], 0.026 * s, color="white", width=0.4, fill="ink", n=14)
    c.path(at([(-0.12, 1.845), (-0.24, 1.84), (-0.32, 1.88)], x, y, s, mirror), color="accent", width=0.9)
    c.path(at([(-0.24, 1.84), (-0.32, 1.80)], x, y, s, mirror), color="accent", width=0.9)


def fern(c, x, y, s, lean=0.35, n=13, colour=None):
    """A fern frond, s high, that leans to one side."""
    u = np.linspace(0, 1, n * 2 + 2)
    stem = np.stack([lean * u ** 2.2, u - 0.25 * abs(lean) * u ** 3], axis=1)
    t, nr = sh.tangents(stem), sh.normals(stem)
    fill = colour or tint(LEAF, 0.55)
    for k in range(4, len(u) - 1):
        size = 0.24 * np.sin(np.pi * (0.1 + 0.9 * (1 - u[k]))) ** 0.8 * (1 if k % 2 else 0.97) + 0.015
        for m in (1, -1):
            d = nr[k] * m * 0.9 + t[k] * 0.45
            q = np.array([-d[1], d[0]])
            leaf = [stem[k], stem[k] + d * size * 0.45 + q * 0.021, stem[k] + d * size, stem[k] + d * size * 0.45 - q * 0.021]
            c.polygon(at(leaf, x, y, s), fill=fill, color=None)
    c.path(at(stem, x, y, s), color=tint(LEAF, 0.35), width=0.8)


# ------------------------------------------------------------------------------------------------ egg, fig, wasp
def egg(c, x, y, s, angle=0.0, spots=0, fill="white", seed=1):
    """An egg of the length s with some spots."""
    t = np.linspace(0, 2 * np.pi, 40, endpoint=False)
    u = 0.5 * np.cos(t)
    c.polygon(at(np.stack([u, 0.37 * np.sin(t) * (1 - 0.22 * u)], axis=1), x, y, s, angle=angle), fill=fill, color="ink", width=0.7)
    rs = np.random.RandomState(seed)
    for _ in range(spots):
        r, a = 0.8 * np.sqrt(rs.uniform()), rs.uniform(0, 2 * np.pi)
        c.circle(at([(0.45 * r * np.cos(a), 0.31 * r * np.sin(a))], x, y, s, angle=angle)[0], rs.uniform(0.02, 0.04) * s, color=None,
                 fill=tint("ink", 0.25), n=10)


FIG = np.array([(0.0, 1.0), (0.1, 1.0), (0.26, 0.93), (0.62, 0.66), (0.82, 0.2), (0.78, -0.3), (0.5, -0.74), (0.15, -0.95),
                (0.0, -0.98)])


def fig_outline(k=1.0, gap=0.0):
    """The outline of a fig; k scales it. gap is half of the width of the opening at the top."""
    right = sh.spline(FIG, n=8) * k
    right = right[right[:, 0] >= gap]
    left = right[::-1] * [-1, 1]
    return np.vstack([right, left])


def cut_fig(c, x, y, s, colour=LEAF, heads=(), hole=None):
    """A fig cut in half, s is half of its height. heads gives the kind of each of the 17 flowers from the upper right
    round to the upper left: "o" open, "l" larva, "s" seed. hole is the angle of an exit hole in the wall."""
    c.polygon(at(fig_outline(), x, y, s), fill=tint(colour, 0.45), color="ink", width=0.8)
    c.polygon(at([(0.035, 1.03), (0.045, 0.6), (-0.045, 0.6), (-0.035, 1.03)], x, y, s), fill="white", color=None)
    c.polygon(at(fig_outline(0.78), x, y, s), fill="white", color="ink", width=0.5)
    c.polygon(at([(0.036, 1.03), (0.045, 0.72), (-0.045, 0.72), (-0.036, 1.03)], x, y, s), fill="white", color=None)
    if hole is not None:
        p = at([(0.5, 0.36), (0.6, 0.52), (0.85, 0.41), (0.72, 0.24)], x, y, s)
        c.polygon(p, fill="white", color=None)
    inner = fig_outline(0.78, gap=0.06)
    ring = sh.resample(inner, n=19, closed=False)[1:-1]
    for k, p in enumerate(ring):
        if hole is not None and k in hole:
            continue
        kind = heads[k] if k < len(heads) else "o"
        d = -p / np.hypot(*p)
        q = p + d * 0.15
        c.path(at([p, q], x, y, s), color=tint(LEAF, 0.1), width=0.9)
        m = at([q], x, y, s)[0]
        if kind == "l":
            c.circle(m, 0.075 * s, color="ink", width=0.5, fill="ink", n=16)
        elif kind == "s":
            c.circle(m, 0.065 * s, color="ink", width=1.0, fill="white", n=16)
        else:
            c.circle(m, 0.04 * s, color=tint(LEAF, 0.1), width=0.6, fill=tint(LEAF, 0.6), n=12)


def wasp(c, x, y, s, angle=0.0, mirror=False, wings=True, pollen=True):
    """A small dark wasp from the side, about s long, that looks to the right."""
    def put(p):
        return at(p, x, y, s, mirror, angle)
    for d in (-0.05, 0.05, 0.14):
        c.path(put([(d, -0.05), (d + 0.05, -0.17), (d - 0.02, -0.27)]), color="ink", width=0.5)
    if wings:
        c.polygon(put(sh.place(ellipse(0.32, 0.1), (-0.2, 0.26), -28)), fill="white", color="ink", width=0.5)
    c.polygon(put(ellipse(0.25, 0.12, x=-0.28, y=-0.02)), fill="ink", color="ink", width=0.4)
    c.polygon(put(ellipse(0.16, 0.12, x=0.06)), fill="ink", color="ink", width=0.4)
    c.polygon(put(ellipse(0.1, 0.1, x=0.3)), fill="ink", color="ink", width=0.4)
    c.path(put([(0.36, 0.07), (0.45, 0.17), (0.55, 0.15)]), color="ink", width=0.5)
    if pollen:
        for p in ((0.0, 0.03), (0.1, -0.02), (0.06, 0.09)):
            c.circle(put([p])[0], 0.045 * s, color=None, fill=tint(BELLY, 0.1), n=10)


# ------------------------------------------------------------------------------------------------ orchid and moth
def orchid(c, x, y, s, spur, width=0.05):
    """A white star flower with its mouth at (x, y); s is the length of a petal. The spur hangs `spur` down."""
    u = np.linspace(0, 1, 12)
    line = np.stack([x - 0.1 * np.sin(np.pi * u) * (1 - u), y - spur * u], axis=1)
    c.polygon(sh.tube(line, np.interp(u, [0, 0.1, 0.8, 1], [width * 1.7, width, width, width * 0.6])), fill=tint(LEAF, 0.55), color="ink",
              width=0.6)
    petal = np.array([(0.0, 0.0), (0.3, 0.13), (0.65, 0.12), (1.0, 0.0), (0.65, -0.12), (0.3, -0.13)])
    for a in (90, 18, 162, -38, 218):
        c.spline(at(petal, x, y, s, angle=a), closed=True, fill="white", color="ink", width=0.7)
        c.path(at([(0.2, 0), (0.8, 0)], x, y, s, angle=a), color="muted", width=0.4)
    lip = np.array([(-0.16, 0.12), (0.16, 0.12), (0.27, -0.15), (0.14, -0.45), (0.0, -0.72), (-0.14, -0.45), (-0.27, -0.15)])
    c.spline(at(lip, x, y, s), closed=True, fill="white", color="ink", width=0.7)
    c.polygon(at(ellipse(0.075, 0.1), x, y, s), fill=tint(LEAF, 0.2), color="ink", width=0.5)
    return line


def moth(c, x, y, s, mirror=False):
    """A hawk moth from the side in flight, about 2 s long, that looks to the left. Its mouth is at (x, y)."""
    def put(p):
        return at(np.asarray(p, float), x, y, s, mirror)
    c.spline(put([(0.55, 0.32), (0.85, 0.9), (1.35, 1.35), (1.62, 1.38), (1.42, 0.92), (1.05, 0.4), (0.85, 0.2)]), closed=True,
             fill=tint(SKIN, 0.45), color="ink", width=0.7)
    body = [(0.02, 0.02), (0.1, 0.22), (0.35, 0.36), (0.75, 0.36), (1.25, 0.18), (1.75, -0.06), (1.95, -0.2), (1.6, -0.18), (1.1, -0.1),
            (0.6, -0.08), (0.25, -0.1)]
    c.spline(put(body), closed=True, fill=tint(SKIN, 0.2), color="ink", width=0.8)
    for d in (1.0, 1.2, 1.4, 1.6):
        k = (d - 1.0) / 0.6
        c.path(put([(d + 0.05, 0.25 - 0.23 * k), (d - 0.03, -0.09 - 0.07 * k)]), color="ink", width=0.5)
    c.spline(put([(0.5, 0.28), (0.45, 0.85), (0.72, 1.45), (0.98, 1.72), (1.05, 1.3), (0.95, 0.7), (0.78, 0.25)]), closed=True,
             fill=tint(SKIN, 0.3), color="ink", width=0.7)
    c.path(put([(0.55, 0.6), (0.92, 1.35)]), color="ink", width=0.4)
    c.circle(put([(0.17, 0.12)])[0], 0.065 * s, color="white", width=0.4, fill="ink", n=16)
    c.path(put([(0.18, 0.26), (0.0, 0.5), (-0.18, 0.62)]), color="ink", width=1.0)


# ------------------------------------------------------------------------------------------------ small pictures
def layers(c, x0, y0, x1, y1, n=5, dark=None):
    """A core of mud with n layers; a darker tint lies lower. dark is the layer, from the top, with a strong edge."""
    h = (y1 - y0) / n
    for k in range(n):
        top = y1 - k * h
        c.polygon([(x0, top - h), (x1, top - h), (x1, top), (x0, top)], fill=tint(SKIN, 0.86 - 0.12 * k), color="ink", width=0.5)
    if dark is not None:
        top = y1 - dark * h
        c.polygon([(x0, top - h), (x1, top - h), (x1, top), (x0, top)], color="accent", width=1.8)


def half_tree(c, x, y, wide, high, joins, mirror=False, tips=4, color="ink"):
    """A tree on its side with its tips on a line at x and its root to the left (to the right with mirror). A join is
    (a, b, depth): two node numbers and the depth of their fork as a share of `wide`. Tips are nodes 0 up from the top.
    Gives back the places of the nodes."""
    m = 1 if mirror else -1
    node = {k: (x, y - high * k / (tips - 1)) for k in range(tips)}
    for a, b, depth in joins:
        (xa, ya), (xb, yb) = node[a], node[b]
        xf = x + m * wide * depth
        c.path([(xa, ya), (xf, ya), (xf, yb), (xb, yb)], color=color, width=1.2)
        node[len(node)] = (xf, (ya + yb) / 2)
    xr, yr = node[len(node) - 1]
    c.path([(xr, yr), (x + m * wide, yr)], color=color, width=1.2)
    return node
