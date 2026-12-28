"""Helpers shared by the figures of E1, Chapter 16, "Evolution today".

Every canvas of the chapter is drawn in inches, so a length in a program is a length on paper. A shape is written once
in its own units and placed with `at(points, x, y, s)`."""

import numpy as np

from bhb.figlib import physics as ph
from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "E1"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
EARTH = "membrane"         # the brown family of the biology kit: soil, fur, insects
LINE = 0.165               # the distance of two lines of a label, in inches
TAU = 2 * np.pi


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def at(pts, x, y, s=1.0, mirror=False, angle=0.0):
    """The points of a shape in its own units, put at (x, y) with the scale s."""
    return sh.place(np.array(pts, dtype=float), (x, y), angle, s, mirror)


def lines(c, x, y, words, **kw):
    """The lines of a label under each other, the first at the height y."""
    for k, one in enumerate(words):
        c.text((x, y - LINE * k), "\\strut " + one, **kw)


def ring(a, b, x=0.0, y=0.0, n=36, start=0.0, end=TAU):
    """Points on an ellipse with the half axes a and b."""
    t = np.linspace(start, end, n, endpoint=end - start < TAU)
    return np.stack([x + a * np.cos(t), y + b * np.sin(t)], axis=1)


def bar(c, x, y0, y1, width, fill="accent"):
    a, b = x - width / 2, x + width / 2
    c.polygon([(a, y0), (b, y0), (b, y1), (a, y1)], fill=fill, color="ink", width=0.8)


def bars(c, box, top, step, entries, name, width=0.42, name_x=None):
    """A bar chart in the box (x0, y0, x1, y1) with a scale from 0 to top. An entry is (lines under the bar, value,
    words over the bar, fill)."""
    x0, y0, x1, y1 = box
    k = (y1 - y0) / top
    for v in np.arange(0, top + step / 2, step):
        c.segment((x0, y0 + k * v), (x1, y0 + k * v), color="light", width=0.5)
        c.text((x0, y0 + k * v), f"{v:g}", pos="left", size="footnotesize", tick=True)
    c.segment((x0, y0), (x0, y1), color="ink", width=0.7)
    gap = (x1 - x0) / len(entries)
    for i, (words, v, over, fill) in enumerate(entries):
        x = x0 + gap * (i + 0.5)
        if v:
            bar(c, x, y0, y0 + k * v, width, fill=fill)
        c.text((x, y0 + k * v), over, pos="above", halo=True)
        lines(c, x, y0 - 0.14, words)
    c.segment((x0, y0), (x1, y0), color="ink", width=0.7)
    c.text((x0 - 0.3 if name_x is None else name_x, y1 + 0.17), name, pos="right")


def plot(c, xr, yr, box, xticks, yticks, xname="", yname="", ylabels=None, over=0.08):
    """The axes of a graph whose data range fills the box of the sheet."""
    f = ph.Frame(c, xr, yr, box=box)
    x0, y0, x1, y1 = box
    c.segment((x0, y0), (x1 + over, y0), width=0.7)
    c.segment((x0, y0), (x0, y1 + over), width=0.7)
    for t in xticks:
        c.tick(f(t, yr[0]), (0, 1))
        c.label(f(t, yr[0]), f"{t:g}", pos="below", size="footnotesize", gap=2.6, tick=True)
    for k, t in enumerate(yticks):
        c.tick(f(xr[0], t), (1, 0))
        c.label(f(xr[0], t), ylabels[k] if ylabels else f"{t:g}", pos="left", size="footnotesize", gap=2.6, tick=True)
    if xname:
        c.text(((x0 + x1) / 2, y0 - 0.33), "\\strut " + xname)
    if yname:
        c.text((x0 - 0.3, y1 + over + 0.12), yname, pos="right")
    return f


# ------------------------------------------------------------------------------------------------ microbes and drugs
def rod(c, x, y, s=0.2, angle=0.0, full=False, colour="accent"):
    """A rod-shaped bacterium, s long. A filled one is resistant."""
    c.polygon(at(sh.capsule(1.0, 0.42), x, y, s, angle=angle), fill=colour if full else "white",
              color=colour if full else "ink", width=0.8)


