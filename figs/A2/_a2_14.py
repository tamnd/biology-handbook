"""Helpers shared by the figures of A2, Chapter 14, "Kidneys, water and acid". One unit of a drawing is one inch on the page.

Colours with one meaning in all pictures of the chapter: arteries red, veins blue, the fluid in the tube yellow, water blue, salt dark purple, the hormone pink. A word or a form says the same in each picture."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
BLOOD = "energy"
BLOODP = tint("energy", 0.55)
PLASMA = "#F6DFD8"
VEIN = "dna"
VEINP = tint("dna", 0.62)
WALL = "#6B3F5E"          # the wall of the tube
FLUID = "#F6E7A9"         # the fluid in the tube
STRONG = "#D9A21B"        # strong urine
WATER = "water"
WATERP = tint("water", 0.60)
SALT = "#5B1766"          # sodium and salt
HORMONE = "signal"
SUGAR = "#1E6E46"
CELL = "#F7EEE3"
NUC = tint("dna", 0.55)
CORTEX = "#F3E1D6"
MEDULLA = "#DDB7A6"
SHADES = ["#FBF6D6", "#F8EFAF", "#F5E583", "#F0D456", "#E6BC36", "#D59E22", "#B87A17", "#8F5712"]   # the eight tubes


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def lead(c, *pts):
    """A thin line from a label to its part."""
    c.path(list(pts), color="ink", width=0.6)


def oval(x, y, a, b=0.0, n=48, angle=0.0):
    return sh.place(sh.blob(a, b or a, rough=0, n=n), (x, y), angle)


def mix(p, q, t):
    """A colour between two hex colours."""
    a, b = (np.array([int(v[i:i + 2], 16) for i in (1, 3, 5)]) for v in (p, q))
    return "#" + "".join(f"{round(v):02X}" for v in a + (b - a) * t)


def box(c, x0, y0, x1, y1, fill, color="ink", width=0.8):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width)


def smooth(pts, n=14):
    """A smooth line of many points through a few."""
    return sh.spline(pts, n)


def pipe(c, pts, wide, fill=FLUID, edge=WALL, rim=0.9):
    """A tube with a wall: the line pts with an outer width in inches."""
    c.path(pts, color=edge, width=wide * 72)
    c.path(pts, color=fill, width=wide * 72 - 2 * rim)


def slope(c, x0, x1, y0, y1, top=CORTEX, low="#C48B74", n=24, width=0.8):
    """A block that gets darker from its upper to its lower border."""
    for k in range(n):
        a, b = y1 - (y1 - y0) * k / n, y1 - (y1 - y0) * (k + 1) / n
        box(c, x0, b - (0.004 if k < n - 1 else 0), x1, a, mix(top, low, k / (n - 1)), None)
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)], color="ink", width=width)


def ball(c, x, y, r, loops=7, thick=2.2, edge=0.0, seed=3, pole=90.0, cup=True, fan=250.0):
    """A glomerulus: loops of a blood vessel that hang from one pole, inside the cup. r is the inner radius of the cup."""
    if cup:
        c.circle((x, y), r, fill=FLUID, color=WALL, width=max(1.0, 9 * r))
    rng = np.random.default_rng(seed)
    p = np.array([x + 0.80 * r * math.cos(math.radians(pole)), y + 0.80 * r * math.sin(math.radians(pole))])
    out = []
    for k in range(loops):
        a = math.radians(pole + 180 - fan / 2 * 0.62 + fan * 0.62 * k / (loops - 1))
        far = np.array([x, y]) + 0.78 * r * np.array([math.cos(a), math.sin(a)]) * rng.uniform(0.92, 1.0)
        d = far - p
        long = float(np.hypot(*d))
        u = d / long
        o = np.array([-u[1], u[0]]) * r * 0.17
        out.append(smooth([p, p + 0.35 * d + o * 0.7, p + 0.80 * d + o * 1.15, far, p + 0.80 * d - o * 1.15, p + 0.35 * d - o * 0.7, p], 10))
    for q in out:
        if edge:
            c.path(q, color=mix("#7C0E18", "#000000", 0.35), width=thick + edge)
        c.path(q, color=BLOOD if not edge else "#B8434A", width=thick)
    return p


def winding(x, y, step, high, turns, down=True, n=14):
    """A winding tube: upright pieces side by side, joined by half circles. It starts at (x, y), the middle of the first piece."""
    r, out = step / 2, []
    h = high / 2 - r
    for k in range(turns):
        s = -1 if (k % 2 == 0) == down else 1        # the way of this piece
        xk = x + step * k
        if k == 0:
            out.append((xk, y))
        out.append((xk, y + s * h))
        if k < turns - 1:
            t = np.linspace(0, math.pi, n)
            out += [(xk + r - r * math.cos(v), y + s * h + s * r * math.sin(v)) for v in t[1:]]
        else:
            out[-1] = (xk, y)
    return np.array(out)


def number(c, x, y, n, r=0.105):
    """A station number in a small circle."""
    c.circle((x, y), r, fill="white", color="ink", width=0.9)
    c.text((x, y), str(n), pos="center")


def dots(c, pts, color, r=0.022):
    for p in pts:
        c.circle(tuple(p), r, fill=color, color=None)


def drop(x, y, r):
    """A drop with its tip up."""
    t = np.linspace(-0.5 * math.pi - 2.45, -0.5 * math.pi + 2.45, 40)
    p = np.stack([x + r * np.cos(t), y + r * np.sin(t)], axis=1)
    return np.vstack([p, [(x, y + 2.0 * r)]])


def bean(x, y, s, flip=False):
    """The outline of a kidney of the height 2s with its notch to the right (to the left with flip)."""
    p = [(0.10, 1.0), (-0.32, 0.93), (-0.62, 0.55), (-0.70, 0.0), (-0.60, -0.55), (-0.30, -0.93), (0.10, -1.0), (0.40, -0.80), (0.44, -0.48), (0.22, -0.20), (0.18, 0.0), (0.22, 0.22), (0.44, 0.50), (0.40, 0.82)]
    q = sh.spline([*p[-3:], *p, *p[:4]], 8)[24:24 + 8 * len(p)]
    if flip:
        q = q * [-1, 1]
    return q * s + [x, y]
