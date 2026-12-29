"""Helpers of the figures of F7, Chapter 10, "Joining". One unit of a drawing is one inch on the page.

The carrier is grey, its mark to choose by is orange with stripes, its start of copying is an open circle and the piece
that is put in is blue. Green fluorescent protein is a green barrel. Angles on a ring run with the clock from the top."""

import math

import numpy as np
from bhb.figlib import BACK, tint

CODE = "F7"
BLUE, ORANGE, GREEN, GREY = "series1", "series2", "series3", "muted"
PALE = tint("muted", 0.88)
SHADE = tint("muted", 0.62)
LINE = tint("muted", 0.35)
CELL = "#FBF3E4"
DARK = "#17251F"
GLOW = "#5BE38C"
DIM = "#5F7467"
AGAR = "#F6EBCB"


def inch(c, w=None, h=None):
    """Fix the scale of the canvas: one unit is one inch."""
    c.scale_for = lambda width, height: (2.54, 2.54)
    if w:
        c.view(0, w, 0, h)
    return c


def lines(c, p, words, pos="center", align="center", size="small", **kw):
    """Words on several lines, one under the other: "the rate|law". The key in a sidecar has two backslashes in the
    place of the bar, and its translation may have another number of lines."""
    rows = words.split("|")
    wide = max(len(r) for r in rows) * 0.165 + 0.1
    high = len(rows) * 0.388 + 0.1
    c.text(p, "\\\\".join(rows), pos=pos, size=f"{size},align={align}", box=(wide, high), **kw)


def say(c, x, y, words, pos="center", **kw):
    """Words at a place; a strut keeps the lines of a row at one height."""
    kw.setdefault("gap", 0 if pos in ("left", "right") else 2.2)
    c.text((x, y), r"\strut " + words, pos=pos, **kw)


def head(c, x, y, words, pos="center", **kw):
    kw.setdefault("gap", 0)
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, **kw)


def card(c, x0, y0, x1, y1, fill=None, color="muted", width=0.8, r=0.06):
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill or "white", color=color, width=width, layer=BACK)


def at(x, y, r, a):
    """The point of a ring at the angle a in degrees, with the clock from the top."""
    b = math.radians(90 - a)
    return x + r * math.cos(b), y + r * math.sin(b)


def bow(c, x, y, r, a0, a1, color=LINE, width=2.4):
    """A part of a ring from a0 to a1, with the clock."""
    c.path([at(x, y, r, a) for a in np.linspace(a0, a1, max(8, int(abs(a1 - a0) / 3)))], color=color, width=width)


def gene(c, x, y, r, a0, a1, w=0.1, color=BLUE, striped=False, blunt=False):
    """A gene on a ring as a thick arrow from a0 to a1; it points the way the gene is read."""
    s = 1 if a1 > a0 else -1
    h = 0 if blunt else min(abs(a1 - a0) * 0.4, math.degrees(1.15 * w / r))
    m = a1 - s * h
    t = np.linspace(a0, m, max(6, int(abs(m - a0) / 4)))
    out = [at(x, y, r + w / 2, a) for a in t] + ([] if blunt else [at(x, y, r + w, m), at(x, y, r, a1), at(x, y, r - w, m)])
    out += [at(x, y, r - w / 2, a) for a in t[::-1]]
    c.polygon(out, fill=tint(color, 0.45), color=color, width=1.0)
    if striped:
        for a in np.arange(min(a0, m) + 8, max(a0, m) - 2, math.degrees(0.09 / r)):
            c.segment(at(x, y, r - w / 2, a), at(x, y, r + w / 2, a), color=color, width=0.8)


def ring(c, x, y, r, insert=None, w=None, width=2.0, mark=True, start=True, gap=False):
    """A small carrier: grey ring, orange mark at the lower left, open circle at the lower right. insert is +1 for a
    blue piece that reads with the clock, -1 for one that reads against it, a colour name for another piece."""
    w = w or 0.24 * r
    if gap:
        bow(c, x, y, r, 28, 332, width=width)
    else:
        bow(c, x, y, r, 0, 360, width=width)
    if mark:
        gene(c, x, y, r, 215, 290, w, ORANGE, striped=r > 0.3)
    if start:
        c.circle(at(x, y, r, 135), 0.16 * r + 0.012, fill="white", color="ink", width=1.0)
    if insert in (1, -1):
        gene(c, x, y, r, -38 * insert, 38 * insert, w, BLUE)


