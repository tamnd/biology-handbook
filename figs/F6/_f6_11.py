"""Helpers shared by the figures of F6, Chapter 11, "Dice". One unit of a drawing is one inch on the page.

PCG is a copy of the generator of Go's math/rand/v2 (PCG with 128 bits of state, IntN and Float64). With it a figure shows the
same throws as the programs in examples/F6. The checks at the end of this file compare it with the printed output.
"""

import numpy as np

from bhb.figlib import tint
from bhb.figlib import school
from bhb.figlib.bio import shape as sh

GLASS = tint("ink", 0.93)
CASE = tint("ink", 0.72)
PEA = tint("wall", 0.45)
FEET = tint("rna", 0.35)
SAMPLE = [4700, 5250, 5800, 5300, 5300, 4200, 5550, 4650, 4600, 4400]  # examples/F6/c11resample

M64, M128 = (1 << 64) - 1, (1 << 128) - 1


class PCG:
    def __init__(self, seed, stream=1):
        self.state = (seed << 64) | stream

    def step(self):
        self.state = (self.state * ((2549297995355413924 << 64) | 4865540595714422341) + ((6364136223846793005 << 64) | 1442695040888963407)) & M128
        hi, lo, cheap = self.state >> 64, self.state & M64, 0xda942042e4dd58b5
        hi ^= hi >> 32
        hi = hi * cheap & M64
        hi ^= hi >> 48
        return hi * (lo | 1) & M64

    def chance(self):
        """Float64 of Go."""
        return ((self.step() << 11 & M64) >> 11) / (1 << 53)

    def number(self, n):
        """IntN(n) of Go for a small n that is no power of 2."""
        p = (self.step() >> 32) * n
        while p & 0xffffffff < (1 << 32) % n:
            p = (self.step() >> 32) * n
        return p >> 32


def resample(dice):
    """The indexes of one resample of the ten penguins."""
    return [dice.number(10) for _ in range(10)]


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center", color="ink"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, color=color)


def code(c, x, y, words, pos="center", color="ink"):
    c.text((x, y), r"\strut\texttt{" + words + "}", pos=pos, color=color)


def put(x, y, s=1.0, angle=0.0, mirror=False):
    return lambda pts: sh.place(np.asarray(pts, float), (x, y), angle, s, mirror)


def oval(x, y, a, b, n=30):
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return np.stack([x + a * np.cos(t), y + b * np.sin(t)], axis=1)


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def box(c, x, y, wide, tall, value="", name="", fill="white", k=1.0, color="ink", dash="solid"):
    """A value in memory: a box with its name above; (x, y) is the middle of the box."""
    c.polygon(rect(x - wide / 2, y - tall / 2, x + wide / 2, y + tall / 2), fill=fill, color=color, width=1.1 * k, dash=dash)
    if value:
        code(c, x, y, value)
    if name:
        code(c, x, y + tall / 2 + 0.11, name)


def bent(c, *pts, color="ink", width=1.2, **kw):
    """A smooth arrow through the points."""
    c.path(sh.spline(list(pts), 14), color=color, width=width, arrow="->", **kw)


def die(c, x, y, n, size, angle=0.0, fill="white", k=1.0):
    """A die face with n dots, turned by the angle."""
    if angle == 0 and fill == "white" and size > 0.3:
        return school.die(c, n, at=(x, y), size=size)
    q = put(x, y, size, angle)
    c.polygon(q(sh.blob(0.5, 0.5, 0.0, n=48, power=7)), fill=fill, color="ink", width=1.0 * k)
    for u, v in school.DICE[n]:
        c.polygon(q(oval(u * 0.27, v * 0.27, 0.09, 0.09, 16)), fill="ink", color=None)


def seed(c, x, y, s, number=""):
    """A plump seed with its number in it."""
    q = put(x, y, s, 0)
    c.polygon(q(sh.spline([(-0.50, 0.0), (-0.30, 0.30), (0.10, 0.34), (0.46, 0.14), (0.52, -0.06), (0.30, -0.28), (-0.15, -0.32), (-0.42, -0.20)], 8, closed=True)), fill=tint("membrane", 0.62), color="ink", width=1.0)
    if number:
        code(c, x, y, number)


