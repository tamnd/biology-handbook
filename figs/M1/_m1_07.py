"""Helpers shared by the figures of M1, Chapter 7, "Strong fibres". One unit of a drawing is one inch on the page.

Along a page x runs to the right, y up and z to the reader. A rope that lies along x and winds to the right falls to the right on its
front side: y = cos t, z = sin t, with t growing along x. A rope that winds to the left rises there."""

import csv
import importlib
import math
import os

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "M1"
mp = importlib.import_module("bhb.figlib.mol.protein")
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "M1")
SETS = ("collagen-triple-helix", "keratin-coiled-coil")      # the data sets of this chapter: a new set of another chapter leaves these pictures current
GREY = tint("muted", 0.45)
PALE = tint("muted", 0.72)
FAINT = tint("muted", 0.88)
SHADES = (0.10, 0.48, 0.74)                     # the three strands of collagen: tints of the protein colour


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def inch(c, width=None, height=None, foot=0.0):
    """Fix the scale of the canvas: one unit is one inch. The picture begins at y = foot."""
    c.scale_for = lambda *_: (2.54, 2.54)
    if width:
        c.view(0, width, foot, foot + height)
    return c


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center", **kw):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, **kw)


def lead(c, *pts):
    """A thin line from a label to its part."""
    c.path(list(pts), color="ink", width=0.6)


