"""Helpers shared by the figures of L5, Chapter 6, "Trees and other plants". One unit of a drawing is one inch on the page.

A leaf is drawn from its measures: the length and the breadth of the blade, the place of the broadest part, and the number of
pairs of side veins. A crown is a pile of uneven clumps with one common outline."""

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "L5"
TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
LINE = 0.165               # the distance of two lines of a label, in inches

GREEN = "plastid"
BROWN = "membrane"
BLUE = "water"
RED = "rna"
LEAF = tint(GREEN, 0.55)
PALE = tint(GREEN, 0.80)
CROWN = tint(GREEN, 0.42)
BARK = tint(BROWN, 0.45)
WOOD = tint(BROWN, 0.60)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink"):
    c.text((x, y), "\\strut " + words, pos=pos, color=color)


def head(c, x, y, words, pos="center", color="ink"):
    c.text((x, y), "\\textbf{" + words + "}", pos=pos, color=color)


def lines(c, x, y, words, **kw):
    for k, one in enumerate(words):
        if one:
            say(c, x, y - LINE * k, one, **kw)


def lead(c, *pts):
    c.path(list(pts), color="muted", width=0.6)


# ------------------------------------------------------------------------------------------------ leaves
def half(t, long, broad, at=0.5, blunt=0.6):
    """The half breadth of a blade at the share t of its length: broadest at the share `at`; a small `blunt` is a full blade."""
    a = blunt * at / 0.5
    b = blunt * (1 - at) / 0.5
    top = at ** a * (1 - at) ** b
    return broad / 2 * np.clip(t, 0, 1) ** a * np.clip(1 - t, 0, 1) ** b / top


class Leaf:
    """One blade: its foot at p, its midrib in the direction `angle` (degrees), bent by `bow` (share of the length)."""

    def __init__(self, p, angle, long, broad, at=0.5, blunt=0.6, bow=0.0):
        self.p, self.angle, self.long, self.broad, self.at, self.blunt, self.bow = p, angle, long, broad, at, blunt, bow

    def spot(self, t, side=0.0):
        """The place at the share t of the midrib and the share `side` (-1 to 1) of the half breadth."""
        t = np.asarray(t, float)
        y = self.bow * self.long * 4 * t * (1 - t) + side * half(t, self.long, self.broad, self.at, self.blunt)
        return sh.place(np.stack([t * self.long, y], axis=-1), self.p, self.angle)

    def edge(self, n=40, teeth=0, depth=0.0, lobes=0):
        t = np.sin(np.linspace(0, np.pi / 2, n)) ** 2 if not (teeth or lobes) else np.linspace(0, 1, 240)
        k = np.ones_like(t)
        if teeth:
            k = 1 - depth * ((t * teeth) % 1.0)
        if lobes:
            k = 1 - depth * (0.5 + 0.5 * np.cos(2 * np.pi * lobes * t)) * np.sin(np.pi * t) ** 0.3
        up, down = self.spot(t, k), self.spot(t, -k)
        return np.vstack([up, down[::-1][1:-1]])

    def draw(self, c, fill=LEAF, veins=0, arch=0.0, rise=0.16, width=0.7, rib=0.7, vein=0.45, color="ink", **kw):
        c.polygon(self.edge(**kw), fill=fill, color=color, width=width)
        c.path(self.spot(np.linspace(0, 0.97, 16)), color=color, width=rib)
        for k in range(veins):
            t0 = 0.05 + 0.70 * k / max(veins - 1, 1)
            for s in (-1, 1):
                u = np.linspace(0, 1, 9)
                t = t0 + rise * (u + arch * u ** 3) * (1 - 0.4 * t0)
                c.path(self.spot(np.clip(t, 0, 0.985), s * 0.93 * u), color=color, width=vein)


def stalk(c, *pts, width=1.2, color="ink", fill=None):
    """A stalk as a line with an outline: dark below, coloured above."""
    p = sh.spline(list(pts), 10) if len(pts) > 2 else list(pts)
    c.path(p, color=color, width=width + 0.9)
    c.path(p, color=fill or PALE, width=width)


def feather(c, p, angle, axis, pairs, long, broad, end=False, start=0.18, lean=62, fill=LEAF, veins=0, width=0.6, shrink=0.0, **leaf):
    """A leaf like a feather: an axis from p with pairs of leaflets, and one at the end when `end` is true."""
    a = np.radians(angle)
    d = np.array([np.cos(a), np.sin(a)])
    p = np.asarray(p, float)
    c.path([p, p + axis * d], color="ink", width=1.1)
    for k in range(pairs):
        t = start + (1 - start) * k / max(pairs - 1, 1) * (0.88 if end else 0.985)
        size = 1 - shrink * abs(2 * k / max(pairs - 1, 1) - 1)
        for s in (-1, 1):
            q = p + t * axis * d
            Leaf(q, angle + s * lean, long * size, broad * size, **leaf).draw(c, fill=fill, veins=veins, width=width, rib=0.45, vein=0.35)
    if end:
        Leaf(p + axis * d, angle, long, broad, **leaf).draw(c, fill=fill, veins=veins, width=width, rib=0.45, vein=0.35)


