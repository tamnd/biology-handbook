"""Shared helpers for the figures of C1, chapter 14, Halving the set (meiosis). The drawings are our own and schematic,
not to scale, except the two karyotypes, which keep the relative lengths of the human chromosomes.

One colour keeps one meaning across the chapter: a chromosome that came from the mother is the blue of DNA, a chromosome
that came from the father is green and paler. The rust-red accent is never a chromosome; it marks the one thing the
reader must find. A chromosome before the copy is one rod; after the copy it is two sister chromatids joined at the
centromere, a small dark dot. All lengths are in inches.
"""

import math

import numpy as np

from _c1_kit import KARYOTYPE, inches, rod
from bhb.figlib import tint
from bhb.figlib.bio import shape

CODE = "C1"

TEXT_BLOCK = 5.35      # inches, the width of the text block (docs/figures.md)
MOTHER = "dna"         # a chromosome that came from the mother
FATHER = "plastid"     # a chromosome that came from the father
PALE = {MOTHER: 0.35, FATHER: 0.62}      # the share of white in the fill
SPINDLE = "protein"    # a spindle fibre
CELL = tint("muted", 0.88)               # the cytoplasm

LONG = 0.42            # the lengths of the two pairs of the chapter
SHORT = 0.23
# The four chromatids of a pair after one crossing over: sisters of the mother's, then of the father's chromosome.
SWAPPED = ((MOTHER, ((0.66, MOTHER), (0.34, FATHER))), (((0.66, FATHER), (0.34, MOTHER)), FATHER))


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


def rope(c, line, wide, pieces, width=0.7):
    """One chromatid along a line: a rod with round ends. `pieces` is a colour, or a list of (share, colour) from the
    start of the line, for a chromatid that is a patchwork."""
    if isinstance(pieces, str):
        pieces = ((1.0, pieces),)
    p = shape.resample(np.asarray(line, float), 200)
    u = (1 - np.cos(np.linspace(0, np.pi, 90))) / 2                      # finer at the round ends
    p = np.stack([np.interp(u, np.linspace(0, 1, 200), p[:, k]) for k in (0, 1)], axis=1)
    t = np.gradient(p, axis=0)
    n = np.stack([-t[:, 1], t[:, 0]], axis=1) / np.hypot(*t.T)[:, None]
    s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
    r, d = wide / 2, np.minimum(s, s[-1] - s)
    h = np.where(d < r, np.sqrt(np.maximum(r ** 2 - (r - np.minimum(d, r)) ** 2, 0)), r)[:, None]
    a, b, low = p + n * h, p - n * h, 0.0
    for share, col in pieces:
        i, j = (int(np.argmin(np.abs(u - v))) for v in (low, min(low + share, 1)))
        c.polygon(np.vstack([a[i:j + 1], b[i:j + 1][::-1]]), fill=tint(col, PALE.get(col, 0.4)), color=None)
        for side in (a, b):
            c.polyline(side[i:j + 1], color=col, width=width)
        low += share


def single(c, at, long, pieces, angle=0.0, wide=0.075, dot=True):
    """A chromosome before the copy, or after the sisters have parted: one rod with its centromere."""
    line = shape.place([(0, long / 2), (0, 0), (0, -long / 2)], at, angle)
    rope(c, line, wide, pieces)
    if dot:
        c.circle(at, wide * 0.26, fill="ink", color=None)


def dyad(c, at, long, sisters, angle=0.0, wide=0.075, open=0.03):
    """A copied chromosome: two sister chromatids joined at the centromere. `sisters` is a colour, or the pieces of the
    two chromatids, each from the top."""
    if isinstance(sisters, str):
        sisters = (sisters, sisters)
    for s, pieces in zip((-1, 1), sisters):
        line = [(s * (wide * 0.5 + open * abs(t) ** 1.4), -t * long / 2) for t in np.linspace(-1, 1, 11)]
        rope(c, shape.place(line, at, angle), wide, pieces)
    c.circle(at, wide * 0.42, fill="ink", color=None)