def rows(folder, name):
    with open(os.path.join(DATA, folder, "extract", name), newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def atoms(folder, name):
    """{chain: {number: {atom: place in angstroms}}} and {chain: {number: residue}}."""
    chain, kind = {}, {}
    for r in rows(folder, name):
        n = int(r["number"])
        chain.setdefault(r["chain"], {}).setdefault(n, {})[r["atom"]] = 10 * np.array([float(r[k]) for k in ("x_nm", "y_nm", "z_nm")])
        kind.setdefault(r["chain"], {})[n] = r["residue"]
    return chain, kind


# A rotation that lays the axis z of a data set along the page to the right.
ALONG = np.array([[0.0, 0, 1], [1, 0, 0], [0, 1, 0]])
END_ON = np.eye(3)                              # the axis points at the reader
assert abs(np.linalg.det(ALONG) - 1) < 1e-9


def roll(rot, deg):
    """Turn a view about the page x."""
    t = math.radians(deg)
    return np.array([[1, 0, 0], [0, math.cos(t), -math.sin(t)], [0, math.sin(t), math.cos(t)]]) @ rot


def unit(v):
    v = np.asarray(v, float)
    return v / np.linalg.norm(v)


def tubes(c, lines, colors, width, casing=1.6, cut=6):
    """Thick lines in space, each an array (n, 3) in page inches: what is near covers what is far."""
    todo = []
    for pts, color in zip(lines, colors, strict=True):
        pts = np.asarray(pts, float)
        for i in range(0, len(pts) - 1, cut):
            q = pts[max(i - 1, 0):i + cut + 2]
            todo.append((q[:, 2].mean(), pts[i:i + cut + 1], q, color))
    for _, inner, q, color in sorted(todo, key=lambda t: t[0]):
        c.path(inner[:, :2], color="white", width=width + 2 * casing)
        c.path(q[:, :2], color=color, width=width)


def winding(x0, x1, y, r, pitch, hand=1, n=2, start=90.0, step=0.012, grow=None):
    """n strands that wind round the line y from x0 to x1: +1 to the right, -1 to the left. grow(x) scales the radius."""
    x = np.arange(x0, x1 + step / 2, step)
    out = []
    for k in range(n):
        t = np.radians(start + 360 * k / n) + hand * 2 * np.pi * (x - x0) / pitch
        g = np.array([grow(a) for a in x]) if grow else 1.0
        out.append(np.stack([x, y + r * g * np.cos(t), r * g * np.sin(t)], axis=1))
    return out


def rope(c, x0, x1, y, r=0.06, pitch=0.5, hand=1, colors=None, width=3.0, casing=0.7, n=None, start=90.0):
    colors = colors or [tint("protein", k) for k in SHADES]
    tubes(c, winding(x0, x1, y, r, pitch, hand, n or len(colors), start), colors, width, casing, cut=4)


def ribbon(c, chain, rot, at, s, color="muted", k0=0.25):
    """An alpha helix as a band that winds, from its CA, C and O atoms (angstroms)."""
    ids = sorted(chain)
    ca = np.array([chain[i]["CA"] for i in ids]) @ rot.T
    co = np.array([unit(chain[i]["O"] - chain[i]["C"]) for i in ids]) @ rot.T
    near, far = ca[:, 2].max(), ca[:, 2].min()
    out = []

    def put(q):
        return np.asarray(at) + s * np.asarray(q)[:, :2]

    for z, (body, edges), side, _ in mp._bands(ca, co, "H" * len(ids), 0.0):
        def draw(z=z, body=body, edges=edges, side=side):
            k = min(0.86, k0 + (0.20 if side < 0 else 0.0) + 0.22 * (near - z) / max(near - far, 6.0))
            if side == 0:
                c.path(put(body), color=tint(color, k), width=30 * s)
                return
            c.path(put(body), closed=True, fill=tint(color, k), color=tint(color, k), width=0.3)
            for e in edges:
                c.path(put(e), color=tint(color, 0.0), width=0.5)
        out.append((z, draw))
    return out


def rod(c, x0, x1, y, h=0.05, tip=0.09, fill=None, color="protein", width=0.8):
    """A collagen molecule as an arrow from its N end to its C end."""
    c.path([(x0, y - h), (x1 - tip, y - h), (x1, y), (x1 - tip, y + h), (x0, y + h)], closed=True, fill=fill or tint("protein", 0.72), color=color, width=width)


def ball(c, x, y, r, fill, color="ink", width=0.8, **kw):
    c.circle((x, y), r, fill=fill, color=color, width=width, **kw)


def wavy(x0, x1, y, r, waves, start=0.0, n=80):
    x = np.linspace(x0, x1, n)
    return np.stack([x, y + r * np.sin(2 * np.pi * waves * (x - x0) / (x1 - x0) + start)], axis=1)


def curve(pts, n=160):
    p = sh.spline(pts, 24)
    return sh.resample(p, n=n)


# ------------------------------------------------------------------------------------------------ small pictures, about the point (x, y)
def tendon(c, x, y, s=1.0, color=None):
    """A bundle of threads that runs from left to right."""
    a, h = 0.62 * s, 0.13 * s
    for k in range(-2, 3):
        q = 0.052 * s * k
        c.path(np.stack([x + np.linspace(-a, a, 30), y + q * (1 - 0.35 * np.cos(np.linspace(-np.pi / 2, np.pi / 2, 30))) * (h / (0.13 * s))], axis=1),
               color=color or tint("protein", (0.25, 0.55)[k % 2]), width=3.4 * s)


def jelly(c, x, y, s=1.0):
    """A dome of jelly on a plate."""
    dome = curve([(-0.30, 0.0), (-0.27, 0.17), (-0.12, 0.27), (0.12, 0.27), (0.27, 0.17), (0.30, 0.0)])
    c.path(dome * s + (x, y), closed=True, fill=tint("accent", 0.72), color="accent", width=1.0)
    c.path([(x - 0.44 * s, y - 0.01), (x - 0.30 * s, y - 0.07 * s), (x + 0.30 * s, y - 0.07 * s), (x + 0.44 * s, y - 0.01)], closed=True, fill="white", color="ink", width=1.0)


def sheets(c, x, y, s=1.0, n=3, color="protein"):
    """Stacked sheets, seen from the edge."""
    for j in range(n):
        yy = y + 0.13 * s * (j - (n - 1) / 2)
        c.path([(x + 0.10 * s * (k - 4), yy + 0.028 * s * (1 if k % 2 else -1)) for k in range(9)], color=color, width=1.6)


def ring_oh(c, x, y, r=0.13):
    p = [(x + r * math.cos(math.radians(90 + 72 * k)), y + r * math.sin(math.radians(90 + 72 * k))) for k in range(5)]
    c.path(p, closed=True, fill="white", color="ink", width=1.3)
    c.path([p[4], (x + r + 0.10, y + 0.09)], color="accent", width=1.6)
    c.text((x + r + 0.08, y + 0.11), r"\textbf{OH}", pos="right", color="accent", gap=0)
