"""Shared colours and parts for the figures of C1, chapter 16, Many kinds of cells. All lengths are in inches.

One colour keeps one meaning across the chapter. Genes and DNA are blue. A gene that is switched on is gold, with a bent
arrow that shows it is copied; a gene that is switched off is grey. A stem cell is green, a committed cell is orange,
a mature working cell is plum. The rust-red accent marks the egg and the one thing the reader must find. No part is
told by its colour alone. Differentiation is an arrow that points down or to the right; self-renewal is a loop back
onto the same cell; reprogramming is a dashed arrow back up. The cells are our own drawings; they are models, not any
one real cell.
"""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape

CODE = "C1"

TEXT_BLOCK = 5.35     # inches, the width of the text block (docs/figures.md)
GENE = "dna"          # DNA and genes
LIT = "#C98A1B"       # a gene switched on
OFF = "muted"         # a gene switched off
STEM = "plastid"      # a stem cell
COMMIT = "rna"        # a committed or differentiating cell
MATURE = "protein"    # a mature working cell
PLAIN = "ink"         # an early cell with all its choices open


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def pale(code: str, k: float) -> str:
    """A hex colour mixed with white, where k is the share of white, as a hex colour (TikZ cannot tint a raw one)."""
    rgb = (int(code.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4))
    return "#" + "".join(f"{round(v + (255 - v) * k):02X}" for v in rgb)


def lead(c, p, q):
    """A thin grey line from the words at `p` to the part at `q`."""
    c.segment(p, q, color="muted", width=0.5)


def core(c, at, r, name="core", k=0.45):
    """A nucleus."""
    c.spline(shape.place(shape.blob(r, r, 0.06, shape.rng("core", name)), at), color=GENE, width=0.5, closed=True,
             fill=tint(GENE, k))


def cell(c, at, r, kind=STEM, name="cell", nucleus=True, tall=1.0, k=0.84):
    """A nearly round cell in the colour of its kind, with its nucleus."""
    c.spline(shape.place(shape.blob(r, r * tall, 0.045, shape.rng("cell16", name)), at), color=kind, width=1.0,
             closed=True, fill=tint(kind, k))
    if nucleus:
        core(c, (at[0] - 0.08 * r, at[1] + 0.05 * r), 0.4 * r, name)


def egg(c, at, r):
    """The fertilised egg: a large round cell in the accent."""
    c.circle(at, r, color="accent", width=1.3, fill=tint("accent", 0.9))
    c.circle((at[0] - 0.08 * r, at[1] + 0.06 * r), 0.26 * r, color="accent", width=0.8, fill=tint("accent", 0.6))


def loop(c, at, r, color=STEM):
    """Self-renewal: an arrow from the top of the cell of radius r round and back onto it."""
    t = np.radians(np.linspace(222, -46, 26))
    s = 0.52 * r
    c.path([(at[0] + s * math.cos(a), at[1] + 1.42 * r + s * math.sin(a)) for a in t], arrow="->", color=color, width=1.1)


def strand(c, x0, x1, y, high=0.05):
    """A stretch of DNA: two lines with rungs."""
    for s in (-1, 1):
        c.segment((x0, y + s * high / 2), (x1, y + s * high / 2), color=GENE, width=0.9)
    n = max(int((x1 - x0) / 0.055), 2)
    for x in np.linspace(x0 + 0.02, x1 - 0.02, n):
        c.segment((x, y - high / 2), (x, y + high / 2), color=GENE, width=0.4)


def gene(c, at, wide=0.3, high=0.1, state="plain", copy=False):
    """A gene as a bar with its middle at `at`. state: "plain" blue, "on" gold, "off" grey, "gone" an empty place.
    copy=True draws the bent arrow of a gene that is copied."""
    x, y = at
    color, fill = {"plain": (GENE, tint(GENE, 0.6)), "on": (LIT, pale(LIT, 0.35)), "off": (OFF, tint(OFF, 0.75)),
                   "gone": (OFF, None)}[state]
    kw = dict(dash="dotted") if state == "gone" else {}
    c.rounded_rect(x - wide / 2, y - high / 2, x + wide / 2, y + high / 2, 0.3 * high, color=color,
                   width=1.1 if state == "on" else 0.7, fill=fill, **kw)
    if copy:
        c.path([(x - wide / 2 + 0.03, y + high / 2 + 0.01), (x - wide / 2 + 0.03, y + high / 2 + 0.09),
                (x + 0.35 * wide, y + high / 2 + 0.09)], arrow="->", color=LIT, width=1.0)


# ------------------------------------------------------------------------------------------------ the kinds of cell
def _skin(c, pts, k=0.85, width=0.9):
    c.polygon(pts, color=MATURE, width=width, fill=tint(MATURE, k))


