"""Helpers of the figures of F7, Chapter 9, "Copying". One unit of a drawing is one inch on the page.

The strands of DNA that were there at the start are blue (series1) in each figure, and all that was made in the tube
is orange (series2)."""

import math

import numpy as np
from bhb.figlib import BACK, tint

CODE = "F7"
OLD, NEW = "series1", "series2"
PALE = tint("muted", 0.86)
SHADE = tint("muted", 0.62)
DARK = tint("muted", 0.25)
GLOW = "#FFE08A"  # a droplet that shines
HAY = ("#D9B95B", "#C9A544", "#E6CD7E", "#B8933A")


def inch(c):
    """Fix the scale of the canvas: one unit is one inch."""
    c.scale_for = lambda width, height: (2.54, 2.54)
    return c


def lines(c, p, words, pos="center", align="center", size="small", **kw):
    """Words on several lines, one under the other: "the rate|law". The key in a sidecar has two backslashes in the
    place of the bar, and its translation may have another number of lines."""
    rows = words.split("|")
    wide = max(len(r) for r in rows) * 0.165 + 0.1
    high = len(rows) * 0.388 + 0.1
    c.text(p, "\\\\".join(rows), pos=pos, size=f"{size},align={align}", box=(wide, high), **kw)


def say(c, x, y, words, pos="center", **kw):
    """Words at a place; a strut keeps the words of a row at one height."""
    c.text((x, y), r"\strut " + words, pos=pos, **kw)


def head(c, x, y, words, pos="center", **kw):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, **kw)


def card(c, x0, y0, x1, y1, fill=None, color="muted", width=0.8, r=0.06):
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill or "white", color=color, width=width, layer=BACK)


def frame(c, x0, y0, w, h, xr, yr, xticks=(), yticks=(), xform=str, yform=str):
    """Two axes with their marks. Gives back the map from a value to a place."""

    def at(u, v):
        return x0 + w * (u - xr[0]) / (xr[1] - xr[0]), y0 + h * (v - yr[0]) / (yr[1] - yr[0])

    c.segment((x0, y0), (x0 + w, y0), width=0.8)
    c.segment((x0, y0), (x0, y0 + h), width=0.8)
    for u in xticks:
        c.tick(at(u, yr[0]), (0, 1))
        c.label(at(u, yr[0]), xform(u), pos="below", gap=3, size="footnotesize", tick=True)
    for v in yticks:
        c.tick(at(xr[0], v), (1, 0))
        c.label(at(xr[0], v), yform(v), pos="left", gap=3, size="footnotesize", tick=True)
    return at


def heap(x, y, a, h, n, seed, long=(0.16, 0.34)):
    """n straws of a haystack with its foot at (x, y), half its width a and the height h: pairs of end points."""
    rng, out = np.random.default_rng(seed), []
    while len(out) < n:
        u, v = rng.uniform(-1, 1), rng.uniform(0, 1)
        top = (1 - abs(u) ** 2.6) ** 0.8
        if v > top:
            continue
        w = rng.normal(0, 0.55) - 0.9 * u * v
        s = rng.uniform(*long) / 2
        p = np.array([x + a * u, y + 0.03 + h * v])
        d = np.array([math.cos(w), math.sin(w)]) * s
        q = (p - d, p + d)
        if min(q[0][1], q[1][1]) < y:
            continue
        out.append((q[0], q[1], rng.integers(0, 4)))
    return out


def needle(c, x, y, long, turn, color=NEW, width=1.0):
    """A sewing needle with its eye, the middle at (x, y)."""
    w = math.radians(turn)
    d, e = np.array([math.cos(w), math.sin(w)]), np.array([-math.sin(w), math.cos(w)])
    p, t = np.array([x, y]), 0.03 * long * width
    c.polygon([p - 0.5 * long * d, p + 0.3 * long * d + t * e, p + 0.46 * long * d + 1.25 * t * e, p + 0.5 * long * d,
               p + 0.46 * long * d - 1.25 * t * e, p + 0.3 * long * d - t * e], fill=color, color=color, width=0.5)
    c.segment(p + 0.38 * long * d, p + 0.45 * long * d, color="white", width=0.7 * width)


S, LONG, RUN = 0.27, 0.72, 0.6  # half the stretch, half the piece, and how far a copy of an old strand gets


class Strand:
    """A strand from a to b. way = 1: its 3' end is on the right. kind: old, half, right."""

    def __init__(self, a, b, way, kind):
        self.a, self.b, self.way, self.kind = a, b, way, kind

    def copy(self):
        kind = "half" if self.kind == "old" else "right"
        if self.way > 0:  # the primer sits at the right edge of the stretch and points left
            return Strand(max(self.a, -RUN), S, -1, kind)
        return Strand(-S, min(self.b, RUN), 1, kind)


