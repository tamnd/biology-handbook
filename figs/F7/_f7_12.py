"""Helpers of the figures of F7, Chapter 12, "Interfering". One unit of a drawing is one inch on the page.

Gene and protein X are dark blue (series1), other genes are grey, and the mark or a fault is orange (series2)."""

import math

import numpy as np
from bhb.figlib import BACK, Canvas, tint  # noqa: F401

CODE = "F7"
PALE = tint("muted", 0.88)
SHADE = tint("muted", 0.62)
BLUE = tint("series1", 0.8)
WARN = tint("series2", 0.72)
DARK = "#2B3442"


def inch(c):
    """Fix the scale of the canvas: one unit is one inch."""
    c.scale_for = lambda width, height: (2.54, 2.54)
    return c


def lines(c, p, words, pos="center", align="center", size="small", **kw):
    """Words on several lines, one under the other: "the rate|law"."""
    rows = words.split("|")
    words = "\\\\".join(rows)
    wide = max(len(r) for r in rows) * 0.165 + 0.1
    high = len(rows) * 0.388 + 0.1
    c.text(p, words, pos=pos, size=f"{size},align={align}", box=(wide, high), **kw)


def say(c, x, y, words, pos="center", **kw):
    """Words at a place; a strut keeps the lines of a row at one height."""
    c.text((x, y), r"\strut " + words, pos=pos, **kw)


def head(c, x, y, words, pos="center", **kw):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, **kw)


def card(c, x0, y0, x1, y1, fill=None, color="muted", width=0.8, r=0.06):
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill or "white", color=color, width=width, layer=BACK)


def band(c, x, y, s, wide=0.34, color="series1", high=0.1):
    """A band of the strength s (0 to 1): a dark core in a paler rim. Below 0.015 nothing is seen."""
    if s < 0.015:
        return
    s = min(s, 1.0)
    h = high * (0.35 + 0.65 * s)
    k = 0.8 * (1 - s) ** 1.3
    c.rounded_rect(x - wide / 2, y - h / 2, x + wide / 2, y + h / 2, 0.45 * h, fill=tint(color, 0.45 + 0.5 * k), color=None)
    c.rounded_rect(x - 0.43 * wide, y - 0.32 * h, x + 0.43 * wide, y + 0.32 * h, 0.3 * h, fill=tint(color, k) if k > 0.001 else color, color=None)


def blob(c, x, y, r, fill, color="ink", seed=0, bump=0.12, width=0.8):
    """A folded protein as a lumpy round shape."""
    rng = np.random.default_rng(seed)
    ph = rng.uniform(0, 6.28, 3)
    t = np.linspace(0, 2 * math.pi, 28, endpoint=False)
    rr = r * (1 + bump * (0.6 * np.sin(2 * t + ph[0]) + 0.5 * np.sin(3 * t + ph[1]) + 0.3 * np.sin(5 * t + ph[2])))
    c.spline(np.stack([x + rr * np.cos(t), y + rr * np.sin(t)], axis=1), closed=True, fill=fill, color=color, width=width)


def cross(c, x, y, r=0.07, color="series2", width=1.8):
    c.segment((x - r, y - r), (x + r, y + r), color=color, width=width)
    c.segment((x - r, y + r), (x + r, y - r), color=color, width=width)


def check(c, x, y, r=0.08, color="ink", width=1.8):
    c.polyline([(x - r, y), (x - 0.25 * r, y - 0.7 * r), (x + r, y + 0.8 * r)], color=color, width=width)


def stripes(c, x0, x1, y, h, lean, color="ink"):
    """A stretch with slanted lines: one of the two matching ends."""
    c.rounded_rect(x0, y - h / 2, x1, y + h / 2, 0.01, fill="white", color=None)
    n = max(2, round((x1 - x0) / 0.065))
    step = (x1 - x0) / n
    for k in range(n):
        a, b = x0 + k * step, x0 + (k + 1) * step
        c.segment((a, y - lean * h / 2), (b, y + lean * h / 2), color=color, width=0.7)
    c.rounded_rect(x0, y - h / 2, x1, y + h / 2, 0.01, fill=None, color="ink", width=0.8)


def gene(c, x0, x1, y, h=0.15, fill="series1", color="ink"):
    c.rounded_rect(x0, y - h / 2, x1, y + h / 2, 0.015, fill=fill, color=color, width=0.8)


def rod(c, x0, x1, y, h=0.07):
    """A stretch of chromosome with nothing marked in it."""
    c.rounded_rect(x0, y - h / 2, x1, y + h / 2, 0.01, fill=SHADE, color=None)


def ends(c, x, y, mid, half=0.38, end=0.3, h=0.15, words=None):
    """A stretch between its two matching ends; mid is the colour of the middle."""
    stripes(c, x - half - end, x - half, y, h, 1)
    stripes(c, x + half, x + half + end, y, h, -1)
    gene(c, x - half, x + half, y, h, mid)
    if words:
        say(c, x, y, words, color="white" if mid in ("series1", "series2") else "ink")


def dish(c, x, y, r, n, seed=0, color="series1", dot=0.035):
    """A round dish with n colonies at places drawn by lot, no two of them touching."""
    c.circle((x, y), r, fill="white", color="ink", width=0.9)
    c.circle((x, y), 0.93 * r, fill="#FBF7EC", color="muted", width=0.5)
    rng = np.random.default_rng(seed)
    done = []
    tries = 0
    while len(done) < n and tries < 20000:
        tries += 1
        a, q = rng.uniform(0, 2 * math.pi), (0.9 * r - dot) * math.sqrt(rng.uniform())
        p = (x + q * math.cos(a), y + q * math.sin(a))
        if all(math.dist(p, o) > 2.15 * dot for o in done):
            done.append(p)
            c.circle(p, dot, fill=color, color=None)
    assert len(done) == n


def cell(c, x, y, chromosome, ring=None, w=0.86, h=0.62):
    """A cell with a gene in its chromosome or a gap, and a ring that carries the gene ("full") or not ("empty")."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.45 * h, fill="#FBF7EC", color="ink", width=0.9)
    low = y - 0.13 if ring else y
    rod(c, x - 0.3, x + 0.3, low, 0.06)
    if chromosome:
        gene(c, x - 0.12, x + 0.12, low, 0.12)
    else:
        c.rounded_rect(x - 0.12, low - 0.05, x + 0.12, low + 0.05, 0.01, fill="#FBF7EC", color=None)
        c.segment((x - 0.12, low - 0.06), (x - 0.12, low + 0.06), color="series2", width=1.2)
        c.segment((x + 0.12, low - 0.06), (x + 0.12, low + 0.06), color="series2", width=1.2)
    if ring:
        q = (x, y + 0.13)
        c.circle(q, 0.095, color="muted", width=1.8)
        if ring == "full":
            t = np.linspace(math.radians(20), math.radians(160), 14)
            c.polyline([(q[0] + 0.095 * math.cos(a), q[1] + 0.095 * math.sin(a)) for a in t], color="series1", width=4)
