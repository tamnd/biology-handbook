"""Helpers of the figures of G2, Chapter 12, "Small RNAs". One unit of a drawing is one inch on the page.

RNA is orange and DNA is blue, as in the kit of the library. A protein is plum. The bases have the colours of the whole
volume, and a purine is drawn longer than a pyrimidine."""

import math

import numpy as np
from bhb.figlib import BACK, tint  # noqa: F401

CODE = "G2"


def inch(c):
    """Fix the scale of the canvas: one unit is one inch."""
    c.scale_for = lambda width, height: (2.54, 2.54)
    return c


def lines(c, p, words, pos="center", align="center", size="small", **kw):
    """Words on several lines, one under the other: "the rate|law". The key in a sidecar has two backslashes in the
    place of the bar, and its translation may have another number of lines."""
    rows = words.split("|")
    words = "\\\\".join(rows)
    wide = max(len(r) for r in rows) * 0.165 + 0.1
    high = len(rows) * 0.388 + 0.1
    c.text(p, words, pos=pos, size=f"{size},align={align}", box=(wide, high), **kw)


RNA, RNA_PALE = "rna", tint("rna", 0.72)
EXON = tint("rna", 0.45)
DNA1, DNA2 = tint("dna", 0.15), tint("dna", 0.5)
PLUM = tint("protein", 0.55)
PALE = tint("muted", 0.86)
SHADE = tint("muted", 0.62)
BASE = {"A": tint("series1", 0.5), "T": tint("series2", 0.5), "U": tint("series2", 0.5), "G": tint("series3", 0.5),
        "C": tint("series4", 0.5)}
FIVE, THREE = r"$5'$", r"$3'$"
PAIR = {"A": "U", "U": "A", "G": "C", "C": "G", "T": "A"}


def say(c, x, y, words, pos="center", **kw):
    """Words at a place; a strut keeps the lines of a row at one height."""
    c.text((x, y), r"\strut " + words, pos=pos, **kw)


def head(c, x, y, words, pos="center", **kw):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, **kw)


def card(c, x0, y0, x1, y1, fill=None, color="muted", width=0.8, r=0.06):
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill or "white", color=color, width=width, layer=BACK)


def letters(c, x, y, seq, step=0.165, r=0.078, long=0.17, up=True, edge="ink", tall=True):
    """A row of bases as boxes with their letters. A purine is longer than a pyrimidine. up=True: the boxes grow
    upward from the line y. Gives back the middle of each foot."""
    out = []
    for k, b in enumerate(seq):
        h = (long + 0.045 if b in "AG" else long - 0.0) if tall else long
        a, z = (y, y + h) if up else (y - h, y)
        c.rounded_rect(x + k * step - r, a, x + k * step + r, z, 0.015, fill=BASE[b], color=edge, width=0.6)
        c.text((x + k * step, (a + z) / 2), r"\smash{" + b + r"}\vphantom{H}")
        out.append((x + k * step, y))
    return out


def blob(c, x, y, a, b, fill=PLUM, color="ink", seed=0, bump=0.07, width=0.9, **kw):
    """A folded protein as a lumpy round shape with the half axes a and b."""
    rng = np.random.default_rng(seed)
    ph = rng.uniform(0, 6.28, 3)
    t = np.linspace(0, 2 * math.pi, 28, endpoint=False)
    rr = 1 + bump * (0.6 * np.sin(2 * t + ph[0]) + 0.5 * np.sin(3 * t + ph[1]) + 0.3 * np.sin(5 * t + ph[2]))
    c.spline(np.stack([x + a * rr * np.cos(t), y + b * rr * np.sin(t)], axis=1), closed=True, fill=fill, color=color,
             width=width, **kw)


def on(c, words, x, y, pos="center", **kw):
    c.text((x, y), r"\smash{" + words + r"}\vphantom{H}", pos=pos, **kw)


VIOLET, WHITE = tint("series4", 0.45), "white"
LEAF, LEAF_EDGE = tint("plastid", 0.5), tint("plastid", 0.1)


def edge(t):
    """The radius of a petunia flower (of size 1) at the angle t, seen from the front: five round lobes."""
    return 0.8 + 0.2 * abs(math.cos(2.5 * (t - math.pi / 2))) ** 0.75


