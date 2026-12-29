"""Helpers of the figures of F7, Chapter 15, "One cell at a time". One unit of a drawing is one inch on the page.

A dark cell is pale, a cell with GFP is green, a dead cell is orange. The events are made up: they come from a random number
generator with a fixed seed, and every count that the text prints is tested here."""

import math

import numpy as np
from bhb.figlib import BACK, tint  # noqa: F401

CODE = "F7"
PALE = tint("muted", 0.88)
SHADE = tint("muted", 0.62)
BROTH = "#F4EBD3"
CELL = "#EFE0B9"
GFP = "#2E9E4F"
GLOW = "#8FD19E"
DEAD = "#D9722E"
GLASS = "#5E6B7A"

# the running case: median light of X joined to GFP in six cultures, three at 25 and three at 37 degrees (made up)
COOL, WARM = (210, 190, 230), (610, 680, 630)


def inch(c):
    """Fix the scale of the canvas: one unit is one inch."""
    c.scale_for = lambda width, height: (2.54, 2.54)
    return c


def lines(c, p, words, pos="center", align="center", size="small", **kw):
    """Words on several lines, one under the other: "the rate|law"."""
    rows = words.split("|")
    wide = max(len(r) for r in rows) * 0.165 + 0.1
    high = len(rows) * 0.388 + 0.1
    c.text(p, "\\\\".join(rows), pos=pos, size=f"{size},align={align}", box=(wide, high), **kw)


def say(c, x, y, words, pos="center", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, **kw)


def head(c, x, y, words, pos="center", **kw):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, **kw)


def card(c, x0, y0, x1, y1, fill=None, color="muted", width=0.8, r=0.06):
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill or "white", color=color, width=width, layer=BACK)


def ellipse(x, y, a, b, turn=0.0, n=40):
    t = np.linspace(0, 2 * math.pi, n, endpoint=False)
    u, v, w = a * np.cos(t), b * np.sin(t), math.radians(turn)
    return np.stack([x + u * math.cos(w) - v * math.sin(w), y + u * math.sin(w) + v * math.cos(w)], axis=1)


def cell(c, x, y, r, fill=CELL, bud=False, turn=20.0, width=0.9, color="ink"):
    """A cell of baker's yeast from outside, r is half its length."""
    if bud:
        w = math.radians(turn + 35)
        c.path(ellipse(x + 1.2 * r * math.cos(w), y + 1.14 * r * math.sin(w), 0.45 * r, 0.39 * r, turn), closed=True, fill=fill, color=color, width=width)
    c.path(ellipse(x, y, r, 0.85 * r, turn), closed=True, fill=fill, color=color, width=width)


def flask(c, x, y, h, at=(), fills=(), r=0.05, level=0.5):
    """A conical flask with its foot at (x, y); the cells lie at the places `at`, given from the middle of the foot."""
    w, n, top = 0.44 * h, 0.13 * h, 0.7 * h

    def side(v):
        return w + (n - w) * v / top

    lv = level * h
    c.polygon([(x - side(0) + 0.02, y + 0.015), (x + side(0) - 0.02, y + 0.015), (x + side(lv) - 0.01, y + lv), (x - side(lv) + 0.01, y + lv)], fill=BROTH, color=None, width=0, layer=BACK)
    c.segment((x - side(lv), y + lv), (x + side(lv), y + lv), color="muted", width=0.7)
    c.path([(x - n - 0.03, y + h), (x - n, y + 0.96 * h), (x - n, y + top), (x - w, y + 0.03 * h), (x - w + 0.04, y), (x + w - 0.04, y), (x + w, y + 0.03 * h), (x + n, y + top), (x + n, y + 0.96 * h), (x + n + 0.03, y + h)], width=1.1)
    for k, (u, v) in enumerate(at):
        cell(c, x + u, y + v, r, fill=fills[k % len(fills)], turn=20 + 37 * k, width=0.7)


def scattered(n, w, h, gap, seed, taper=0.0):
    """n places in a box round zero that keep a distance; the box gets narrower upwards by `taper`."""
    rng, got = np.random.default_rng(seed), []
    for _ in range(20000):
        v = rng.uniform(0, h)
        u = rng.uniform(-1, 1) * (w - taper * v)
        if all(math.hypot(u - p, v - q) > gap for p, q in got):
            got.append((u, v))
            if len(got) == n:
                break
    return got