def red(c, at, s):
    """A red blood cell from above, 7.5 micrometres wide; s is the length of one micrometre, as in all the kinds."""
    c.circle(at, 3.75 * s, color="energy", width=0.9, fill=tint("energy", 0.6))
    c.circle(at, 1.6 * s, color=None, fill=tint("energy", 0.85))


def white(c, at, s, wide=12.0, kind="neutrophil"):
    """A white blood cell. kind: neutrophil (three lobes), eosinophil (two lobes, large grains), basophil (dark grains
    over the nucleus), macrophage (large, uneven, with pockets), B, T (a large round nucleus) or NK (with grains)."""
    r = wide / 2 * s
    rs = shape.rng("white", kind)
    rough = 0.16 if kind == "macrophage" else 0.04
    _skin(c, shape.spline(shape.place(shape.blob(r, r, rough, rs), at), closed=True))

    def spot(u, v, q, color, fill, width=0.4):
        c.circle((at[0] + u * r, at[1] + v * r), q * r, color=color, width=width, fill=fill)
    blue = tint(GENE, 0.4)
    if kind == "neutrophil":
        c.path([(at[0] - 0.38 * r, at[1] + 0.2 * r), (at[0], at[1] - 0.3 * r), (at[0] + 0.38 * r, at[1] + 0.22 * r)],
               color=GENE, width=1.4)
        for u, v in ((-0.38, 0.2), (0, -0.3), (0.38, 0.22)):
            spot(u, v, 0.27, GENE, blue)
    elif kind == "eosinophil":
        for u in (-0.33, 0.33):
            spot(u, 0.22, 0.32, GENE, blue)
        for u, v in ((-0.5, -0.36), (-0.2, -0.32), (0.12, -0.36), (0.46, -0.34), (-0.3, -0.62), (0.02, -0.66), (0.32, -0.6)):
            spot(u, v, 0.12, COMMIT, tint(COMMIT, 0.3))
    elif kind == "basophil":
        spot(-0.22, 0.12, 0.38, GENE, blue)
        spot(0.28, -0.08, 0.34, GENE, blue)
        for _ in range(15):
            t, q = rs.uniform(0, 2 * math.pi), 0.78 * math.sqrt(rs.uniform())
            spot(q * math.cos(t), q * math.sin(t), 0.095, GENE, GENE)
    elif kind == "macrophage":
        spot(-0.28, 0.16, 0.36, GENE, blue)
        for u, v in ((0.32, 0.38), (0.45, -0.12), (0.1, -0.45), (-0.4, -0.5)):
            spot(u, v, 0.14, MATURE, "white")
    else:
        spot(0, 0, 0.62, GENE, blue)
        if kind == "NK":
            for u, v in ((0.74, 0.2), (0.7, -0.24), (0.42, -0.68), (0.5, 0.6)):
                spot(u, v, 0.1, MATURE, MATURE)
        if kind == "T":        # the receptors on its skin
            for t in range(0, 360, 45):
                a = np.array([math.cos(math.radians(t)), math.sin(math.radians(t))])
                c.segment(tuple(at + 1.0 * r * a), tuple(at + 1.26 * r * a), color=MATURE, width=0.9)
        if kind == "B":        # antibodies on its skin, as small Y shapes
            for t in range(0, 360, 60):
                a = np.array([math.cos(math.radians(t)), math.sin(math.radians(t))])
                n = np.array([-a[1], a[0]])
                p = at + 1.2 * r * a
                for q in (at + 1.0 * r * a, p + r * (0.16 * a + 0.13 * n), p + r * (0.16 * a - 0.13 * n)):
                    c.segment(tuple(p), tuple(q), color=MATURE, width=0.8)


def platelets(c, at, s):
    """Three platelets, bits of a cell with no nucleus."""
    for i, (u, v) in enumerate(((-2.6, 1.2), (2.4, 1.8), (0.2, -2.4))):
        _skin(c, shape.place(shape.blob(1.9 * s, 1.3 * s, 0.12, shape.rng("platelet", i)), np.add(at, (u * s, v * s)), 40 * i))