def screen(c, x, y, wide, tall, k=1.0):
    """A computer with a screen; (x, y) is the middle of the screen."""
    c.polygon(rect(x - 0.10 * wide, y - tall / 2 - 0.22, x + 0.10 * wide, y - tall / 2), fill=CASE, color="ink", width=0.9 * k)
    c.polygon(rect(x - 0.26 * wide, y - tall / 2 - 0.29, x + 0.26 * wide, y - tall / 2 - 0.21), fill=CASE, color="ink", width=0.9 * k)
    c.polygon(put(x, y)(sh.blob(wide / 2 + 0.07, tall / 2 + 0.07, 0.0, n=80, power=14)), fill=CASE, color="ink", width=1.1 * k)
    c.polygon(rect(x - wide / 2, y - tall / 2, x + wide / 2, y + tall / 2), fill="white", color="ink", width=0.8 * k)


def pea(c, x, y, r, wrinkled=False, seed=0, k=1.0):
    """A pea of radius r, smooth or with folds in its coat."""
    if wrinkled:
        q = put(x, y, r, 40 * seed)
        out = sh.blob(0.95, 0.90, 0.11, sh.rng("pea", seed + 3), n=60, modes=(3, 8))
        c.polygon(q(out), fill=PEA, color="ink", width=0.8 * k)
        for pts in ([(-0.65, 0.15), (-0.35, 0.32), (-0.05, 0.12), (0.2, 0.30)], [(-0.45, -0.30), (-0.10, -0.18), (0.15, -0.42)], [(0.30, -0.05), (0.50, 0.15), (0.70, -0.02)]):
            c.path(q(pts), color="ink", width=0.55 * k, smooth=True)
    else:
        c.circle((x, y), r, n=48, fill=PEA, color="ink", width=0.8 * k)
        t = np.linspace(1.85, 2.75, 10)
        c.path(np.stack([x + 0.66 * r * np.cos(t), y + 0.66 * r * np.sin(t)], axis=1), color="white", width=1.3 * k)


def pod(c, x, y, long, angle, row="oowooww", k=1.0):
    """An open pod with the peas of `row` in one half (o is round, w is wrinkled), and the other half behind it."""
    q = put(x, y, long, angle)
    t = np.linspace(0, 1, 40)

    def lens(up, low, dy=0.0):
        a = np.stack([t - 0.5, dy + up * np.sin(np.pi * t) ** 0.6], axis=1)
        b = np.stack([t[::-1] - 0.5, dy - low * np.sin(np.pi * t[::-1]) ** 0.6], axis=1)
        return np.vstack([a, b[1:-1]])
    c.polygon(q(lens(0.200, 0.02)), fill=tint("plastid", 0.62), color="ink", width=1.0 * k)
    c.polygon(q(lens(0.165, -0.01)), fill=tint("plastid", 0.80), color=None)
    c.polygon(q(lens(0.075, 0.125)), fill=tint("plastid", 0.45), color="ink", width=1.1 * k)
    c.polygon(q(lens(0.055, 0.095)), fill=tint("plastid", 0.80), color="plastid", width=0.6 * k)
    c.path(q(sh.spline([(0.49, 0.0), (0.55, 0.02), (0.60, 0.07)], 8)), color="plastid", width=2.6 * k)
    c.path(q(sh.spline([(-0.49, 0.0), (-0.53, 0.01), (-0.56, 0.04)], 8)), color="plastid", width=1.2 * k)
    n = len(row)
    for i, v in enumerate(np.linspace(-0.36, 0.36, n)):
        px, py = q([(v, -0.018)])[0]
        r = 0.36 / (n - 1) * 1.05 * (1 - 0.9 * v * v) * long
        pea(c, px, py, r, wrinkled=row[i] == "w", seed=i, k=k)


