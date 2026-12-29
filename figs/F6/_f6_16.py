"""Helpers shared by the figures of F6, Chapter 16, "Leaving a trail". One unit of a drawing is one inch on the page.

A commit is a circle on a line; a commit with a mistake has a cross; the way back is an arrow in the accent colour.
The bird is a tree sparrow (Passer montanus): a brown cap, a white cheek with a dark spot, and a black bib.
"""

import csv
import os

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

RECORDS = os.path.join(os.path.dirname(__file__), "..", "..", "data", os.path.basename(os.path.dirname(os.path.abspath(__file__))), "sparrow-records", "extract", "records.csv")
GLASS = tint("ink", 0.94)
STONE = tint("ink", 0.72)
HEAD = tint("ink", 0.88)
CAP = "rna!55!ink"
WING = "rna!45!membrane!60!white"
BELLY = tint("membrane", 0.88)
BROTH = tint("membrane", 0.78)
CLOUDY = tint("membrane", 0.45)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center", color="ink"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, color=color)


def code(c, x, y, words, pos="center", color="ink"):
    """Words of a file or a program, in letters of one width."""
    c.text((x, y), r"\strut\texttt{" + words + "}", pos=pos, color=color)


def put(x, y, s=1.0, angle=0.0, mirror=False):
    return lambda pts: sh.place(np.asarray(pts, float), (x, y), angle, s, mirror)


def oval(x, y, a, b, n=30):
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return np.stack([x + a * np.cos(t), y + b * np.sin(t)], axis=1)


def dates():
    """The dates of the 1,263 records of the extract."""
    with open(RECORDS, encoding="utf8", newline="") as f:
        out = [r["date"] for r in csv.DictReader(f)]
    assert len(out) == 1263
    return out


# ------------------------------------------------------------------------------------------------ paper
def sheet(c, x, y, wide, tall, lines=0, k=1.0, fold=0.13, fill="white", long=(0.72, 0.60, 0.74, 0.50, 0.66)):
    """A sheet of paper with a folded corner; (x, y) is its lower left corner."""
    f = min(fold, 0.25 * wide)
    c.polygon([(x, y), (x + wide, y), (x + wide, y + tall - f), (x + wide - f, y + tall), (x, y + tall)], fill=fill, color="ink", width=1.0 * k)
    c.polygon([(x + wide - f, y + tall), (x + wide - f, y + tall - f), (x + wide, y + tall - f)], fill=STONE, color="ink", width=0.8 * k)
    for i in range(lines):
        v = y + tall - 1.35 * f - (i + 0.3) * (tall - 1.7 * f) / lines
        c.segment((x + 0.12 * wide, v), (x + (0.12 + long[i % len(long)]) * wide, v), color="muted", width=1.2 * k)


def folder(c, x, y, wide, tall, k=1.0):
    """A folder of files; (x, y) is its lower left corner."""
    c.polygon([(x, y), (x + wide, y), (x + wide, y + 0.88 * tall), (x + 0.48 * wide, y + 0.88 * tall), (x + 0.40 * wide, y + tall), (x + 0.06 * wide, y + tall), (x, y + 0.88 * tall)],
              fill=HEAD, color="ink", width=1.0 * k)


def bars(c, x, y, wide, tall, values, color="ink", k=1.0):
    """A small picture of bars over a line."""
    n, top = len(values), max(values)
    step = wide / n
    for i, v in enumerate(values):
        a = x + (i + 0.16) * step
        c.polygon([(a, y), (a + 0.68 * step, y), (a + 0.68 * step, y + tall * v / top), (a, y + tall * v / top)], fill=tint(color, 0.60), color=color, width=0.5 * k)
    c.segment((x, y), (x + wide, y), color="ink", width=0.9 * k)


# ------------------------------------------------------------------------------------------------ versions
def commit(c, x, y, r=0.10, kind="", k=1.0):
    """A version: an empty circle, a circle with a cross (kind "bad") or a filled one (kind "good")."""
    fill = {"good": tint("ink", 0.45), "side": HEAD}.get(kind, "white")
    c.circle((x, y), r, n=40, fill=fill, color="ink", width=1.3 * k)
    if kind == "bad":
        d = 0.50 * r
        for m in (-1, 1):
            c.segment((x - d, y - m * d), (x + d, y + m * d), color="accent", width=2.0 * k)