def cross(c, x, y, r=0.09, width=1.2):
    for m in (1, -1):
        c.segment((x - r, y - r * m), (x + r, y + r * m), color="ink", width=width)


def pill(c, x, y, s=0.42, angle=30, fill="accent"):
    """A capsule with two halves, s long."""
    c.polygon(at(sh.capsule(1.0, 0.4), x, y, s, angle=angle), fill="white", color=None)
    half = np.array([(0.0, -0.2), (0.3, -0.2), *ring(0.2, 0.2, 0.3, 0, 14, -np.pi / 2, np.pi / 2), (0.3, 0.2), (0.0, 0.2)])
    c.polygon(at(half, x, y, s, angle=angle), fill=fill, color="ink", width=0.6)
    c.path(at([*sh.capsule(1.0, 0.4), sh.capsule(1.0, 0.4)[0]], x, y, s, angle=angle), color="ink", width=0.8)


# ------------------------------------------------------------------------------------------------ cotton and its moth
def boll(c, x, y, s=0.3, cut=False):
    """An open cotton boll, s wide, with its middle at (x, y)."""
    for a in (-1.0, -0.38, 0.38, 1.0):
        leaf = [(0, -0.42), (0.34 * a, -0.42), (0.62 * a, -0.02), (0.18 * a, -0.2)]
        c.polygon(at(leaf, x, y, s), fill=tint(EARTH, 0.25), color="ink", width=0.5)
    for dx, dy, r in ((-0.25, -0.06, 0.26), (0.25, -0.06, 0.26), (0.0, 0.2, 0.27), (0.0, -0.12, 0.24)):
        c.circle((x + dx * s, y + dy * s), r * s, fill="white", color="muted", width=0.6)


def cotton(c, x, y, h, seed=0, bolls=5):
    """A cotton plant of the height h with its foot at (x, y)."""
    rs = np.random.RandomState(seed)
    c.path([(x, y), (x + 0.01 * h, y + 0.95 * h)], color=tint(EARTH, 0.05), width=1.3)
    for k in range(6):
        up = 0.2 + 0.13 * k
        side = 1 if k % 2 else -1
        reach = (0.36 - 0.035 * k) * h
        tip = (x + side * reach, y + (up + 0.12) * h)
        c.path([(x, y + up * h), tip], color=tint(EARTH, 0.05), width=0.9)
        leaf = [(0, 0), (0.12, 0.14), (0.05, 0.3), (0.2, 0.26), (0.3, 0.42), (0.4, 0.26), (0.55, 0.3), (0.48, 0.14), (0.6, 0.0),
                (0.3, -0.08)]
        c.polygon(at(leaf, x + side * reach * 0.3, y + (up + 0.02) * h, 0.3 * h, mirror=side < 0, angle=-side * 10),
                  fill=tint("ink", 0.62), color="ink", width=0.35)
        if k < bolls:
            boll(c, tip[0], tip[1] + 0.03 * h, 0.21 * h)
    boll(c, x + 0.01 * h, y + h, 0.2 * h)
    return rs


def moth(c, x, y, s=0.3, angle=0.0, mirror=False, fill=None, width=0.7):
    """A small moth in flight, seen from above, s wide. Its head points up."""
    fill = fill or tint(EARTH, 0.3)
    for m in (False, True):
        def put(pts, m=m):
            p = np.array(pts, dtype=float) * (1 if not m else np.array([-1, 1]))
            return at(p, x, y, s, mirror, angle)
        c.polygon(put([(0.03, 0.02), (0.36, -0.02), (0.36, -0.2), (0.16, -0.3), (0.03, -0.12)]), fill=fill, color="ink", width=width)
        c.polygon(put([(0.03, 0.12), (0.46, 0.3), (0.52, 0.2), (0.38, 0.0), (0.03, -0.03)]), fill=fill, color="ink", width=width)
        c.path(put([(0.02, 0.2), (0.12, 0.38)]), color="ink", width=0.5)
    c.polygon(at(ring(0.055, 0.25, 0, -0.03), x, y, s, mirror, angle), fill="ink", color="ink", width=0.4)


