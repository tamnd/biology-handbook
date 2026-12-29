"""Helpers shared by the figures of L1, Chapter 2, "Climate makes biomes".

Drawings are in inches. Plots are in the units of the data. The nine groups of biomes have one colour and one number in
every figure, so that the map and the plot can be read together, also in grey."""

import csv
import math
import os

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "L1"
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "L1", "climates-and-biomes",
                    "extract")
LINE = 0.165
LEAF = tint("plastid", 0.25)
PALE_LEAF = tint("plastid", 0.60)
WATER = tint("water", 0.35)
AIR = tint("water", 0.88)
SOIL = tint("membrane", 0.60)
SAND = tint("membrane", 0.78)
CLOUD = tint("ink", 0.78)
GROUP = {1: tint("plastid", 0.0), 2: tint("wall", 0.10), 3: tint("rna", 0.45), 4: tint("membrane", 0.72),
         5: tint("signal", 0.35), 6: tint("wall", 0.62), 7: tint("plastid", 0.52), 8: tint("dna", 0.35),
         9: tint("water", 0.62)}
DARK = {1, 8}                      # groups on which a number is white
NAME = {1: "tropical rainforest", 2: "dry tropical forest", 3: "savanna", 4: "desert", 5: "Mediterranean shrubland",
        6: "temperate grassland", 7: "temperate forest", 8: "northern conifer forest", 9: "tundra"}


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def table(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def months(station):
    """The rain (mm) and the temperature (degrees C) of the twelve months of a chosen place."""
    got = [r for r in table("chosen-months.csv") if r["station"] == station]
    assert len(got) == 12, station
    return [float(r["rain_mm"]) for r in got], [float(r["t_c"]) for r in got]


def lines(c, x, y, words, **kw):
    """The lines of a label under each other, the first at the height y."""
    for k, one in enumerate(words):
        c.text((x, y - LINE * k), "\\strut " + one, **kw)


def rect(c, x0, y0, x1, y1, **kw):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], **kw)


def polar(x, y, r, deg):
    return (x + r * math.cos(math.radians(deg)), y + r * math.sin(math.radians(deg)))


def sun(c, x, y, r=0.1, fill="white"):
    c.circle((x, y), r, fill=fill, color="ink", width=0.9)
    for a in range(0, 360, 45):
        c.segment(polar(x, y, 1.35 * r, a), polar(x, y, 1.9 * r, a), color="ink", width=0.8)


def cloud(c, x, y, s=0.3, rain=0, fall=0.25, width=0.8):
    """A cloud about 2.4 s wide, with `rain` lines of rain that fall under it."""
    for q in np.linspace(-0.75, 0.75, rain) if rain else ():
        c.segment((x + q * s, y - 0.12 * s), (x + q * s - 0.05, y - 0.12 * s - fall), color="water", width=1.0)
    pts = [(-1.15, 0.0), (-1.1, 0.32), (-0.72, 0.45), (-0.55, 0.78), (-0.1, 0.9), (0.28, 0.72), (0.5, 0.62), (0.8, 0.58),
           (0.98, 0.34), (1.18, 0.2), (1.12, 0.0), (0.5, -0.06), (-0.4, -0.05)]
    c.spline([(x + s * a, y + s * b) for a, b in pts], color="ink", width=width, closed=True, fill=CLOUD)


def tree(c, x, y, h, crown=0.32, fill=LEAF, seed=1, width=0.7, trunk=0.5):
    """A tree with a round crown. h is its height, crown the half width of the crown and trunk the share of the height
    that is bare."""
    t = 0.035 * h
    rs = np.random.default_rng(seed)
    c.polygon([(x - t, y), (x + t, y), (x + 0.6 * t, y + 0.75 * h), (x - 0.6 * t, y + 0.75 * h)],
              fill=tint("membrane", 0.35), color="ink", width=width)
    high = (1 - trunk) * h / 2
    c.spline(sh.blob(crown, high, rough=0.10, rs=rs, n=30) + np.array([x, y + h - high]), color="ink", width=width,
             closed=True, fill=fill)


