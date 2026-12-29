"""Shared helpers for the figures of E4, Chapter 3, The first traces. The drawings are our own and simplified.

One unit of a drawing is one inch on the page. One colour keeps one meaning in the chapter:
    plastid  the living mat and its threads        SAND  sand and the layers of a mound
    ink      carbon, crusts and cut edges          muted rock
    water    water                                 accent marks and signs of the claims"""

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "E4"
LINE = 0.165                    # the distance of two lines of one label


def pale(k, colour):
    """A mix of a hex colour with the share k of white."""
    return "#" + "".join(f"{round(int(colour[i:i + 2], 16) * (1 - k) + 255 * k):02X}" for i in (1, 3, 5))


EARTH = "#A97B3C"
SAND, SAND_PALE, SAND_DARK = pale(0.55, EARTH), pale(0.75, EARTH), pale(0.15, EARTH)
STONE, STONE_PALE, STONE_DARK = tint("muted", 0.66), tint("muted", 0.82), tint("muted", 0.4)
MAT, MAT_PALE = tint("plastid", 0.12), tint("plastid", 0.6)
SEA, SEA_PALE = tint("water", 0.6), tint("water", 0.84)
LAVA = tint("ink", 0.6)


def w(frac):
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    """A label; a list of words gives lines under each other, the first at the height y."""
    for k, one in enumerate([words] if isinstance(words, str) else words):
        c.text((x, y - LINE * k), "\\strut " + one, pos=pos, color=color, **kw)


def lead(c, *pts, width=0.6):
    c.path(list(pts), color="ink", width=width)


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def oval(x, y, a, b=0.0, n=40, turn=0.0):
    return sh.place(sh.blob(a, b or a, rough=0, n=n), (x, y), turn, 1.0, False)


def curve(pts, n=12, closed=False):
    return sh.spline(np.array(pts, float), n=n, closed=closed)


def scale_bar(c, x, y, long, words, pos="right"):
    """A scale bar from x to x + long with its words after it."""
    c.segment((x, y), (x + long, y), color="ink", width=1.8)
    for q in (x, x + long):
        c.segment((q, y - 0.035), (q, y + 0.035), color="ink", width=0.8)
    if pos == "right":
        say(c, x + long + 0.05, y, words, pos="right")
    else:
        say(c, x + long / 2, y + 0.12, words)


# ------------------------------------------------------------------------------------------------ mounds and layers
def club(x, y, high, wide, foot, n=60):
    """Left wall and right wall of a club-shaped mound that stands at (x, y), and its rounded top. Gives the outline
    and a function half(t) for the half width at the share t of the height of the walls."""
    keys_t, keys_w = [0, 0.18, 0.4, 0.62, 0.82, 1.0], [foot, 0.92 * foot, foot * 0.55 + wide * 0.45, 0.9 * wide, wide, wide]
    s = sh.spline(np.array(list(zip(keys_t, keys_w)), float), n=40)
    half = lambda t: np.interp(t, s[:, 0], s[:, 1])  # noqa: E731
    wall = 0.8 * high
    t = np.linspace(0, 1, n)
    u = np.cos(np.linspace(0, np.pi, 81))
    top = np.stack([x + half(1.0) * u, y + wall + 0.2 * high * (1 - np.abs(u) ** 2.3) ** 0.55], axis=1)
    right = np.stack([x + half(t), y + wall * t], axis=1)
    left = np.stack([x - half(t[::-1]), y + wall * t[::-1]], axis=1)
    return np.concatenate([right, top[1:-1], left]), half, wall


def arch(x, y, high, half, wall, t, bulge=0.2):
    """The layer of a club that leaves the wall at the share t."""
    u = -np.cos(np.linspace(0, np.pi, 61))
    return np.stack([x + half(t) * u, y + wall * t + bulge * high * (0.25 + 0.75 * t) * (1 - np.abs(u) ** 2.3) ** (1 - 0.45 * t)], axis=1)


def dome(c, x, y, a, h, layers=5, fill=SAND_PALE, skin=None, width=0.8, power=2.0, line="ink"):
    """A layered dome on a floor at the height y, a the half width and h the height."""
    u = np.linspace(-1, 1, 41)
    f = lambda k: np.stack([x + a * k * u, y + h * k * (1 - np.abs(u) ** power)], axis=1)  # noqa: E731
    if skin:
        c.path(f(1.0), color=skin, width=3.4)
    c.polygon(f(1.0), fill=fill, color=line, width=width)
    for k in range(1, layers):
        c.path(f(k / layers), color=line, width=0.5)