def grub(c, x, y, s=0.4, fill="white", half=False, angle=0.0, width=0.7):
    """A caterpillar, s long, that looks to the right. half = True fills the rear half with the accent."""
    n = 8
    for k in range(n):
        u = (k + 0.5) / n - 0.5
        dy = 0.05 * np.sin(3.0 * np.pi * (u + 0.5))
        p = at([(u, dy)], x, y, s, angle=angle)[0]
        f = "accent" if half and k < n // 2 else fill
        if k == n - 1:
            f = "ink"
        c.circle(p, 0.095 * s, fill=f, color="ink", width=width, n=18)


# ------------------------------------------------------------------------------------------------ maize and teosinte
def teosinte_ear(c, x, y, h, seeds=8):
    """A thin ear of h inches with triangular seeds in one row; its foot is at (x, y)."""
    d = h / seeds
    for k in range(seeds):
        side = 1 if k % 2 else -1
        y0 = y + k * d
        tri = [(-0.36 * side, 0.02), (0.44 * side, 0.3), (0.3 * side, 1.08), (-0.36 * side, 1.0)]
        c.polygon([(x + a * d, y0 + b * d) for a, b in tri], fill=tint(EARTH, 0.3 if k % 2 else 0.45), color="ink", width=0.6)


def maize_ear(c, x, y, h, wide=0.3, husk=True, rows=7, ranks=15):
    """An ear of maize, h high, with its foot at (x, y); wide is its width as a share of h."""
    if husk:
        for m in (-1, 1):
            leaf = [(0, -0.04), (0.17 * m, 0.0), (0.27 * m, 0.24), (0.36 * m, 0.55), (0.2 * m, 0.36), (0.1 * m, 0.1)]
            c.polygon([(x + a * h, y + b * h) for a, b in leaf], fill=tint("ink", 0.72), color="ink", width=0.6)
    for j in range(ranks):
        u = (j + 0.5) / ranks
        half = 0.5 * wide * h * (1 - 0.72 * max(0.0, u - 0.45) ** 1.5 / 0.55 ** 1.5) * (0.88 + 0.12 * min(1.0, u / 0.15))
        for i in range(rows):
            a = np.pi * (i + 0.5) / rows
            px = x - half * np.cos(a)
            c.polygon(ring(half * np.sin(a) * np.pi / rows * 0.55, 0.5 * h / ranks, px, y + u * h, n=12),
                      fill=tint(EARTH, 0.62), color="ink", width=0.35)


# ------------------------------------------------------------------------------------------------ fish, flower, cat
FISH = [(0.5, 0.0), (0.42, 0.055), (0.25, 0.1), (0.02, 0.115), (-0.2, 0.08), (-0.36, 0.035), (-0.4, 0.03), (-0.4, -0.03),
        (-0.36, -0.035), (-0.2, -0.075), (0.02, -0.105), (0.25, -0.09), (0.42, -0.045)]


def fish(c, x, y, s, fill=None, mirror=False, width=0.8, detail=True):
    """A slim fish, s long, that looks to the right."""
    fill = fill or tint("ink", 0.8)
    for tail in ([(-0.39, 0.0), (-0.52, 0.11), (-0.47, 0.0), (-0.52, -0.11)], [(-0.02, 0.1), (-0.06, 0.19), (-0.18, 0.08)],
                 [(-0.02, -0.1), (-0.1, -0.18), (-0.26, -0.06)]):
        c.polygon(at(tail, x, y, s, mirror), fill=fill, color="ink", width=width)
    c.spline(at(FISH, x, y, s, mirror), closed=True, fill=fill, color="ink", width=width)
    if detail:
        c.path(at([(0.28, 0.02), (-0.36, 0.005)], x, y, s, mirror), color="ink", width=0.5)
        c.path(at([(0.29, 0.08), (0.255, 0.0), (0.29, -0.07)], x, y, s, mirror), color="ink", width=0.5)
        c.polygon(at([(0.2, -0.02), (0.06, -0.06), (0.1, 0.0)], x, y, s, mirror), fill="white", color="ink", width=0.5)
    c.circle(at([(0.4, 0.02)], x, y, s, mirror)[0], 0.018 * s, fill="ink", color=None, n=12)


