"""Helpers of the figures of F7, Chapter 1, "From sample to number". One unit of a drawing is one inch on the page.

Protein X is dark blue (series1) in each figure and Pgk1 is grey. The numbers of the running case stand here once."""

import math

import numpy as np
from bhb.figlib import BACK, tint

CODE = "F7"
PALE = tint("muted", 0.86)
SHADE = tint("muted", 0.62)
BROTH = "#F4EBD3"  # the warm colour of a yeast broth
CELL = "#EFE0B9"  # a yeast cell

# the running case: bands of X and of Pgk1 in six cultures, three at 25 and three at 37 degrees (made up)
X = (100, 84, 114, 297, 289, 319)
PGK = (100, 105, 95, 110, 85, 110)
COOL, WARM = (1.00, 0.80, 1.20), (2.70, 3.40, 2.90)
COOL_READ = ((1.00, 0.98, 1.02), (0.80, 0.79, 0.81), (1.20, 1.22, 1.18))
WARM_READ = ((2.68, 2.73, 2.69), (3.42, 3.36, 3.42), (2.90, 2.94, 2.86))
SLOPE, CUT = 4.99, 4.26  # the line of known samples, in band units for a nanogram and in band units
KNOWN = ((10, 52), (20, 107), (40, 201), (60, 309), (80, 401))


def mean(v):
    return sum(v) / len(v)


def sd(v):
    m = mean(v)
    return math.sqrt(sum((a - m) ** 2 for a in v) / (len(v) - 1))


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


def ellipse(x, y, a, b, turn=0.0, n=60, t0=0.0, t1=360.0):
    t = np.radians(np.linspace(t0, t1, n, endpoint=t1 - t0 < 360))
    u, v, w = a * np.cos(t), b * np.sin(t), math.radians(turn)
    return np.stack([x + u * math.cos(w) - v * math.sin(w), y + u * math.sin(w) + v * math.cos(w)], axis=1)


def yeast(c, x, y, r, bud=True, inside=True, turn=20.0, dots=0, seed=1, gap=None, width=1.0):
    """A cell of baker's yeast: wall, membrane, nucleus, vacuole and a bud. r is half its length. `dots` molecules of X
    lie in it as blue points. `gap` = (from, to) in degrees leaves a hole in the wall."""
    a, b = r, 0.84 * r
    if bud:
        w = math.radians(turn + 38)
        q = (x + 1.2 * r * math.cos(w), y + 1.16 * r * math.sin(w))
        c.path(ellipse(*q, 0.42 * r, 0.36 * r, turn + 38), closed=True, fill=CELL, color="ink", width=width, layer=BACK)
    if gap:
        lo, hi = gap
        c.path(ellipse(x, y, a, b, turn), closed=True, fill=CELL, color=None, layer=BACK)
        c.path(ellipse(x, y, a, b, turn, t0=hi - turn, t1=360 + lo - turn), color="ink", width=width * 1.5)
    else:
        c.path(ellipse(x, y, a, b, turn), closed=True, fill=CELL, color="ink", width=width * 1.5)
    if inside:
        c.path(ellipse(x, y, a * 0.9, b * 0.89, turn, *((60,) if not gap else (60, gap[1] - turn, 360 + gap[0] - turn))),
               closed=not gap, color="muted", width=0.6)
        c.circle((x - 0.36 * r, y + 0.12 * r), 0.24 * r, fill=tint("muted", 0.6), color="muted", width=0.7)
        c.circle((x + 0.3 * r, y - 0.18 * r), 0.32 * r, fill="white", color="muted", width=0.7)
    if dots:
        rng, at = np.random.default_rng(seed), []
        while len(at) < dots:
            u, v = rng.uniform(-0.82, 0.82, 2)
            p = np.array([u * a, v * b])
            if math.hypot(u, v) > 0.8 or any(np.hypot(*(p - q)) < 0.17 * r for q in at):
                continue
            if inside and (math.hypot(p[0] - 0.3 * r, p[1] + 0.18 * r) < 0.42 * r or math.hypot(p[0] + 0.36 * r, p[1] - 0.12 * r) < 0.33 * r):
                continue
            at.append(p)
        for p in at:
            c.circle((x + p[0], y + p[1]), 0.05 * r, fill="series1", color=None)