def fern(c, p, angle, axis, pairs, side, leaflets, long, broad, start=0.25, lean=62, fill=LEAF):
    """A twice compound leaf: pairs of side stalks, each with many small leaflets."""
    a = np.radians(angle)
    d = np.array([np.cos(a), np.sin(a)])
    p = np.asarray(p, float)
    c.path([p, p + axis * d], color="ink", width=1.0)
    for k in range(pairs):
        t = start + (1 - start) * k / max(pairs - 1, 1)
        u = k / max(pairs - 1, 1)
        size = 1 - 0.30 * abs(u - 0.4) / 0.4 if u < 0.4 else 1 - 0.55 * ((u - 0.4) / 0.6) ** 2
        for s in (-1, 1):
            q = p + t * axis * d
            b = np.radians(angle + s * lean)
            e = np.array([np.cos(b), np.sin(b)])
            c.path([q, q + side * size * e], color="ink", width=0.5)
            for j in range(leaflets):
                r = q + side * size * (0.12 + 0.88 * j / (leaflets - 1)) * e
                for z in (-1, 1):
                    f = b + z * np.radians(72)
                    r2 = r + long * np.array([np.cos(f), np.sin(f)])
                    c.path([r, r2], color=GREEN, width=broad)


# ------------------------------------------------------------------------------------------------ trees and people
def person(c, x, y, h, fill="ink"):
    """A standing person of the height h with the feet at (x, y)."""
    c.polygon(sh.blob(0.075 * h, 0.09 * h, rough=0, n=16) + [x, y + 0.905 * h], fill=fill, color=None)
    body = np.array([(-0.12, 0.79), (0.12, 0.79), (0.165, 0.45), (0.12, 0.44), (0.09, 0.62), (0.09, 0.0), (0.015, 0.0), (0.0, 0.42), (-0.015, 0.0),
                     (-0.09, 0.0), (-0.09, 0.62), (-0.12, 0.44), (-0.165, 0.45)])
    c.polygon(body * h + [x, y], fill=fill, color=None)


def crown(c, clumps, key, fill=CROWN, rough=0.09, edge=1.1, dabs=26, dab=0.03):
    """Clumps (x, y, a, b) with one common outline, and small dabs that stand for leaves."""
    rs = sh.rng("l5-06", key)
    out = [sh.blob(a, b, rough=rough, rs=rs, n=60, modes=(4, 11), decay=0.4) + [x, y] for x, y, a, b in clumps]
    for p in out:
        c.polygon(p, fill=fill, color="ink", width=2 * edge)
    for p in out:
        c.polygon(p, fill=fill, color=None)
    size = np.array([a * b for _, _, a, b in clumps])
    for _ in range(dabs):
        x, y, a, b = clumps[rs.choice(len(clumps), p=size / size.sum())]
        r, t = 0.82 * np.sqrt(rs.uniform()), rs.uniform(0, 2 * np.pi)
        q = np.array([x + a * r * np.cos(t), y + b * r * np.sin(t)])
        c.path([q + [-dab, -dab * 0.35], q + [0, dab * 0.3], q + [dab, -dab * 0.35]], color=GREEN, width=0.7)


def trunk(c, x, y0, y1, a, b=None, fill=BARK, foot=1.5):
    """A trunk from y0 to y1, a wide at the foot and b at the top."""
    b = a if b is None else b
    c.polygon([(x - a / 2 * foot, y0), (x - a / 2, y0 + 0.12 * (y1 - y0)), (x - b / 2, y1), (x + b / 2, y1), (x + a / 2, y0 + 0.12 * (y1 - y0)),
               (x + a / 2 * foot, y0)], fill=fill, color="ink", width=0.7)


def branch(c, *pts, width=1.6):
    p = sh.spline(list(pts), 8) if len(pts) > 2 else list(pts)
    c.path(p, color="ink", width=width + 1.0)
    c.path(p, color=BARK, width=width)


def tiers(c, x, y, h, key, wide=0.42):
    """An Indian almond h high: flat layers of branches round one trunk."""
    trunk(c, x, y, y + 0.93 * h, 0.05 * h, 0.02 * h)
    for k, (t, s) in enumerate(((0.40, 1.0), (0.58, 0.86), (0.75, 0.62), (0.90, 0.36))):
        a = wide * h * s
        for z in (-1, 1):
            branch(c, (x, y + (t - 0.05) * h), (x + z * a * 0.8, y + t * h), width=0.9)
        crown(c, [(x - a * 0.5, y + t * h, a * 0.52, 0.045 * h), (x + a * 0.5, y + t * h, a * 0.52, 0.045 * h), (x, y + (t + 0.012) * h, a * 0.4, 0.045 * h)],
              f"{key}{k}", dabs=int(12 * s), dab=0.022 * h)