def rod(c, x, y, l, w, fill=CELL, color="ink", width=1.0, turn=0.0, **kw):
    """A bacterium: a rod with round ends."""
    a = math.radians(turn)
    r, half = w / 2, l / 2 - w / 2
    t = np.linspace(-math.pi / 2, math.pi / 2, 24)
    pts = [(half + r * math.cos(b), r * math.sin(b)) for b in t] + [(-half - r * math.cos(b), -r * math.sin(b)) for b in t]
    c.path([(x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a)) for u, v in pts], closed=True,
           fill=fill, color=color, width=width, **kw)


def dish(c, x, y, r):
    c.circle((x, y), r, fill="white", color="ink", width=1.0)
    c.circle((x, y), 0.93 * r, fill=AGAR, color="muted", width=0.7)


def colony(c, x, y, r=0.045, kind="white"):
    if kind == "blue":
        c.circle((x, y), r, fill=BLUE, color="ink", width=0.7)
    elif kind == "green":
        c.circle((x, y), r, fill=GREEN, color="ink", width=0.7)
        c.circle((x, y), 0.4 * r, fill="white", color=None)
    else:
        c.circle((x, y), r, fill="white", color="ink", width=0.8)


def spread(n, r, seed, least):
    """n places in a circle of radius r that keep the distance least from each other."""
    rng, out = np.random.default_rng(seed), []
    while len(out) < n:
        p = rng.uniform(-r, r, 2)
        if np.hypot(*p) < r and all(np.hypot(*(p - q)) > least for q in out):
            out.append(p)
    return out


def barrel(c, x, y, h=0.2, light=True, turn=0.0):
    """Green fluorescent protein as a barrel, 24 wide for 42 long."""
    w = h * 24 / 42
    a = math.radians(turn)

    def p(u, v):
        return x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a)

    k = 0.28 * w
    pts = [(-w / 2, -h / 2 + k), (-w / 2 + k, -h / 2), (w / 2 - k, -h / 2), (w / 2, -h / 2 + k), (w / 2, h / 2 - k), (w / 2 - k, h / 2), (-w / 2 + k, h / 2), (-w / 2, h / 2 - k)]
    c.polygon([p(*q) for q in pts], fill=tint(GREEN, 0.4) if light else "white", color=GREEN, width=1.0)
    for d in (-0.22, 0.02, 0.26):
        c.segment(p(-w / 2, (d - 0.1) * h), p(w / 2, (d + 0.1) * h), color=GREEN, width=0.6)


def rays(c, x, y, r0, r1, n=8, color=GREEN, width=1.0):
    for k in range(n):
        b = 2 * math.pi * (k + 0.5) / n
        c.segment((x + r0 * math.cos(b), y + r0 * math.sin(b)), (x + r1 * math.cos(b), y + r1 * math.sin(b)), color=color, width=width)


def antibody(c, x, y, s=0.3, turn=0.0, color="ink"):
    """A Y that holds on with its two arms below; (x, y) is the point between the tips of the arms, s its height."""
    a = math.radians(turn)

    def p(u, v):
        return x + s * (u * math.cos(a) - v * math.sin(a)), y + s * (u * math.sin(a) + v * math.cos(a))

    for q in ((-0.36, 0.0), (0.36, 0.0)):
        c.segment(p(*q), p(0, 0.5), color=color, width=2.0)
    c.segment(p(0, 0.48), p(0, 1.0), color=color, width=2.0)
    return p(0, 1.0)