def flask(c, x, y, h, fill=BROTH, cells=0, seed=0, level=0.42, width=1.0):
    """A conical flask with its foot at (x, y) and the height h, with `cells` small cells in the broth."""
    w, n = 0.42 * h, 0.13 * h
    shoulder = 0.68 * h

    def side(v):
        return w + (n - w) * v / shoulder

    top = level * h
    c.polygon([(x - side(0) + 0.02 * h, y + 0.015 * h), (x + side(0) - 0.02 * h, y + 0.015 * h), (x + side(top) - 0.015 * h, y + top), (x - side(top) + 0.015 * h, y + top)],
              fill=fill, color=None, width=0, layer=BACK)
    c.segment((x - side(top) + 0.01 * h, y + top), (x + side(top) - 0.01 * h, y + top), color="muted", width=0.7)
    c.path([(x - n - 0.03 * h, y + h), (x - n, y + 0.96 * h), (x - n, y + shoulder), (x - w, y + 0.03 * h), (x - w + 0.04 * h, y),
            (x + w - 0.04 * h, y), (x + w, y + 0.03 * h), (x + n, y + shoulder), (x + n, y + 0.96 * h), (x + n + 0.03 * h, y + h)], width=width)
    if cells:
        rng, at = np.random.default_rng(seed), []
        while len(at) < cells:
            v = rng.uniform(0.06 * h, top - 0.05 * h)
            u = rng.uniform(-1, 1) * (side(v) - 0.06 * h)
            if all(math.hypot(u - p, v - q) > 0.075 * h for p, q in at):
                at.append((u, v))
        for u, v in at:
            c.path(ellipse(x + u, y + v, 0.032 * h, 0.026 * h, 20), closed=True, fill=CELL, color="ink", width=0.6)


def tube(c, x, y, h, level=0.62, liquid=None, pellet=0.0, width=1.0):
    """A small tube with a cone at its foot, the tip at (x, y). Gives back the half width."""
    w, cone = 0.17 * h, 0.4 * h
    tip = 0.05 * h

    def half(v):
        return w if v >= cone else tip + (w - tip) * v / cone

    def body(v0, v1, fill):
        vs = [v0, *([cone] if v0 < cone < v1 else []), v1]
        c.polygon([(x - half(v), y + v) for v in vs] + [(x + half(v), y + v) for v in reversed(vs)], fill=fill, color=None, width=0, layer=BACK)

    body(0.0, level * h, liquid or tint("series1", 0.86))
    if pellet:
        body(0.0, pellet * h, SHADE)
    c.segment((x - w, y + level * h), (x + w, y + level * h), color="muted", width=0.7)
    c.path([(x - w, y + h), (x - w, y + cone), (x - tip, y), (x + tip, y), (x + w, y + cone), (x + w, y + h)], width=width)
    c.rounded_rect(x - w - 0.03 * h, y + h, x + w + 0.03 * h, y + 1.07 * h, 0.015 * h, fill="white", color="ink", width=width)
    return w


def band(c, x, y, wide, dark, color="ink", high=0.055):
    """One band of a blot: a dark value between 0 (white) and 1 (the full colour)."""
    c.rounded_rect(x - wide / 2, y - high / 2, x + wide / 2, y + high / 2, high * 0.45, fill=tint(color, 1 - min(1, dark)), color=None)


# bands of the whole extract on the drawn gel: mass in thousands and strength
CROWD = ((160, 0.35), (130, 0.45), (92, 0.55), (77, 0.5), (66, 0.7), (57, 0.8), (50, 0.6), (36, 0.75), (32, 0.6), (27, 0.5), (21, 0.4), (16, 0.45))
LADDER = (150, 100, 75, 50, 37, 25, 15)


def fall(mass):
    """The share of the way down a gel for a chain of this mass in thousands, on a line for the logarithm."""
    return 0.06 + 0.88 * math.log10(190 / mass) / math.log10(190 / 13)


def gel(c, x, y, w, h, lanes=6, x_bands=X, pgk=PGK, crowd=True, ladder=True):
    """A gel, top to bottom, its lower left corner at (x, y): a ladder in the left lane, then the samples."""
    c.rounded_rect(x, y, x + w, y + h, 0.02, fill=PALE, color="ink", width=0.9)
    n = lanes + (1 if ladder else 0)
    step = w / (n + 0.35)
    wide = 0.72 * step

    def at(k, mass):
        return x + (0.675 + k) * step, y + h * (1 - fall(mass))

    for k in range(n):
        c.rounded_rect(at(k, 100)[0] - wide / 2, y + h - 0.045, at(k, 100)[0] + wide / 2, y + h - 0.012, 0.004, fill=SHADE, color=None)
    if ladder:
        for m in LADDER:
            band(c, *at(0, m), wide, 0.9, "ink", 0.022)
    for k in range(lanes):
        j = k + (1 if ladder else 0)
        if crowd:
            for m, s in CROWD:
                band(c, *at(j, m), wide, 0.5 * s, "muted", 0.022)
        band(c, *at(j, 45), wide, 0.85, "muted", 0.03)
        band(c, *at(j, 102), wide, 0.25 + 0.75 * x_bands[k] / 320, "series1", 0.03)
    return at


def bar(c, x, lo, hi, color="ink", cap=0.05, width=1.0):
    """An error bar from lo to hi with its two caps."""
    c.segment((x, lo), (x, hi), color=color, width=width)
    for y in (lo, hi):
        c.segment((x - cap, y), (x + cap, y), color=color, width=width)


def ask(c, x, y, r=0.085):
    """The mark of a doubt: a small ring with a question mark."""
    c.circle((x, y), r, fill="white", color="ink", width=0.9)
    c.text((x, y), r"\smash{?}\vphantom{H}", pos="center")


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