def conifer(c, x, y, h, fill=LEAF, width=0.7):
    c.segment((x, y), (x, y + 0.2 * h), color="ink", width=1.6)
    for k, (b, a) in enumerate(((0.12, 0.24), (0.36, 0.19), (0.60, 0.13))):
        c.polygon([(x - a * h, y + b * h), (x + a * h, y + b * h), (x, y + (b + 0.40) * h)], fill=fill, color="ink",
                  width=width)


def tuft(c, x, y, s=0.12, n=5, color="wall", width=1.0):
    """A tuft of grass."""
    for k in range(n):
        a = 50 + 80 * k / (n - 1)
        p, q = polar(x, y, 0.6 * s, a), polar(x, y, s, a + (a - 90) * -0.35)
        c.spline([(x, y), p, q], color=color, width=width)


def person(c, x, y, h):
    """A standing person of the height h, in one grey."""
    from bhb.figlib import bio
    bio.person(c, (x, y), long=h, level=1)


def biome_grid():
    """The map: 180 rows from north to south and 360 columns from west to east, 0 for none and 10 for rock and ice."""
    with open(os.path.join(DATA, "biome-grid.txt"), encoding="utf-8") as f:
        rows = [ln.strip() for ln in f if ln.strip()]
    assert len(rows) == 180 and all(len(r) == 360 for r in rows)
    return np.array([[10 if ch == "x" else int(ch) for ch in r] for r in rows])


def outlines(cells, step=1.0):
    """The closed outlines of a set of cells (column, row): the edges that have a cell on one side only."""
    cells = set(cells)
    nxt = {}
    for x, y in cells:
        for other, a, b in (((x, y - 1), (x, y), (x + 1, y)), ((x + 1, y), (x + 1, y), (x + 1, y + 1)),
                            ((x, y + 1), (x + 1, y + 1), (x, y + 1)), ((x - 1, y), (x, y + 1), (x, y))):
            if other not in cells:
                nxt.setdefault(a, []).append(b)
    out = []
    while nxt:
        a = next(iter(nxt))
        ring, p, last = [a], a, None
        while True:
            ways = nxt[p]
            k = 0
            if len(ways) > 1 and last is not None:      # at a corner that two cells share, turn left
                turn = [last[0] * (b[1] - p[1]) - last[1] * (b[0] - p[0]) for b in ways]
                k = int(np.argmax(turn))
            b = ways.pop(k)
            if not ways:
                del nxt[p]
            last = (b[0] - p[0], b[1] - p[1])
            p = b
            if p == a:
                break
            ring.append(p)
        keep = [q for i, q in enumerate(ring)
                if (ring[i - 1][0] - q[0]) * (ring[(i + 1) % len(ring)][1] - q[1])
                != (ring[i - 1][1] - q[1]) * (ring[(i + 1) % len(ring)][0] - q[0])]
        out.append([(step * x, step * y) for x, y in keep])
    return out


def cactus_stem(c, x, y, h, a, ribs=5, width=0.8, fill=LEAF):
    """An upright ribbed stem with a round top: h high and 2a wide."""
    top = [(x + a * math.cos(t), y + h - a + a * math.sin(t)) for t in np.linspace(0, math.pi, 16)]
    c.polygon([(x - 0.86 * a, y), (x + 0.86 * a, y)] + top, fill=fill, color="ink", width=width)
    for k in range(1, ribs):
        q = -1 + 2 * k / ribs
        c.path([(x + 0.86 * a * q, y), (x + a * q, y + 0.3 * h), (x + a * q, y + h - a),
                (x + a * q * 0.55, y + h - a + a * math.sqrt(1 - q * q) * 0.85)], color="ink", width=0.4)