def rounds(n):
    """The pieces after n rounds, each a pair (upper strand, lower strand), old ones first."""
    pieces = [(Strand(-LONG, LONG, 1, "old"), Strand(-LONG, LONG, -1, "old"))]
    for _ in range(n):
        pieces = [q for up, low in pieces for q in ((up, up.copy()), (low.copy(), low))]
    return pieces


def strand(c, x, y, s, width=1.6, scale=1.0, barb=0.035):
    """One strand as a line with half an arrow head at its 3' end."""
    color = OLD if s.kind == "old" else NEW
    a, b = x + scale * s.a, x + scale * s.b
    c.segment((a, y), (b, y), color=color, width=width)
    if barb:
        end = b if s.way > 0 else a
        c.segment((end, y), (end - s.way * 1.5 * barb, y + s.way * barb), color=color, width=width)


def rungs(c, x, y0, y1, a, b, step=0.06):
    for k in range(int((b - a) / step)):
        u = x + a + (k + 0.5) * step
        c.segment((u, y0), (u, y1), color=SHADE, width=0.6)


def piece(c, x, y, pair, gap=0.05, width=1.6, barb=0.03):
    up, low = pair
    rungs(c, x, y - gap / 2, y + gap / 2, max(up.a, low.a), min(up.b, low.b))
    strand(c, x, y + gap / 2, up, width, barb=barb)
    strand(c, x, y - gap / 2, low, width, barb=barb)


def tube(c, x, y, h, level=0.62, liquid=None, width=1.0):
    """A small tube with a cone at its foot, the tip at (x, y). Gives back the half width."""
    w, cone, tip = 0.19 * h, 0.45 * h, 0.05 * h

    def half(v):
        return w if v >= cone else tip + (w - tip) * v / cone

    vs = [0.0, *([cone] if cone < level * h else []), level * h]
    c.polygon([(x - half(v), y + v) for v in vs] + [(x + half(v), y + v) for v in reversed(vs)], fill=liquid or PALE, color=None, width=0, layer=BACK)
    c.segment((x - w, y + level * h), (x + w, y + level * h), color="muted", width=0.7)
    c.path([(x - w, y + h), (x - w, y + cone), (x - tip, y), (x + tip, y), (x + w, y + cone), (x + w, y + h)], width=width)
    c.rounded_rect(x - w - 0.03 * h, y + h, x + w + 0.03 * h, y + 1.08 * h, 0.015 * h, fill="white", color="ink", width=width)
    return w


def band(c, x, y, wide, dark, color="ink", high=0.05):
    c.rounded_rect(x - wide / 2, y - high / 2, x + wide / 2, y + high / 2, high * 0.45, fill=tint(color, 1 - min(1, dark)), color=None)


def gel(c, x, y, w, h, strength, ladder=True, at=0.38, color=NEW):
    """A gel, top to bottom, its lower left corner at (x, y). strength: the band of each lane at the height `at`."""
    c.rounded_rect(x, y, x + w, y + h, 0.02, fill=PALE, color="ink", width=0.9)
    n = len(strength) + (1 if ladder else 0)
    step = w / (n + 0.3)
    wide = 0.7 * step
    xs = [x + (0.65 + k) * step for k in range(n)]
    for u in xs:
        c.rounded_rect(u - wide / 2, y + h - 0.05, u + wide / 2, y + h - 0.015, 0.004, fill=SHADE, color=None)
    if ladder:
        for v, s in ((0.8, 0.7), (0.64, 0.7), (0.51, 0.7), (at, 0.9), (0.15, 0.6)):
            band(c, xs[0], y + v * h, wide, s, "ink", 0.022)
    for u, s in zip(xs[1 if ladder else 0:], strength, strict=True):
        if s:
            band(c, u, y + at * h, wide, s, color)
    return xs


def light(n, p=1.0, top=1.0e12, cycles=40):
    """Copies in a tube after each cycle, with a plateau near `top`."""
    out = [float(n)]
    for _ in range(cycles):
        out.append(out[-1] * (1 + p * (1 - out[-1] / top)))
    return np.array(out) / top


def crossing(y, level):
    """The cycle at which a rising curve reaches the level, on a line for the logarithm between two cycles."""
    k = int(np.argmax(y >= level))
    a, b = math.log(y[k - 1]), math.log(y[k])
    return k - 1 + (math.log(level) - a) / (b - a)


def wells(n, w, dark, most, start=1):
    """n molecules thrown at w wells, with the first seed that leaves `dark` wells empty and no more than `most` in one."""
    for seed in range(start, 100000):
        at = np.random.default_rng(seed).integers(0, w, n)
        k = np.bincount(at, minlength=w)
        if (k == 0).sum() == dark and k.max() == most:
            return k
    raise ValueError("no seed")
