"""Helpers of the figures of F7, Chapter 3, "Knowing your material". One unit of a drawing is one inch on the page.

The bottle, the dish and the profile look the same in all figures of the chapter. The numbers come from the data set
false-lines."""

import csv
import math
import pathlib

import numpy as np
from bhb.figlib import BACK, Canvas, tint  # noqa: F401

CODE = "F7"
DATA = pathlib.Path(__file__).resolve().parents[2] / "data/F7/false-lines/extract"
PLACES = ["D3S1358", "D5S818", "D7S820", "D8S1179", "D13S317", "D18S51", "D21S11", "FGA", "vWA"]
PALE = tint("muted", 0.86)
SHADE = tint("muted", 0.62)
FLUID = tint("accent", 0.85)
NIGHT = "#111827"
GLOW = "#BFD7FF"


def inch(c):
    """Fix the scale of the canvas: one unit is one inch."""
    c.scale_for = lambda width, height: (2.54, 2.54)
    return c


def lines(c, p, words, pos="center", align="center", size="small", **kw):
    """Words on several lines, one under the other: "the rate|law". The key in a sidecar has two backslashes in the
    place of the bar."""
    rows = words.split("|")
    wide = max(len(r) for r in rows) * 0.165 + 0.1
    c.text(p, "\\\\".join(rows), pos=pos, size=f"{size},align={align}", box=(wide, len(rows) * 0.388 + 0.1), **kw)


def say(c, x, y, words, pos="center", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, **kw)


def head(c, x, y, words, pos="center", **kw):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, **kw)


def card(c, x0, y0, x1, y1, fill=None, color="muted", width=0.8, r=0.06):
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill, color=color, width=width, layer=BACK)


def profiles():
    """The profiles of the data set: {line: {place: ["10", "12"]}}."""
    with open(DATA / "profiles.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    return {r["line"]: {p: r[p].split(",") for p in PLACES} for r in rows}


def bottle(c, x, y, s=1.0, fill=FLUID):
    """A flat bottle for cells, seen from above, with the middle of its floor at (x, y). At s = 1 it is 0.8 wide."""
    w, h, n = 0.4 * s, 0.42 * s, 0.13 * s
    pts = [(-w, -h), (w, -h), (w, h * 0.72), (n, h * 1.25), (n, h * 1.45), (-n, h * 1.45), (-n, h * 1.25), (-w, h * 0.72)]
    c.polygon([(x + a, y + b) for a, b in pts], fill=fill, color="ink", width=1.1)
    c.rounded_rect(x - n * 1.35, y + h * 1.45, x + n * 1.35, y + h * 1.95, 0.03 * s, fill=SHADE, color="ink", width=1.0)


def dish(c, x, y, r, dark, n=100, seed=3):
    """A round dish with n cells, `dark` of them fast ones. The cells lie on a spiral, and lot chooses the dark ones."""
    c.circle((x, y), r, fill=None, color="ink", width=1.0)
    k = np.arange(n) + 0.5
    rad, ang = (r - 0.035) * np.sqrt(k / n), k * math.pi * (3 - math.sqrt(5))
    chosen = set(np.random.default_rng(seed).permutation(n)[:dark].tolist())
    for i in range(n):
        p = (x + rad[i] * math.cos(ang[i]), y + rad[i] * math.sin(ang[i]))
        on = i in chosen
        c.circle(p, 0.0285 * r / 0.36, n=20, fill="accent" if on else PALE, color="ink" if on else "muted", width=0.35)


def oval(x, y, a, b, turn, n=40):
    t = np.linspace(0, 2 * math.pi, n, endpoint=False)
    u, v = a * np.cos(t), b * np.sin(t)
    return np.stack([x + u * math.cos(turn) - v * math.sin(turn), y + u * math.sin(turn) + v * math.cos(turn)], axis=1)


def inside(p, o, grow=1.0):
    x, y, a, b, turn = o
    dx, dy = p[0] - x, p[1] - y
    u, v = dx * math.cos(turn) + dy * math.sin(turn), -dx * math.sin(turn) + dy * math.cos(turn)
    return (u / (a * grow)) ** 2 + (v / (b * grow)) ** 2 < 1


def around(rng, o, n, lo=1.12, hi=1.75):
    """n points around the oval o, none inside it."""
    x, y, a, b, turn = o
    out = []
    while len(out) < n:
        t, k = rng.uniform(0, 2 * math.pi), rng.uniform(lo, hi)
        u, v = k * a * math.cos(t), k * b * math.sin(t)
        out.append((x + u * math.cos(turn) - v * math.sin(turn), y + u * math.sin(turn) + v * math.cos(turn)))
    return out


def tick_mark(c, x, y, s, color="white"):
    c.polyline([(x - 0.5 * s, y), (x - 0.12 * s, y - 0.42 * s), (x + 0.55 * s, y + 0.5 * s)], color=color, width=1.2)
