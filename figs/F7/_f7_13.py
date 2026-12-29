"""Helpers of the figures of F7, Chapter 13, "Antibodies". One unit of a drawing is one inch on the page.

Protein X is dark blue (series1), other proteins are grey, a first antibody is ink, a second one is a paler blue grey,
and the enzyme and a fault are orange (series2)."""

import math

import numpy as np
from bhb.figlib import BACK, tint  # noqa: F401

CODE = "F7"
PALE = tint("muted", 0.88)
SHADE = tint("muted", 0.62)
BLUE = tint("series1", 0.8)
WARN = tint("series2", 0.72)
SECOND = "#7E8796"
BROWN = "#8A5A33"
YELLOW = "#F3D85B"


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
    """Words at a place; a strut keeps the words of a row at one height."""
    c.text((x, y), r"\strut " + words, pos=pos, **kw)


def head(c, x, y, words, pos="center", **kw):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, **kw)


def box(c, x0, y0, x1, y1, fill=None, color="ink", width=0.8):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width if color else 0)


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


def place(mass, top, high, most=170, least=32):
    """The height of a band on a sheet: equal steps for equal factors of the mass in kDa."""
    return top - 0.12 - (high - 0.24) * math.log(most / mass) / math.log(most / least)


def ellipse(x, y, a, b, turn=0.0, n=40):
    t = np.linspace(0, 2 * math.pi, n, endpoint=False)
    u, v, w = a * np.cos(t), b * np.sin(t), math.radians(turn)
    return np.stack([x + u * math.cos(w) - v * math.sin(w), y + u * math.sin(w) + v * math.cos(w)], axis=1)


def blob(c, x, y, r, fill, color="ink", seed=0, bump=0.12, width=0.8):
    """A folded protein as a lumpy round shape."""
    rng = np.random.default_rng(seed)
    ph = rng.uniform(0, 6.28, 3)
    t = np.linspace(0, 2 * math.pi, 28, endpoint=False)
    rr = r * (1 + bump * (0.6 * np.sin(2 * t + ph[0]) + 0.5 * np.sin(3 * t + ph[1]) + 0.3 * np.sin(5 * t + ph[2])))
    c.spline(np.stack([x + rr * np.cos(t), y + rr * np.sin(t)], axis=1), closed=True, fill=fill, color=color, width=width)


def antibody(c, x, y, s=0.4, turn=0.0, color="ink", enzyme=False, light=False, width=2.4):
    """A Y that holds on with its hands below; (x, y) is the middle between the hands, s its height."""
    a = math.radians(turn)

    def p(u, v):
        return x + s * (u * math.cos(a) - v * math.sin(a)), y + s * (u * math.sin(a) + v * math.cos(a))

    for q in ((-0.36, 0.0), (0.36, 0.0)):
        c.segment(p(*q), p(0, 0.5), color=color, width=width)
    c.segment(p(0, 0.48), p(0, 1.0), color=color, width=width)
    q = p(0, 1.05)
    if enzyme or light:
        c.circle(q, 0.045, fill="series2", color=None)
    if light:
        for k in range(8):
            b = math.radians(45 * k + 22.5)
            c.segment((q[0] + 0.06 * math.cos(b), q[1] + 0.06 * math.sin(b)), (q[0] + 0.12 * math.cos(b), q[1] + 0.12 * math.sin(b)), color="series2", width=1.0)
    return p


def lobes(c, x, y, nm, turn=0.0, fill="ink", color="ink"):
    """An antibody at true size: two arms (below) and one leg of 8 by 4.6 nm, 15 nm from arm to arm. (x, y) is the
    hinge, nm one nanometre on the page. Gives back the tips of the two arms and the end of the leg."""
    ends = []
    for ang in (-145, -35, 90):
        w = math.radians(ang + turn)
        c.segment((x, y), (x + 2 * nm * math.cos(w), y + 2 * nm * math.sin(w)), color=color, width=2.2)
        c.path(ellipse(x + 4.9 * nm * math.cos(w), y + 4.9 * nm * math.sin(w), 4.0 * nm, 2.3 * nm, ang + turn), closed=True, fill=fill, color=color, width=0.8)
        ends.append((x + 8.9 * nm * math.cos(w), y + 8.9 * nm * math.sin(w)))
    return ends


def well(c, x, y, w, h, level=0.0, fill=None):
    """A well in section; (x, y) is the middle of its bottom."""
    if level:
        box(c, x - w / 2, y, x + w / 2, y + level * h, fill=fill, color=None)
        c.segment((x - w / 2, y + level * h), (x + w / 2, y + level * h), color="muted", width=0.7)
    c.polyline([(x - w / 2, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], color="ink", width=1.6)


def slab(c, x, y, r, brown=True, seed=5, n=95, islands=((-0.35, 0.3, 0.24), (0.38, 0.1, 0.2), (-0.1, -0.45, 0.22))):
    """A round slice of tissue with blue nuclei; the cells of the islands are brown when `brown` is on."""
    c.circle((x, y), r, fill="#EEF0F7", color="muted", width=0.8)
    if brown:
        for u, v, s in islands:
            blob(c, x + u * r, y + v * r, s * r, "#C79A6B", color=BROWN, seed=int(100 * s), width=0.7)
    rng, at = np.random.default_rng(seed), []
    tries = 0
    while len(at) < n and tries < 9000:
        tries += 1
        u, v = rng.uniform(-0.93, 0.93, 2)
        if math.hypot(u, v) < 0.92 and all(math.hypot(u - p, v - q) > 0.13 for p, q in at):
            at.append((u, v))
    for u, v in at:
        c.circle((x + u * r, y + v * r), 0.034 * r + 0.004, fill="#6D7FB8", color=None)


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