def flower(c, x, y, r, kind="violet"):
    """A petunia from the front. kind: violet, white, or star (white with a violet band along the middle of each lobe)."""
    t = np.linspace(0, 2 * math.pi, 150, endpoint=False)
    rim = [(x + r * edge(a) * math.cos(a), y + r * edge(a) * math.sin(a)) for a in t]
    c.path(rim, closed=True, fill=VIOLET if kind == "violet" else WHITE, color="ink", width=1.1)
    for k in range(5):
        m = math.pi / 2 + 2 * math.pi * k / 5
        if kind == "star":
            a = np.linspace(m - 0.3, m + 0.3, 14)
            band = [(x + 0.985 * r * edge(b) * math.cos(b), y + 0.985 * r * edge(b) * math.sin(b)) for b in a]
            c.path([(x, y), *band], closed=True, fill=VIOLET, color=None)
        ink = "series4" if kind != "white" else "muted"
        for d in (-0.16, 0.0, 0.16):
            u = 0.86 if d == 0 else 0.7
            c.path([(x + r * s * math.cos(m + d * s * 1.3), y + r * s * math.sin(m + d * s * 1.3)) for s in (0.2, 0.5, u)], color=ink, width=0.55)
        n = m + math.pi / 5
        c.path([(x + r * s * math.cos(n), y + r * s * math.sin(n)) for s in (0.45, 0.8)], color="ink", width=0.7)
    c.circle((x, y), 0.17 * r, fill=tint("series3", 0.7), color="ink", width=0.8)
    c.circle((x, y), 0.05 * r, fill="ink", color=None)


def leaf(c, p, ang, length, wide=0.36, fill=LEAF, vein=True):
    """A leaf with its foot at p, along the angle ang (degrees)."""
    s = np.linspace(0, 1, 16)
    w = wide * length * np.sin(math.pi * s ** 0.85) * 0.5
    a = math.radians(ang)
    u, v = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])
    p = np.asarray(p, float)
    side = [p + length * q * u + h * v for q, h in zip(s, w, strict=True)]
    back = [p + length * q * u - h * v for q, h in zip(s, w, strict=True)]
    c.path([*side, *back[::-1]], closed=True, fill=fill, color="ink", width=0.8)
    if vein:
        c.path([p, p + 0.88 * length * u], color=LEAF_EDGE, width=0.8)
    return p + 0.5 * length * u


def worm(c, x, y, length, thick, waves=1.5, amp=0.09, fill=None, gut=True, phase=0.0, clip=1.0):
    """A roundworm on its side: blunt head at the right, pointed tail at the left."""
    s = np.linspace(0, 1, 46)
    cx = x - length / 2 + length * s
    cy = y + amp * length * np.sin(2 * math.pi * waves * s + phase) * (0.55 + 0.45 * s)
    d = np.gradient(cy, cx)
    k = 1 / np.sqrt(1 + d * d)
    w = thick / 2 * np.clip(np.minimum((s / 0.42) ** 0.75, ((1 - s) / 0.10) ** 0.5), 0, 1)
    top = np.stack([cx - w * d * k, cy + w * k], axis=1)
    low = np.stack([cx + w * d * k, cy - w * k], axis=1)
    c.path([*top, *low[::-1]], closed=True, fill=fill or tint("wall", 0.72), color="ink", width=0.9)
    if gut:
        c.path(np.stack([cx, cy], axis=1)[6:39], color=tint("ink", 0.55), width=max(0.8, thick * 9))
        c.path(np.stack([cx, cy], axis=1)[39:44], color="ink", width=1.0)
    return np.stack([cx, cy], axis=1)


def duplex(c, x0, x1, y, gap=0.1, step=0.075, width=1.8, top=RNA, low=None, rungs=True):
    """Two paired strands of RNA as two lines with the pairs between them."""
    if rungs:
        for x in np.arange(x0 + step / 2, x1, step):
            c.segment((x, y - gap / 2), (x, y + gap / 2), color="muted", width=0.7)
    c.segment((x0, y + gap / 2), (x1, y + gap / 2), color=top, width=width)
    c.segment((x0, y - gap / 2), (x1, y - gap / 2), color=low or tint("rna", 0.35), width=width)