def hawksbeard(c, x, y, h, heads=1):
    """A hawksbeard with a rosette and `heads` flower heads, h high, with its foot at (x, y)."""
    for a in (-1.0, -0.62, 0.62, 1.0):
        leaf = [(0, 0), (0.12 * a, 0.09), (0.2 * a, 0.05), (0.27 * a, 0.12), (0.42 * a, 0.09), (0.32 * a, 0.02), (0.16 * a, -0.01)]
        c.polygon([(x + p * h, y + q * h * (1.6 - abs(a))) for p, q in leaf], fill=tint("ink", 0.68), color="ink", width=0.5)
    ends = [(0.0, 1.0)] if heads == 1 else [(-0.2, 0.86), (0.03, 1.0), (0.24, 0.8)]
    for a, b in ends:
        c.path([(x, y), (x + 0.02 * h, y + 0.45 * h), (x + a * h, y + b * h * 0.93)], color="ink", width=0.9)
        for k in range(14):
            t = np.radians(8 + 164 * k / 13)
            p0 = np.array([x + a * h, y + b * h * 0.93])
            d = np.array([np.cos(t), 0.62 * np.sin(t) + 0.12])
            c.segment(p0, p0 + 0.16 * h * d, color="accent", width=1.5)
        c.polygon([(x + (a - 0.055) * h, y + (b * 0.93 + 0.02) * h), (x + (a + 0.055) * h, y + (b * 0.93 + 0.02) * h),
                   (x + (a + 0.02) * h, y + (b * 0.93 - 0.07) * h), (x + (a - 0.02) * h, y + (b * 0.93 - 0.07) * h)],
                  fill=tint("ink", 0.45), color="ink", width=0.5)


def panther(c, x, y, s):
    """The head of a puma from the front, s wide."""
    fur = tint(EARTH, 0.45)
    for m in (-1, 1):
        c.spline([(x + m * a * s, y + b * s) for a, b in [(0.18, 0.3), (0.3, 0.5), (0.42, 0.5), (0.45, 0.34), (0.4, 0.15)]],
                 closed=True, fill=fur, color="ink", width=0.8)
        c.spline([(x + m * a * s, y + b * s) for a, b in [(0.26, 0.31), (0.32, 0.42), (0.39, 0.42), (0.38, 0.27)]],
                 closed=True, fill=tint("ink", 0.5), color=None)
    head = [(0, 0.36), (0.24, 0.33), (0.41, 0.17), (0.44, -0.04), (0.34, -0.22), (0.2, -0.38), (0, -0.43)]
    head = head + [(-a, b) for a, b in head[-2:0:-1]]
    c.spline([(x + a * s, y + b * s) for a, b in head], closed=True, fill=fur, color="ink", width=0.9)
    for m in (-1, 1):
        c.polygon(ring(0.125 * s, 0.11 * s, x + 0.095 * m * s, y - 0.2 * s), fill="white", color=None)
        c.path([(x + m * a * s, y + b * s) for a, b in [(0.0, -0.215), (0.05, -0.27), (0.12, -0.26), (0.17, -0.2)]], color="ink", width=0.7)
        eye = [(0.1, 0.03), (0.17, 0.09), (0.25, 0.08), (0.19, 0.02)]
        c.polygon([(x + m * a * s, y + b * s) for a, b in eye], fill="white", color="ink", width=0.6)
        c.circle((x + 0.18 * m * s, y + 0.055 * s), 0.028 * s, fill="ink", color=None, n=12)
        c.path([(x + m * a * s, y + b * s) for a, b in [(0.075, 0.05), (0.06, -0.09)]], color="ink", width=0.5)
        for k in (-1, 0, 1):
            c.segment((x + 0.17 * m * s, y + (-0.18 + 0.02 * k) * s), (x + 0.42 * m * s, y + (-0.2 + 0.07 * k) * s), color="ink", width=0.35)
    c.polygon([(x - 0.075 * s, y - 0.1 * s), (x + 0.075 * s, y - 0.1 * s), (x, y - 0.19 * s)], fill="ink", color="ink", width=0.5)
    c.segment((x, y - 0.19 * s), (x, y - 0.215 * s), color="ink", width=0.7)