def penguin(c, kind, x, y, s, k=1.0, mirror=False, fine=False):
    """A penguin that stands on (x, y), s high, and looks to the right. After photographs: the Adelie has a black head
    and a white ring round the eye, the chinstrap a white face with a thin line under the chin, the gentoo a white band over the
    eye and an orange beak."""
    q = put(x, y, s, 0, mirror)
    # the tail and the feet
    c.polygon(q([(-0.13, 0.13), (-0.29, 0.005), (-0.24, 0.005), (-0.06, 0.05)]), fill="ink", color="ink", width=0.6 * k)
    for u in (-0.045, 0.085):
        c.polygon(q([(u - 0.045, 0.0), (u + 0.045, 0.018), (u + 0.065, 0.0), (u + 0.095, 0.014), (u + 0.12, 0.0), (u + 0.05, 0.065), (u - 0.01, 0.07)]), fill=FEET, color="ink", width=0.5 * k)
    skin = sh.spline([(-0.10, 0.05), (-0.175, 0.17), (-0.200, 0.36), (-0.180, 0.54), (-0.120, 0.70), (-0.085, 0.79), (-0.080, 0.89), (-0.035, 0.965), (0.035, 0.992), (0.095, 0.970), (0.130, 0.915), (0.122, 0.850),
                      (0.115, 0.780), (0.165, 0.660), (0.205, 0.500), (0.210, 0.330), (0.180, 0.160), (0.120, 0.045)], 8, closed=True)
    c.polygon(q(skin), fill="ink", color="ink", width=0.8 * k)
    front = sh.spline([(-0.020, 0.045), (-0.075, 0.180), (-0.080, 0.360), (-0.050, 0.540), (0.010, 0.690), (0.060, 0.770), (0.100, 0.782), (0.152, 0.660), (0.192, 0.500), (0.197, 0.330), (0.168, 0.165), (0.110, 0.048)], 8, closed=True)
    c.polygon(q(front), fill="white", color=None)
    if fine:  # rows of short feathers at the edge of the belly
        rs = sh.rng("feathers", 3)
        spots = [v for v in rs.uniform((-0.06, 0.08), (0.18, 0.74), (420, 2)) if sh.inside(sh.offset(front, -0.012), [v])[0] and (0.16 - v[0]) < 0.10 * rs.rand() ** 0.5]
        for v in spots[:70]:
            c.path(q([v, v + np.array([-0.004, -0.018])]), color="light", width=0.6 * k)
    if kind == "Chinstrap":
        face = sh.spline([(0.012, 0.905), (-0.030, 0.850), (-0.030, 0.800), (0.030, 0.750), (0.106, 0.775), (0.118, 0.830), (0.126, 0.895), (0.110, 0.945), (0.060, 0.948)], 7, closed=True)
        c.polygon(q(face), fill="white", color=None)
        c.path(q(sh.spline([(-0.045, 0.872), (0.010, 0.822), (0.070, 0.806), (0.122, 0.822)], 7)), color="ink", width=0.9 * k)
    if kind == "Gentoo":
        c.polygon(q(sh.spline([(0.100, 0.935), (0.065, 0.968), (0.010, 0.972), (-0.030, 0.940), (0.020, 0.945), (0.060, 0.935)], 6, closed=True)), fill="white", color=None)
    beak = {"Adelie": [(0.122, 0.925), (0.160, 0.918), (0.205, 0.885), (0.195, 0.875), (0.120, 0.872)],
            "Chinstrap": [(0.122, 0.918), (0.170, 0.908), (0.222, 0.875), (0.212, 0.866), (0.120, 0.872)],
            "Gentoo": [(0.122, 0.922), (0.175, 0.910), (0.240, 0.872), (0.230, 0.862), (0.120, 0.872)]}[kind]
    c.polygon(q(beak), fill=FEET if kind == "Gentoo" else tint("ink", 0.25), color="ink", width=0.5 * k)
    if kind == "Adelie":
        c.polygon(q(oval(0.058, 0.918, 0.023, 0.023, 20)), fill="white", color=None)
        c.polygon(q(oval(0.060, 0.918, 0.0125, 0.0125, 14)), fill="ink", color=None)
    elif kind == "Chinstrap":
        c.polygon(q(oval(0.062, 0.912, 0.0135, 0.0135, 14)), fill="ink", color=None)
    else:
        c.polygon(q(oval(0.072, 0.912, 0.017, 0.017, 16)), fill="white", color=None)
        c.polygon(q(oval(0.074, 0.912, 0.0095, 0.0095, 12)), fill="ink", color=None)
    wing = sh.spline([(-0.095, 0.690), (-0.030, 0.600), (-0.005, 0.450), (-0.045, 0.290), (-0.085, 0.215), (-0.105, 0.300), (-0.135, 0.480), (-0.135, 0.620)], 8, closed=True)
    c.polygon(q(wing), fill="ink", color="white", width=0.7 * k)


def _check():
    dice = PCG(11)
    assert [dice.number(6) + 1 for _ in range(10)] == [6, 4, 6, 6, 2, 6, 1, 4, 2, 2]  # c11throws
    for start, want in ((1, "oooooooo"), (2, "woowwoow"), (3, "oowowowo")):           # c11peas
        dice = PCG(start)
        assert "".join("w" if dice.chance() < 0.25 else "o" for _ in range(8)) == want
    dice = PCG(11)
    assert [sum(SAMPLE[i] for i in resample(dice)) / 10 for _ in range(3)] == [4860, 4850, 5345]  # c11resample


_check()