def bend(p, q, up, n=24):
    """A curved way from p to q that rises by `up`."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    t = np.linspace(0, 1, n)[:, None]
    m = (p + q) / 2 + np.array([0, 2 * up])
    return (1 - t) ** 2 * p + 2 * t * (1 - t) * m + t ** 2 * q


def lock(c, x, y, s, k=1.0):
    """A closed lock with its lower left corner at (x, y), s wide."""
    t = np.linspace(0, np.pi, 24)
    top = [(x + 0.18 * s, y + 0.7 * s)] + [(x + 0.5 * s - 0.32 * s * np.cos(a), y + (0.98 + 0.34 * np.sin(a)) * s) for a in t] + [(x + 0.82 * s, y + 0.7 * s)]
    c.path(top, color="ink", width=1.6 * k)
    c.rounded_rect(x, y, x + s, y + 0.76 * s, 0.10 * s, fill=STONE, color="ink", width=0.9 * k)
    c.circle((x + 0.5 * s, y + 0.44 * s), 0.09 * s, n=20, fill="ink", color=None)
    c.segment((x + 0.5 * s, y + 0.44 * s), (x + 0.5 * s, y + 0.2 * s), color="ink", width=1.2 * k)


def tick(c, x, y, s, color="ink", width=2.0):
    c.path([(x - 0.45 * s, y), (x - 0.10 * s, y - 0.38 * s), (x + 0.55 * s, y + 0.48 * s)], color=color, width=width)


def screen(c, x, y, s, k=1.0):
    """A computer with a screen; (x, y) is the middle of its foot, s its width. Gives back the frame of the screen."""
    c.polygon([(x - 0.10 * s, y + 0.05 * s), (x + 0.10 * s, y + 0.05 * s), (x + 0.08 * s, y + 0.20 * s), (x - 0.08 * s, y + 0.20 * s)], fill=STONE, color="ink", width=0.8 * k)
    c.polygon([(x - 0.24 * s, y), (x + 0.24 * s, y), (x + 0.24 * s, y + 0.05 * s), (x - 0.24 * s, y + 0.05 * s)], fill=STONE, color="ink", width=0.8 * k)
    c.rounded_rect(x - 0.5 * s, y + 0.18 * s, x + 0.5 * s, y + 0.86 * s, 0.05 * s, fill=STONE, color="ink", width=1.0 * k)
    a, b, l, h = x - 0.44 * s, y + 0.24 * s, x + 0.44 * s, y + 0.80 * s
    c.polygon([(a, b), (l, b), (l, h), (a, h)], fill="white", color="ink", width=0.7 * k)
    return a, b, l, h


# ------------------------------------------------------------------------------------------------ the laboratory
def flask(c, x, y, s, cloudy=False, k=1.0):
    """A small conical flask that stands on (x, y), s high, with broth."""
    q = put(x, y, s)
    fill = CLOUDY if cloudy else BROTH
    level, half = 0.34, 0.262
    c.polygon(q([(-0.34, 0.03), (0.34, 0.03), (half, level), (-half, level)]), fill=fill, color=None)
    if cloudy:
        rs = sh.rng("cloud", 4)
        for u, v in rs.uniform((-0.27, 0.06), (0.27, 0.31), (26, 2)):
            if abs(u) < 0.33 - 0.27 * v:
                c.circle(q([(u, v)])[0], 0.012 * s, n=10, fill="membrane", color=None)
    c.path(q([(-half, level), (half, level)]), color="muted", width=0.7 * k)
    c.path(q([(-0.10, 0.98), (-0.10, 0.70), (-0.37, 0.07), (-0.34, 0.0), (0.34, 0.0), (0.37, 0.07), (0.10, 0.70), (0.10, 0.98)]), color="ink", width=1.2 * k)
    c.path(q([(-0.14, 0.99), (0.14, 0.99)]), color="ink", width=1.8 * k)


def vial(c, x, y, s, k=1.0, frozen=True):
    """A small tube with a cap that stands on (x, y), s high."""
    q = put(x, y, s)
    c.rounded_rect(x - 0.20 * s, y, x + 0.20 * s, y + 0.74 * s, 0.08 * s, fill="white", color="ink", width=1.0 * k)
    c.polygon(q([(-0.17, 0.05), (0.17, 0.05), (0.17, 0.46), (-0.17, 0.46)]), fill=tint("water", 0.55), color=None)
    c.polygon(q([(-0.24, 0.72), (0.24, 0.72), (0.24, 0.98), (-0.24, 0.98)]), fill=STONE, color="ink", width=0.9 * k)


# ------------------------------------------------------------------------------------------------ the bird
def sparrow(c, x, y, s, mirror=False, k=1.0, fine=True):
    """A tree sparrow that stands on (x, y), s high, and looks to the right."""
    q = put(x, y, s, 0, mirror)
    for u in (-0.02, 0.12):  # the legs
        c.path(q([(u, 0.20), (u + 0.02, 0.02)]), color="membrane", width=1.3 * k)
        c.path(q([(u - 0.05, 0.0), (u + 0.02, 0.02), (u + 0.10, 0.0)]), color="membrane", width=1.1 * k)
    tail = [(-0.36, 0.34), (-0.82, 0.10), (-0.79, 0.02), (-0.70, 0.03), (-0.26, 0.20)]
    c.polygon(q(tail), fill=WING, color="ink", width=0.8 * k)
    body = sh.spline([(-0.42, 0.33), (-0.30, 0.56), (-0.08, 0.74), (0.02, 0.88), (0.16, 0.985), (0.33, 0.97), (0.43, 0.86), (0.43, 0.74),
                      (0.46, 0.58), (0.42, 0.38), (0.28, 0.22), (0.05, 0.155), (-0.20, 0.20)], 8, closed=True)
    c.polygon(q(body), fill=BELLY, color="ink", width=1.0 * k)
    back = sh.spline([(-0.415, 0.33), (-0.30, 0.56), (-0.08, 0.735), (0.02, 0.80), (0.10, 0.70), (0.06, 0.55), (-0.10, 0.40), (-0.30, 0.28)], 8, closed=True)
    c.polygon(q(back), fill=WING, color=None)
    cap = sh.spline([(-0.005, 0.845), (0.06, 0.930), (0.16, 0.985), (0.33, 0.970), (0.425, 0.870), (0.30, 0.865), (0.16, 0.850), (0.06, 0.770)], 8, closed=True)
    c.polygon(q(cap), fill=CAP, color="ink", width=0.7 * k)
    cheek = sh.spline([(0.07, 0.775), (0.16, 0.845), (0.30, 0.855), (0.36, 0.80), (0.30, 0.71), (0.16, 0.68)], 8, closed=True)
    c.polygon(q(cheek), fill="white", color=None)
    c.polygon(q(sh.spline([(0.13, 0.760), (0.18, 0.800), (0.24, 0.780), (0.23, 0.725), (0.16, 0.715)], 7, closed=True)), fill="ink", color=None)
    c.polygon(q(sh.spline([(0.36, 0.805), (0.435, 0.800), (0.44, 0.70), (0.38, 0.655), (0.32, 0.70)], 7, closed=True)), fill="ink", color=None)
    c.path(q([(0.30, 0.862), (0.44, 0.835)]), color="ink", width=1.4 * k)
    c.polygon(q([(0.415, 0.885), (0.49, 0.865), (0.555, 0.820), (0.48, 0.800), (0.425, 0.800)]), fill=tint("ink", 0.25), color="ink", width=0.6 * k)
    c.polygon(q(oval(0.315, 0.872, 0.026, 0.026, 20)), fill="ink", color="white", width=0.5 * k)
    wing = sh.spline([(0.06, 0.66), (0.10, 0.52), (0.00, 0.38), (-0.22, 0.27), (-0.56, 0.18), (-0.38, 0.32), (-0.24, 0.52), (-0.08, 0.66)], 8, closed=True)
    c.polygon(q(wing), fill=WING, color="ink", width=0.8 * k)
    if fine:
        c.path(q([(-0.13, 0.60), (-0.02, 0.51), (0.08, 0.50)]), color="white", width=2.0 * k)
        for a, b in (((-0.14, 0.50), (-0.34, 0.29)), ((-0.08, 0.46), (-0.34, 0.25)), ((-0.01, 0.43), (-0.28, 0.255))):
            c.path(q([a, b]), color=CAP, width=1.3 * k)
        for u, v in ((-0.18, 0.62), (-0.10, 0.68), (-0.02, 0.73)):
            c.path(q([(u, v), (u - 0.07, v - 0.07)]), color=CAP, width=1.3 * k)


__all__ = ["BROTH", "GLASS", "HEAD", "STONE", "WING", "bars", "bend", "code", "commit", "dates", "flask", "folder", "head", "lock", "oval", "put", "say", "screen", "sheet", "sparrow", "tick", "vial", "w"]