def peaks(x0, x1, tops, sharp=1.0, n=161):
    """A layer with pointed cones: tops is a list of (x, height, half width). Gives x and the height above the layer."""
    x = np.linspace(x0, x1, n)
    y = np.zeros(n)
    for q, h, a in tops:
        y = np.maximum(y, h * np.clip(1 - np.abs(x - q) / a, 0, 1) ** sharp)
    return x, y


def cone_row(c, x0, x1, y, tops, layers=5, step=0.05, fill=SAND_PALE, sharp=1.25, grow=0.6, line="ink", width=0.8):
    """Layers that rise to cones, seen on a cut face: the lowest layer at the height y, the cones grow upward."""
    lows = []
    for k in range(layers + 1):
        s = grow + (1 - grow) * k / layers
        x, h = peaks(x0, x1, [(q, H * s, a) for q, H, a in tops], sharp)
        lows.append(np.stack([x, y + step * k + h], axis=1))
    base = [(x1, y - 0.0), (x0, y - 0.0)]
    c.polygon(list(lows[-1]) + base, fill=fill, color=None)
    for k, p in enumerate(lows):
        c.path(p, color=line, width=width if k in (0, layers) else 0.5)
    return lows


def triangle(c, x, y, half, high, fill=STONE_PALE, width=1.2):
    """A layered triangle, as a cone or a ridge shows it on a cut."""
    c.polygon([(x - half, y), (x + half, y), (x, y + high)], fill=fill, color="ink", width=width)
    for k in (0.3, 0.53, 0.77):
        c.path([(x - half * k, y), (x, y + high * k), (x + half * k, y)], color="ink", width=0.5)


def spots(c, pts, r, color="ink"):
    for p in pts:
        c.circle(p, r, fill=color, color=None, n=10)


def sign(c, x, y, sure=True, r=0.062):
    """The sign of a claim: full = widely accepted, hollow = in dispute."""
    c.circle((x, y), r, fill="accent" if sure else "white", color="accent", width=1.6, n=36)


def spring(c, x, y, a=0.4):
    """A pool of a hot spring with steam, a its half width."""
    c.polygon([(x - a, y - 0.12), (x + a, y - 0.12), (x + a * 0.8, y + 0.04), (x - a * 0.8, y + 0.04)], fill=STONE, color="ink", width=0.8)
    c.polygon(oval(x, y + 0.04, a * 0.72, 0.045), fill=SEA, color="ink", width=0.8)
    for d in (-0.4, 0.0, 0.4):
        q = np.linspace(0, 1, 16)
        c.path(np.stack([x + a * d + 0.035 * np.sin(6 * q), y + 0.13 + 0.26 * q], axis=1), color="muted", width=1.2)


def mineral_thread(c, x, y, long, wide, plates=9, turn=0.0, seed=3, spurs=True):
    """A thread read as a stack of plates: plates of uneven width with carbon at their edges, inside and outside."""
    r = np.random.RandomState(seed)
    t, d = np.array([np.cos(turn), np.sin(turn)]), np.array([-np.sin(turn), np.cos(turn)])
    o = np.array([x, y])
    s = long / plates
    for k in range(plates):
        a = wide * r.uniform(0.6, 1.25)
        thick = s * r.uniform(0.5, 0.72)
        m = o + t * (s * (k + 0.5) - long / 2) + d * wide * r.uniform(-0.12, 0.12)
        c.polygon([m - t * thick / 2 - d * a, m + t * thick / 2 - d * a, m + t * thick / 2 + d * a, m - t * thick / 2 + d * a],
                  fill=SEA_PALE, color="ink", width=0.5)
        q = m + t * s / 2
        c.path([q - d * a * r.uniform(0.75, 1.1), q + d * a * r.uniform(0.5, 1.05)], color="ink", width=2.0)
        if spurs and k % 3 == 1:
            e = m + d * a * (1 if k % 2 else -1)
            c.path([e, e + d * (0.09 if k % 2 else -0.09) + t * 0.05], color="ink", width=1.6)


def cell_thread(c, x, y, long, wide, cells=7, turn=0.0):
    """A thread read as a chain of cells, each with a closed dark wall."""
    t, d = np.array([np.cos(turn), np.sin(turn)]), np.array([-np.sin(turn), np.cos(turn)])
    s = long / cells
    for k in range(cells):
        m = np.array([x, y]) + t * (s * (k + 0.5) - long / 2)
        box = sh.blob(s * 0.47, wide, rough=0, n=48, power=4.0)
        c.polygon(sh.place(box, tuple(m), np.degrees(np.arctan2(t[1], t[0])), 1.0, False), fill=MAT_PALE, color="ink", width=2.0)
    return d