def cell(c, at, rx, ry=None, color="ink", width=1.2, fill=CELL):
    """A cell as a soft round outline."""
    t = np.linspace(0, 2 * np.pi, 120, endpoint=False)
    c.polygon(np.stack([at[0] + rx * np.cos(t), at[1] + (ry or rx) * np.sin(t)], axis=1), fill=fill, color=color,
              width=width)


def crowd(c, at, r, colors, name, patch=False):
    """All chromosomes of a cell as short rods, 23 for each colour in `colors`, scattered in a circle of the radius r.
    With `patch` each is a patchwork of the mother and the father."""
    rs = shape.rng(name)
    items = [(k, col) for col in colors for k in KARYOTYPE if k != ("Y" if col == MOTHER else "X")]
    order = np.argsort(rs.uniform(size=len(items)))
    for q, i in enumerate(order):
        key, col = items[i]
        a, d = 2.399963 * q + 0.4, r * math.sqrt((q + 0.35) / len(items))
        long = 0.055 + 0.085 * KARYOTYPE[key][0] / 248
        pieces = col
        if patch:
            cut, two = rs.uniform(0.3, 0.7), (MOTHER, FATHER)
            k = int(rs.uniform() < 0.5)
            pieces = ((cut, two[k]), (1 - cut, two[1 - k]))
        u = rs.uniform(0, math.pi)
        v = np.array([math.cos(u), math.sin(u)]) * long / 2
        p = np.array([at[0] + d * math.cos(a), at[1] + d * math.sin(a)])
        rope(c, [p - v, p, p + v], 0.034, pieces, width=0.35)


def key(c, at, items=((MOTHER, "from the mother"), (FATHER, "from the father")), step=1.4):
    """A key in one row: a short rod and its words."""
    for k, (col, words) in enumerate(items):
        x = at[0] + step * k
        rope(c, [(x, at[1]), (x + 0.12, at[1]), (x + 0.24, at[1])], 0.075, col)
        c.text((x + 0.28, at[1]), words, pos="right", gap=1)


def karyotype(c, wide, high, trisomy21=False):
    """A human karyotype: 22 numbered pairs and the sex pair, one X and one Y. The lengths and the waists are to scale
    among themselves; the bands are invented, but the two members of a pair have the same ones."""
    inches(c, wide, high)
    rows = [("1", "2", "3", "4", "5", "6"), ("7", "8", "9", "10", "11", "12"),
            ("13", "14", "15", "16", "17", "18"), ("19", "20", "21", "22", "X", "Y")]
    step = (wide - 0.12 - 0.62) / 5
    for y0, row in zip((2.56, 1.78, 1.12, 0.55), rows):
        for k, name in enumerate(row):
            long, waist = KARYOTYPE[name]
            x, tall = 0.31 + step * k, long * 0.6 / 248
            x += {"X": 0.17, "Y": -0.17}.get(name, 0)
            rng = np.random.RandomState(sum(map(ord, name)) * 7)
            cuts = np.sort(rng.uniform(0.04, 0.96, max(4, long // 14)))
            bands = [(a, b) for a, b in zip(cuts[::2], cuts[1::2])]
            shades = {"X": (MOTHER,), "Y": (FATHER,)}.get(name, (MOTHER, FATHER))
            if trisomy21 and name == "21":
                shades = (MOTHER, MOTHER, FATHER)
            for j, col in enumerate(shades):
                u = x + (j - (len(shades) - 1) / 2) * (0.24 if len(shades) < 3 else 0.17)
                for s in (-1, 1):                         # two sister chromatids
                    rod(c, (u + s * 0.038, y0 + tall / 2), tall, 0.076, waist / long, bands, color=col, width=0.5)
                v = y0 + tall * (1 - waist / long)
                c.segment((u - 0.033, v), (u + 0.033, v), color="ink", width=1.4)
            c.text((x, y0 - 0.1), name, pos="center", size="footnotesize")
            if len(shades) == 3:
                c.circle((x, y0 + tall / 2), 0.285, color="accent", width=1.4)
    key(c, (wide / 2 - 1.4, 0.1))
