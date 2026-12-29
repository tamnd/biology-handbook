"""Helpers of the figures of M2, Chapter 10. One unit of a canvas is one inch on paper (call inch(c) first).

carbon is a carbon atom as a disc with its number, phos the phosphate, chain a sugar as a row of discs, pile the same
sugar as a pile of counters with no numbers. face, bust, bean and pod are the things of the opening scene, red_cell a
red blood cell seen from above, chromo an X or a Y chromosome. The map of the volume and the shapes of the carriers come
from _m2_map. Sugar is series1, an enzyme plum, peroxide series5, beans series3."""

import math

import numpy as np
from bhb.figlib import BACK, Canvas, tint

from _m2_map import coin, metabolic_map, square  # noqa: F401

PT = 1 / 72.27  # inches in a point
RED, SUGAR, FAT, ENZ = "series5", "series1", "series3", "protein"
SKIN, SKIN2, SHIRT, SHIRT2 = "#e8c4a0", "#f1dcc0", tint("series4", 0.45), tint("series2", 0.45)
BEAN, POD = "#a9c77a", "#7fa650"
CELL, CELL_EDGE = "#f3c9c3", "#b5524a"


def inch(c):
    """Fix the scale of the canvas: one unit is one inch."""
    c.scale_for = lambda width, height: (2.54, 2.54)
    return c


class Part(Canvas):
    """A part of a canvas with its own origin (and scale s): the point p of the part lies at `at` + s p."""

    def __init__(self, c, at=(0.0, 0.0), s=1.0):
        super().__init__()
        self.base, self.at, self.s, self.items = c, np.asarray(at, float), s, c.items

    def P(self, p):
        return self.base.P(self.at + np.asarray(p, float) * self.s)

    def circle(self, c, r, **kw):
        return self.base.circle(self.at + self.s * np.asarray(c, float), r * self.s, **kw)

    def arc(self, c, r, a0, a1, **kw):
        return self.base.arc(self.at + self.s * np.asarray(c, float), r * self.s, a0, a1, **kw)

    def rounded_rect(self, x0, y0, x1, y1, r, **kw):
        (x, y), s = self.at, self.s
        return self.base.rounded_rect(x + s * x0, y + s * y0, x + s * x1, y + s * y1, r * s, **kw)


def lines(c, p, words, pos="center", align="center", size="small", **kw):
    """Words on several lines, one under the other: "the rate|law". The key in a sidecar has two backslashes in the
    place of the bar, and its translation may have another number of lines."""
    rows = words.split("|")
    words = "\\\\".join(rows)
    wide = max(len(r) for r in rows) * 0.165 + 0.1
    high = len(rows) * 0.388 + 0.1
    c.text(p, words, pos=pos, size=f"{size},align={align}", box=(wide, high), **kw)


def card(c, x0, y0, x1, y1, fill=None, color="muted", width=0.8, r=0.07, **kw):
    """A box with round corners."""
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill or tint("ink", 0.96), color=color, width=width, **{"layer": BACK, **kw})


def chapter_map(c, stops, width=5.1, r=0.34, last="ink", gap=0.07, drop=0.0):
    """The stops of a chapter in one row: a round picture for each, an arrow to the next one, and the title under it.
    A stop is (title, icon) or (title, icon, colour); icon(part, colour) draws in inches in the round of radius r. The
    last stop has the colour `last`, and stands `drop` inches lower."""
    pitch = width / len(stops)
    r = min(r, pitch / 2 - 0.07)
    for i, (title, icon, *own) in enumerate(stops):
        end = i == len(stops) - 1
        x, y, y0 = i * pitch, -drop if end else 0.0, 0.0
        color = own[0] if own else last if end else "ink"
        c.circle((x, y), r, color=color, width=1.0)
        icon(Part(c, (x, y)), color)
        if i:
            d = np.array([pitch, y - y0]) / math.hypot(pitch, y - y0)
            c.arrow(
                np.array([x - pitch, y0]) + (r + 0.03) * d, np.array([x, y]) - (r + 0.03) * d, color="muted", width=0.9
            )
        lines(c, (x, y - r - gap), title, pos="below", gap=0)


def blob(c, x, y, w=0.62, h=0.8, k=0.72, **kw):
    """An enzyme as a round body of w by h with a shallow notch at the top."""
    pts = [(-0.50, 0.10), (-0.42, 0.42), (-0.26, 0.48), (-0.14, 0.34), (0.0, 0.29), (0.14, 0.34), (0.26, 0.48),
           (0.42, 0.42), (0.50, 0.08), (0.44, -0.34), (0.16, -0.50), (-0.18, -0.48), (-0.45, -0.32)]
    c.spline([(x + w * u, y + h * v) for u, v in pts], closed=True,
             **{"color": ENZ, "width": 0.9, "fill": tint(ENZ, k), "layer": BACK, **kw})