def umbrella(c, x, y, h, key, wide=0.62):
    trunk(c, x, y, y + 0.42 * h, 0.06 * h, 0.05 * h)
    for z, e in ((-1, 0.78), (-0.4, 0.85), (0.35, 0.85), (1, 0.78)):
        branch(c, (x, y + 0.38 * h), (x + z * wide * 0.33 * h, y + 0.58 * h), (x + z * wide * 0.72 * h, y + e * h), width=1.4)
    crown(c, [(x + dx * wide * h, y + dy * h, a * wide * h, b * h) for dx, dy, a, b in
              ((-0.62, 0.74, 0.36, 0.075), (0.62, 0.74, 0.36, 0.075), (-0.25, 0.82, 0.42, 0.10), (0.28, 0.82, 0.42, 0.10), (0, 0.88, 0.42, 0.09))], key,
          dabs=30, dab=0.025 * h)


def dome(c, x, y, h, key, wide=0.42, low=0.24):
    trunk(c, x, y, y + (low + 0.16) * h, 0.075 * h, 0.065 * h)
    m = (1 + low) / 2
    r = (1 - low) / 2
    crown(c, [(x + dx * wide * h, y + (m + dy * r) * h, a * wide * h, b * r * h) for dx, dy, a, b in
              ((-0.5, -0.35, 0.5, 0.55), (0.5, -0.35, 0.5, 0.55), (0, -0.3, 0.6, 0.6), (-0.42, 0.18, 0.5, 0.55), (0.42, 0.18, 0.5, 0.55), (0, 0.45, 0.52, 0.52))],
          key, dabs=44, dab=0.025 * h)


def narrow(c, x, y, h, key, wide=0.2):
    """A tall tree with a bare trunk and a narrow open crown on a few strong branches."""
    for z, a, b in ((-1, 0.55, 0.70), (1, 0.60, 0.76), (-0.7, 0.70, 0.86), (0.6, 0.74, 0.92)):
        branch(c, (x, y + a * h), (x + z * wide * 0.5 * h, y + (a + 0.55 * (b - a)) * h), (x + z * wide * 0.85 * h, y + b * h), width=1.1)
    trunk(c, x, y, y + 0.95 * h, 0.05 * h, 0.022 * h, fill=tint("ink", 0.62))
    for k, (dx, dy, a, b) in enumerate(((-0.85, 0.70, 0.52, 0.055), (0.88, 0.76, 0.52, 0.055), (-0.55, 0.86, 0.5, 0.055), (0.5, 0.91, 0.5, 0.05), (0, 0.965, 0.5, 0.045))):
        crown(c, [(x + dx * wide * h, y + dy * h, a * wide * h, b * h), (x + dx * wide * h * 1.1, y + (dy + 0.02) * h, a * wide * 0.6 * h, b * 1.1 * h)],
              f"{key}{k}", dabs=7, dab=0.022 * h, edge=0.9)


def two_wings(c, x, y, s, angle=0.0, veins=True):
    """The fruit of dau rai, s inches long: a round nut below, two long wings and three short ears above. The nut is at (x, y)."""
    for z in (-1, 1):
        f = Leaf(sh.place([(0.03 * z * s, 0.09 * s)], (x, y), angle)[0], angle + 90 - z * 17, 0.82 * s, 0.185 * s, at=0.62, blunt=0.42)
        c.polygon(f.edge(), fill=tint(BROWN, 0.55), color="ink", width=0.8)
        if veins:
            for side in (-0.4, 0, 0.4):
                c.path(f.spot(np.linspace(0.03, 0.93, 12), side), color="ink", width=0.45)
    c.polygon(sh.place(sh.blob(0.105 * s, 0.115 * s, rough=0, n=30), (x, y), angle), fill=tint(BROWN, 0.35), color="ink", width=0.8)
    for dx in (-0.055, 0.0, 0.055):
        c.path(sh.place([(dx * s, 0.09 * s), (dx * 1.5 * s, 0.0), (dx * s, -0.09 * s)], (x, y), angle), color="ink", width=0.6)
    for a in (-34, 0, 34):
        q = sh.place([(0.05 * s * np.sin(np.radians(-a)), 0.09 * s)], (x, y), angle)[0]
        c.polygon(Leaf(q, angle + 90 + a, 0.09 * s, 0.06 * s, blunt=0.45).edge(n=10), fill=tint(BROWN, 0.55), color="ink", width=0.6)