def nerve(c, at, s, axon=60.0, turn=-90.0):
    """The body of a nerve cell with its branches; the axon leaves in the direction `turn` and runs out of the
    picture."""
    parts = [shape.blob(9.5, 8.5)]
    rs = shape.rng("nerve")
    for t in np.array([25, 75, 125, 170, 215]) + turn + 180 - 120:
        a = np.array([math.cos(math.radians(t)), math.sin(math.radians(t))])
        n = np.array([-a[1], a[0]])
        fork = a * 17 + n * rs.uniform(-2, 2)
        parts.append(shape.tube([a * 5, fork], np.array([5.5, 2.0])))
        for side in (-1, 1):
            parts.append(shape.tube([fork, fork + a * rs.uniform(6, 9) + side * n * rs.uniform(4, 6)], np.array([2.0, 0.9])))
    a = np.array([math.cos(math.radians(turn)), math.sin(math.radians(turn))])
    n = np.array([-a[1], a[0]])
    line = [a * 6, a * 14, a * (0.5 * axon) + n * 1.5, a * axon]
    parts.append(shape.tube(shape.spline(np.array(line), 6), 2.0))
    out = shape.union(parts, 0.45, blend=1.2, step=0.9)
    _skin(c, shape.place(out, at, 0, s), width=0.8)
    core(c, at, 4.0 * s, "nerve")


def muscle(c, at, s, wide=50.0, long=110.0, nuclei=6):
    """A piece of a muscle fibre, upright, with its stripes and its many nuclei at the rim; both ends run on."""
    x, y = at
    a, b = wide / 2 * s, long / 2 * s
    c.polygon([(x - a, y - b), (x + a, y - b), (x + a, y + b), (x - a, y + b)], color=None, fill=tint(MATURE, 0.85))
    for v in np.linspace(-b, b, int(long / 6) + 1)[1:-1]:
        c.segment((x - 0.8 * a, y + v), (x + 0.8 * a, y + v), color=tint(MATURE, 0.45), width=0.6)
    for u in (-a, a):
        c.segment((x + u, y - b), (x + u, y + b), color=MATURE, width=0.9)
    for i in range(nuclei):
        side = 1 if i % 2 else -1
        q = shape.place(shape.blob(max(4.5 * s, 0.035), max(1.8 * s, 0.014)),
                        (x + side * 0.88 * a, y - b + (i + 0.6) * 2 * b / (nuclei + 0.2)), 90)
        c.spline(q, color=GENE, width=0.4, closed=True, fill=tint(GENE, 0.45))


def gut(c, at, s):
    """A cell of the gut lining, 10 by 25 micrometres, with its brush on top."""
    x, y = at
    a, b = 5.0 * s, 12.5 * s
    for u in np.linspace(-0.86, 0.86, 8):
        c.segment((x + u * a, y + b), (x + u * a, y + b + 2.6 * s), color=MATURE, width=0.7)
    c.rounded_rect(x - a, y - b, x + a, y + b, 0.25 * a, color=MATURE, width=0.9, fill=tint(MATURE, 0.85))
    c.spline(shape.place(shape.blob(3.2 * s, 4.4 * s), (x, y - 5 * s)), color=GENE, width=0.5, closed=True,
             fill=tint(GENE, 0.45))


def bone(c, at, s):
    """A bone cell with its fine arms."""
    rs = shape.rng("bone")
    parts = [shape.blob(7.5, 5.0, 0.08, rs)]
    for t in range(0, 360, 24):
        a = math.radians(t + rs.uniform(-6, 6))
        far = rs.uniform(13, 19)
        bend = rs.uniform(-0.25, 0.25)
        parts.append(shape.tube([(4 * math.cos(a), 3 * math.sin(a)), (0.6 * far * math.cos(a), 0.6 * far * math.sin(a)),
                                 (far * math.cos(a + bend), far * math.sin(a + bend))], 1.1))
    _skin(c, shape.place(shape.union(parts, 0.3, blend=1.0, step=0.6), at, 0, s), width=0.7)
    core(c, at, 2.8 * s, "bone")


def fat(c, at, s, wide=80.0):
    """A fat cell: one drop of fat, with a thin skin of cytoplasm and the nucleus pushed to the rim."""
    r = wide / 2 * s
    c.circle(at, r, color=MATURE, width=0.9, fill=tint(MATURE, 0.8))
    c.circle(at, 0.93 * r, color=None, fill=tint(COMMIT, 0.82))
    c.spline(shape.place(shape.blob(6.5 * s, 2.4 * s), (at[0] + 0.93 * r * math.cos(-0.5), at[1] + 0.93 * r * math.sin(-0.5)),
                         math.degrees(-0.5) + 90), color=GENE, width=0.5, closed=True, fill=tint(GENE, 0.45))


def flat(c, at, s, wide=38.0):
    """A flat cell of the outer skin, seen from above."""
    out = shape.blob(wide / 2, wide / 2.3, 0.05, shape.rng("flat"), power=2.0, n=7)
    c.polygon(shape.place(out, at, 8, s), color=MATURE, width=0.9, fill=tint(MATURE, 0.85))
    core(c, at, 4.0 * s, "flat")