class Worm:
    """Caenorhabditis elegans from its left side, head on the left, back above, belly below. on(s, v) is the point at the
    share s of the length and v half widths toward the back."""

    def __init__(self, c, x, y, long, wave=0.075, fat=0.085, fill=PALE, color="ink", gut=True, dark=False, width=1.0):
        self.c, self.long = c, long
        s = np.concatenate([np.linspace(0, 0.03, 24), np.linspace(0.035, 1, 150)])
        self.s = s
        ax = np.stack([x + (s - 0.5) * long, y + wave * long * np.sin(2 * math.pi * (s * 1.05 + 0.12)) * (0.5 + 0.5 * s)], axis=1)
        d = np.gradient(ax, axis=0)
        d /= np.linalg.norm(d, axis=1)[:, None]
        self.ax, self.nm = ax, np.stack([-d[:, 1], d[:, 0]], axis=1)
        self.half = np.interp(s, [0, 0.0015, 0.004, 0.008, 0.015, 0.025, 0.05, 0.12, 0.25, 0.5, 0.7, 0.84, 0.92, 0.97, 1], [0, 0.17, 0.29, 0.4, 0.5, 0.57, 0.67, 0.82, 0.95, 1, 0.94, 0.74, 0.42, 0.16, 0.02]) * fat * long / 2
        out = np.vstack([ax + self.nm * self.half[:, None], (ax - self.nm * self.half[:, None])[::-1]])
        c.path(out, closed=True, fill=fill, color=color, width=width)
        if gut:
            t = np.linspace(0.17, 0.9, 60)
            up = [self.on(q, 0.12 + 0.42 * min(1, 9 * (q - 0.15), 9 * (0.93 - q))) for q in t]
            dn = [self.on(q, 0.12 - 0.42 * min(1, 9 * (q - 0.15), 9 * (0.93 - q))) for q in t[::-1]]
            c.path([*up, *dn], closed=True, fill=DIM if dark else tint("muted", 0.72), color=None)

    def on(self, s, v=0.0):
        p = np.array([np.interp(s, self.s, self.ax[:, k]) for k in (0, 1)])
        n = np.array([np.interp(s, self.s, self.nm[:, k]) for k in (0, 1)])
        return tuple(p + v * np.interp(s, self.s, self.half) * n)

    def run(self, pts, n=50, **kw):
        """A line along the body through (s, v) places."""
        a = np.array(pts, float)
        u = np.linspace(0, 1, n)
        t = np.linspace(0, 1, len(a))
        self.c.path([self.on(np.interp(q, t, a[:, 0]), np.interp(q, t, a[:, 1])) for q in u], **kw)

    def throat(self, color="ink", fill="white"):
        c = self.c
        self.run([(0.0, 0), (0.15, 0)], color=color, width=0.8)
        for s, r in ((0.085, 0.42), (0.135, 0.5)):
            p = self.on(s)
            c.circle(p, r * float(np.interp(s, self.s, self.half)), fill=fill, color=color, width=0.8)


# the six touch cells: name, share of the length, height of the body, the way of its fibre, on the side that we see
TOUCH = (
    ("ALM", 0.42, 0.62, ((0.42, 0.62), (0.07, 0.6)), True),
    ("AVM", 0.33, -0.55, ((0.33, -0.55), (0.32, -0.86), (0.08, -0.8)), False),
    ("PVM", 0.66, -0.35, ((0.66, -0.35), (0.65, -0.86), (0.36, -0.86)), True),
    ("PLM", 0.925, 0.2, ((0.925, 0.2), (0.88, 0.45), (0.47, 0.32)), True),
)


def touch(worm, r=0.035, color=GREEN, fibre=1.1, faint=(), edge="ink"):
    """The touch cells on a worm. A name in faint gives a thin open cell."""
    c = worm.c
    for name, s, v, way, _ in TOUCH:
        worm.run(way, color=color, width=0.6 if name in faint else fibre)
    for name, s, v, _, _ in TOUCH:
        c.circle(worm.on(s, v), r, fill="white" if name in faint else color, color=color if name in faint else edge, width=0.8)


# a gel: lengths of DNA in letters, the shorter the lower
LADDER = (6000, 4000, 3000, 2000, 1500, 1000, 500)


def fall(n, top=7500, low=380):
    """The share of the way down a gel for a piece of n letters: a straight line for the logarithm."""
    return 0.05 + 0.9 * math.log10(top / n) / math.log10(top / low)


def gel(c, x, y, w, h, lanes, names=True):
    """A gel, top to bottom, with its ladder in the left lane; lanes is a list of lists of lengths."""
    c.rounded_rect(x, y, x + w, y + h, 0.02, fill=PALE, color="ink", width=0.9)
    step = w / (len(lanes) + 1 + 0.2)
    wide = 0.72 * step

    def put(k, n, dark="ink", high=0.03):
        px, py = x + (0.6 + k) * step, y + h * (1 - fall(n))
        c.rounded_rect(px - wide / 2, py - high / 2, px + wide / 2, py + high / 2, high * 0.4, fill=dark, color=None)
        return px, py

    for k in range(len(lanes) + 1):
        px = x + (0.6 + k) * step
        c.rounded_rect(px - wide / 2, y + h - 0.04, px + wide / 2, y + h - 0.01, 0.004, fill=SHADE, color=None)
    for n in LADDER:
        _, py = put(0, n, LINE, 0.018)
        if names:
            say(c, x - 0.04, py, f"{n:,}", pos="left")
    for k, lane in enumerate(lanes):
        for n in lane:
            put(k + 1, n)
    return [x + (0.6 + k) * step for k in range(len(lanes) + 1)]