def limb(c, pts, width, col):
    """An arm or a leg: a thick line with a thin dark edge and round ends."""
    r = width / 2 / 72.27
    for w, tone, a in ((width + 1.4, "ink", r + 0.7 / 72.27), (width, col, r)):
        c.path(pts, color=tone, width=w)
        for p in pts:
            c.circle(p, a, fill=tone, color=None)


def log_place(v, x0, x1, lo, hi):
    """The place of the value v on an axis in factors of ten from lo at x0 to hi at x1."""
    return x0 + (x1 - x0) * math.log10(v / lo) / math.log10(hi / lo)


def carbon(c, p, n=None, r=0.1, dark=False, color=SUGAR, light=0.72, **kw):
    """A carbon atom: a disc with its number in glucose. A dark one is on the move."""
    c.circle(p, r, fill=color if dark else tint(color, light), color=color, width=0.9, **kw)
    if n is not None:
        c.label(p, r"\mathrm{" + str(n) + "}", pos="center", color="white" if dark else "ink")


def phos(c, p, r=0.085):
    """The phosphate: a small disc with P."""
    c.circle(p, r, fill="white", color="energy", width=1.0)
    c.label(p, r"\mathrm{P}", pos="center", color="energy")


def chain(c, x, y, numbers, step=0.235, dark=(), marks=None, p=True, across=False, r=0.1):
    """A sugar as a chain that hangs down from (x, y): one disc for each carbon, and the phosphate at the end. With
    across=True it runs to the right. marks: the colour of single carbons. Gives back the places of the discs."""
    d = np.array([1.0, 0.0]) if across else np.array([0.0, -1.0])
    at = [np.array([x, y]) + k * step * d for k in range(len(numbers) + bool(p))]
    c.path([at[0], at[-1]], color="ink", width=1.1, layer=BACK)
    for q, n in zip(at, numbers):
        carbon(c, q, n, r=r, dark=n in dark, color=(marks or {}).get(n, SUGAR))
    if p:
        phos(c, at[-1], r=min(r, 0.085))
    return at


def pile(c, x, y, n, dark=0, r=0.095, step=0.2, count=True):
    """A sugar of n carbons as a pile of counters that stands on its phosphate at (x, y). The upper `dark` counters are
    on the move. Gives back the place of the top."""
    phos(c, (x, y))
    for k in range(n):
        carbon(c, (x, y + 0.2 + k * step), r=r, dark=k >= n - dark)
    top = y + 0.2 + (n - 1) * step
    if count:
        c.label((x, top + r + 0.1), str(n), pos="center")
    return np.array([x, top])