def axes(c, x0, y0, w, h, xr, yr, xt=(), yt=(), xlog=False, ylog=False, marks=True):
    """Two axes. Gives back the map from values to places; a value outside is put on the edge."""

    def share(v, r, log):
        v = min(max(v, r[0]), r[1])
        return math.log(v / r[0]) / math.log(r[1] / r[0]) if log else (v - r[0]) / (r[1] - r[0])

    def at(u, v):
        return x0 + w * share(u, xr, xlog), y0 + h * share(v, yr, ylog)

    c.segment((x0, y0), (x0 + w, y0), width=0.9)
    c.segment((x0, y0), (x0, y0 + h), width=0.9)
    for u in xt:
        p = at(u, yr[0])
        c.segment(p, (p[0], p[1] - 0.04), width=0.7)
        if marks:
            c.text((p[0], p[1] - 0.12), f"{u:,}".replace(",", ""), size="footnotesize")
    for v in yt:
        p = at(xr[0], v)
        c.segment(p, (p[0] - 0.04, p[1]), width=0.7)
        if marks:
            c.text((p[0] - 0.06, p[1]), f"{v:,}".replace(",", ""), size="footnotesize", pos="left", gap=0)
    return at


def hill(at, mid, wide, high, lo, hi, n=80):
    """The outline of a peak on a log axis: `wide` in powers of ten."""
    us = np.geomspace(lo, hi, n)
    return [at(u, high * math.exp(-((math.log10(u / mid)) ** 2) / (2 * wide**2))) for u in us]


def steps(at, values, edges):
    """The outline of a histogram as steps."""
    n, _ = np.histogram(values, edges)
    pts = [at(edges[0], 0)]
    for k, v in enumerate(n):
        pts += [at(edges[k], v), at(edges[k + 1], v)]
    return [*pts, at(edges[-1], 0)]


class Events:
    """10,000 made-up events: living cells of which 40 in 100 carry GFP, dead cells, stuck pairs, dust."""

    def __init__(self):
        rng = np.random.default_rng(15)
        kind = np.repeat([0, 1, 2, 3], [1500, 700, 1000, 6800])  # dust, dead, pairs, living
        n = len(kind)
        green = rng.random(n) < 0.40
        # a cell with GFP is a little larger in this culture
        size = 420 * np.exp(rng.normal(0, 0.17, n)) * np.where(green, 1.14, 0.95)
        two = 420 * np.exp(rng.normal(0, 0.17, n))
        light = np.where(green, 1000, 10) * 10 ** rng.normal(0, 0.2, n)
        green2 = rng.random(n) < 0.40
        light2 = np.where(green2, 1000, 10) * 10 ** rng.normal(0, 0.2, n)
        area, high = size.copy(), size * rng.normal(1, 0.05, n)
        pair = kind == 2
        area[pair] = (size + two)[pair]
        high[pair] = np.maximum(size, two)[pair] * rng.normal(1.08, 0.07, pair.sum())
        light[pair] += light2[pair]
        dust, dead = kind == 0, kind == 1
        area[dust] = 60 * np.exp(rng.normal(0, 0.45, dust.sum()))
        high[dust] = area[dust] * rng.normal(1, 0.08, dust.sum())
        light[dust] = 2.5 * 10 ** rng.normal(0, 0.2, dust.sum())
        area[dead] *= 0.86
        high[dead] *= 0.86
        light[dead] = 90 * 10 ** rng.normal(0, 0.28, dead.sum())
        side = 0.9 * area * np.exp(rng.normal(0, 0.13, n)) * np.where(dead, 1.25, 1)
        red = np.where(dead, 1500, 9) * 10 ** rng.normal(0, 0.2, n) + 0.004 * light
        self.kind, self.green, self.area, self.high, self.side, self.light, self.red = kind, green, area, high, side, light, red
        self.order = rng.permutation(n)

    def cells(self, lo=200, hi=1700):
        return (self.area > lo) & (self.area < hi) & (self.side > 0.42 * self.area) & (self.side < 1.6 * self.area)

    def single(self):
        return self.high > 0.8 * self.area

    def living(self, line=150):
        return self.red < line

    def bright(self, line=60):
        return self.light > line


E = Events()


def path(*gates):
    """The counts that remain after each gate."""
    left, out = np.ones(10000, bool), []
    for g in gates:
        left = left & g
        out.append(int(left.sum()))
    return out


A = path(E.cells(), E.single(), E.living(), E.bright())
B = path(E.cells(hi=430), E.single(), E.living(), E.bright())