def both(c, p, q, gap=0.035, color="ink", width=1.1):
    """A double arrow: a step that goes both ways."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    n = np.array([-(q - p)[1], (q - p)[0]]) / np.linalg.norm(q - p)
    c.arrow(p + gap * n, q + gap * n, color=color, width=width)
    c.arrow(q - gap * n, p - gap * n, color=color, width=width)


def oval(c, x, y, a, b, turn=0.0, **kw):
    """An ellipse with the half axes a and b, turned by `turn` degrees."""
    t = math.radians(turn)
    pts = []
    for k in range(28):
        u, v = a * math.cos(k * math.pi / 14), b * math.sin(k * math.pi / 14)
        pts.append((x + u * math.cos(t) - v * math.sin(t), y + u * math.sin(t) + v * math.cos(t)))
    c.path(pts, closed=True, **{"color": "ink", "width": 0.7, **kw})


def bean(c, x, y, s=0.1, turn=0.0):
    """A fresh fava bean: a flat green seed with a dark scar."""
    oval(c, x, y, s, 0.68 * s, turn, fill=BEAN, color="#55742f", width=0.7)
    t = math.radians(turn)
    a, b = (np.array([x, y]) + s * np.array([math.cos(t + e), math.sin(t + e)]) * 0.93 for e in (-0.16, 0.16))
    c.path([a, b], color="#3a4f1f", width=1.4)


def pod(c, x, y, s=0.5, turn=0.0, n=4):
    """An open pod with n beans, of the length 2 s."""
    oval(c, x, y, s, 0.24 * s, turn, fill=POD, color="#55742f", width=0.8)
    oval(c, x, y, 0.92 * s, 0.15 * s, turn, fill="#dfe9c4", color="#55742f", width=0.5)
    t = math.radians(turn)
    for k in range(n):
        d = (k - (n - 1) / 2) * 1.62 * s / n
        bean(c, x + d * math.cos(t), y + d * math.sin(t), 0.62 * s / n, turn)


def face(c, x, y, r, girl=False, white="white", skin=SKIN, sad=False, eyes=True):
    """A head seen from the front. `white` is the colour of the whites of the eyes."""
    hair = tint("ink", 0.12) if girl else "#6b4a2f"
    if girl:
        c.spline([(x + r * u, y + r * v) for u, v in ((-1.02, -1.30), (-1.30, -0.4), (-1.16, 0.62), (-0.62, 1.12), (0, 1.22), (0.62, 1.12),
                 (1.16, 0.62), (1.30, -0.4), (1.02, -1.30), (0.55, -0.9), (-0.55, -0.9))], closed=True, color="ink", width=0.7, fill=hair)
    for k in (-1, 1):
        if not girl:
            oval(c, x + k * 1.0 * r, y - 0.05 * r, 0.14 * r, 0.22 * r, fill=skin)
    c.circle((x, y), r, fill=skin, color="ink", width=0.8)
    if girl:
        for k in (-1, 1):  # two locks that part at the middle
            c.spline([(x + r * u * k, y + r * v) for u, v in ((-0.02, 1.16), (0.60, 1.00), (1.04, 0.42), (1.06, -0.30), (0.90, 0.10), (0.52, 0.55))],
                     closed=True, color=hair, width=0.5, fill=hair)
        c.path([(x, y + 1.18 * r), (x, y + 0.98 * r)], color="#8a8f98", width=0.6)
    top = [(-1.02, 0.10), (-0.92, 0.72), (-0.45, 1.10), (0.10, 1.17), (0.62, 1.02), (0.97, 0.60), (1.02, 0.10), (0.82, 0.42)]
    top += [(0.45, 0.52), (0.05, 0.70), (-0.35, 0.50), (-0.80, 0.48)]
    if not girl:
        c.spline([(x + r * u, y + r * v) for u, v in top], closed=True, color="ink", width=0.7, fill=hair)
    for k in (-1, 1):
        q = (x + k * 0.38 * r, y - 0.02 * r)
        if eyes:
            oval(c, *q, 0.235 * r, 0.16 * r, fill=white, width=0.7)
            c.circle(q, 0.105 * r, fill="ink", color=None)
        else:
            c.circle(q, 0.07 * r, fill="ink", color=None)
    c.path([(x + 0.02 * r, y - 0.14 * r), (x - 0.07 * r, y - 0.34 * r), (x + 0.05 * r, y - 0.36 * r)], color="ink", width=0.6)
    b = -0.07 if sad else 0.09
    c.spline([(x - 0.26 * r, y - 0.60 * r + b * r), (x, y - 0.64 * r - 0.6 * b * r), (x + 0.26 * r, y - 0.60 * r + b * r)],
             color="ink", width=0.9)


def red_cell(c, x, y, r=0.5, color=CELL_EDGE, fill=CELL, dent=True):
    """A red blood cell seen from above, with its dent."""
    c.circle((x, y), r, fill=fill, color=color, width=1.2, layer=BACK)
    if dent:
        c.circle((x, y), 0.5 * r, fill="#f8ddd8", color=None, layer=BACK)


def chromo(c, x, y, kind="X", marked=False, h=0.36):
    """An X chromosome, or the small Y. A marked X carries the variant: it is dark and has a band."""
    col = ENZ if marked else "ink"
    fill = tint(col, 0.35) if marked else tint("ink", 0.72)
    a = h / 2
    if kind == "X":
        for s in (-1, 1):
            q = [(x - s * 0.20 * h, y + a), (x - s * 0.02 * h, y + 0.08 * h), (x - s * 0.02 * h, y - 0.02 * h), (x - s * 0.24 * h, y - a)]
            c.spline(q, color=col, width=5.0)
            c.spline(q, color=fill, width=3.6)
        if marked:
            c.path([(x + 0.10 * h, y - 0.30 * h), (x + 0.30 * h, y - 0.36 * h)], color="ink", width=2.0)
            c.path([(x - 0.10 * h, y - 0.30 * h), (x - 0.30 * h, y - 0.36 * h)], color="ink", width=2.0)
    else:
        for s in (-1, 1):
            q = [(x - s * 0.12 * h, y + 0.32 * h), (x - s * 0.01 * h, y + 0.10 * h), (x - s * 0.06 * h, y - 0.34 * h)]
            c.spline(q, color=col, width=5.0)
            c.spline(q, color=fill, width=3.6)
