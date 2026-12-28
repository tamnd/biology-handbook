"""Helpers shared by the figures of E1, Chapter 7, "Chance". On a sheet one unit is one inch of the print, so a gap
between two labels keeps its size in both languages."""

import math
from pathlib import Path

from bhb.figlib import physics as ph
from bhb.figlib import tint

CODE = "E1"
OUT = Path(__file__).resolve().parents[2] / "sims" / "E1" / "drift-beads" / "out"
PAD = 0.12                 # inches, the two margins of the canvas together
FULL, HOLLOW, STRIPED, DOTTED = range(4)


def w(frac):
    """The print width in inches for a figure block of `width=frac`, a little under the block (F007)."""
    return round(frac * 5.35 - 0.06, 2)


def sheet(c, width, height):
    """Fix the window of a canvas with aspect="equal", so that one unit is one inch. Gives the inner size."""
    c.view(0, width - PAD, 0, height - PAD)
    return width - PAD, height - PAD


def words(c, x, y, text, pos="center", color="ink", size="footnotesize"):
    """One line of words; the strut keeps the lines of both languages at one height."""
    c.text((x, y), "\\strut " + text, pos=pos, color=color, size=size, gap=0)


def bead(c, x, y, r=0.08, kind=FULL, width=0.6):
    """A bead: the filling is the sign of the variant."""
    c.circle((x, y), r, fill="accent" if kind == FULL else "white", color="ink", width=width)
    if kind == STRIPED:
        for q in (-0.5, 0.0, 0.5):
            h = r * math.sqrt(1 - q * q)
            c.segment((x + q * r, y - h), (x + q * r, y + h), color="ink", width=width)
    if kind == DOTTED:
        c.circle((x, y), 0.42 * r, fill="ink", color=None)


def disc(radius, r):
    """The places of beads of radius r in a round heap of the given radius, in rows."""
    out, dx, dy = [], 2.25 * r, 2.0 * r
    n = int(radius / dy) + 1
    for j in range(-n, n + 1):
        for i in range(-n - 2, n + 3):
            x, y = (i + 0.5 * (j % 2)) * dx, j * dy
            if math.hypot(x, y) <= radius - 1.35 * r:
                out.append((x, y))
    return out


def crowd(c, x, y, radius, kinds, r=0.055, seed=1):
    """A round population full of beads. `kinds` gives the share of each filling."""
    import random
    c.circle((x, y), radius, fill=tint("ink", 0.95), color="ink", width=0.9)
    spots = disc(radius, r)
    bag = []
    for kind, share in kinds.items():
        bag += [kind] * round(share * len(spots))
    first = next(iter(kinds))
    bag = (bag + [first] * len(spots))[:len(spots)]
    random.Random(seed).shuffle(bag)
    for (dx, dy), kind in zip(spots, bag):
        bead(c, x + dx, y + dy, r, kind, width=0.45)


def cup(c, x, y, wide=0.9, high=0.8, width=1.0):
    """A cup, seen from the side, with the middle of its floor at (x, y)."""
    a, b = 0.5 * wide, 0.38 * wide
    c.polygon([(x - a, y + high), (x - b, y), (x + b, y), (x + a, y + high)], fill=tint("ink", 0.95), color=None)
    c.path([(x - a, y + high), (x - b, y), (x + b, y), (x + a, y + high)], color="ink", width=width)


def cup_of(c, x, y, full, total=10, r=0.075, wide=0.9, high=0.72):
    """A cup with `total` beads, `full` of them filled."""
    import random
    cup(c, x, y, wide, high)
    kinds = [FULL] * full + [HOLLOW] * (total - full)
    random.Random(7 + full).shuffle(kinds)
    rows, k, j = [3, 4, 3], 0, 0
    for j, n in enumerate(rows):
        for i in range(n):
            bead(c, x + (i - (n - 1) / 2) * 2.3 * r, y + r * 1.25 + j * 2.05 * r, r, kinds[k])
            k += 1


def plot(c, xr, yr, box, xticks, yticks, xname="", yname="", xlabels=None, ylabels=None, over=0.1, xarrow=True):
    """The axes of a graph whose data range fills the box (x0, y0, x1, y1) of the sheet. The name of the level axis
    stands under it, and the name of the upright axis over its arrow."""
    f = ph.Frame(c, xr, yr, box=box)
    x0, y0, x1, y1 = box
    c.segment((x0, y0), (x1 + over, y0), width=0.6, arrow="->" if xarrow else None)
    c.segment((x0, y0), (x0, y1 + over), width=0.6, arrow="->")
    for k, t in enumerate(xticks):
        p = f(t, yr[0])
        c.tick(p, (0, 1))
        c.label(p, xlabels[k] if xlabels else f"{t:g}", pos="below", size="footnotesize", gap=2.6, tick=True)
    for k, t in enumerate(yticks):
        p = f(xr[0], t)
        c.tick(p, (1, 0))
        c.label(p, ylabels[k] if ylabels else f"{t:g}", pos="left", size="footnotesize", gap=2.6, tick=True)
    if xname:
        words(c, (x0 + x1) / 2, y0 - 0.31, xname)
    if yname:
        words(c, x0 - 0.12, y1 + over + 0.12, yname, pos="right")
    return f


def bent(points, n=10):
    """Points on a smooth closed line through the points."""
    out, m = [], len(points)
    for i in range(m):
        p0, p1, p2, p3 = (points[(i + k) % m] for k in (-1, 0, 1, 2))
        for k in range(n):
            t = k / n
            out.append(tuple(0.5 * (2 * p1[d] + (p2[d] - p0[d]) * t + (2 * p0[d] - 5 * p1[d] + 4 * p2[d] - p3[d]) * t * t
                             + (3 * p1[d] - p0[d] - 3 * p2[d] + p3[d]) * t ** 3) for d in (0, 1)))
    return out


MALE = [(2.42, 0.1), (2.1, 0.34), (1.6, 0.56), (1.1, 0.7), (0.76, 0.88), (0.62, 1.12), (0.46, 1.3), (0.26, 1.33),
        (0.08, 1.24), (-0.08, 1.08), (-0.17, 0.9), (-0.16, 0.76), (-0.06, 0.72), (0.02, 0.8), (0.07, 0.93), (0.17, 0.93),
        (0.28, 0.84), (0.34, 0.62), (0.34, 0.36), (0.42, 0.12), (0.75, 0.01), (1.5, 0.0), (2.1, 0.02)]
FEMALE = [(1.62, 0.05), (1.4, 0.22), (1.05, 0.36), (0.7, 0.42), (0.44, 0.47), (0.3, 0.56), (0.14, 0.57), (0.03, 0.49),
          (-0.05, 0.4), (-0.02, 0.33), (0.1, 0.31), (0.2, 0.24), (0.27, 0.1), (0.5, 0.01), (1.0, 0.0), (1.4, 0.0)]


def seal(c, x, y, size=1.0, male=False, fill=None, facing=1, width=0.9):
    """An elephant seal on the ground at height y. With facing = 1 its head is at the left, near x."""
    def at(pts):
        return [(x + facing * size * a, y + size * b) for a, b in pts]
    shape, end = (MALE, 2.36) if male else (FEMALE, 1.56)
    big = 1.35 if male else 1.0
    fill = fill or tint("ink", 0.66)
    for dy in (0.1, 0.0):
        tail = [(end - 0.06, 0.02 + dy), (end + 0.14 * big, 0.07 + 1.6 * dy), (end + 0.27 * big, 0.02 + 1.7 * dy),
                (end + 0.12 * big, -0.02 + dy), (end - 0.04, 0.0 + dy * 0.6)]
        c.polygon(at(bent(tail, 6)), fill=fill, color="ink", width=width)
    c.polygon(at(bent(shape)), fill=fill, color="ink", width=width)
    if male:
        c.path(at([(0.07, 0.93), (0.17, 0.95), (0.3, 1.0)]), color="ink", width=width)
        c.path(at([(-0.08, 1.08), (0.0, 1.02), (0.03, 0.95)]), color="ink", width=0.6)
        for k in range(3):
            c.path(at([(0.4 + 0.02 * k, 0.72 - 0.12 * k), (0.5 + 0.03 * k, 0.76 - 0.12 * k),
                       (0.62 + 0.03 * k, 0.74 - 0.12 * k)]), color="ink", width=0.6)
        c.circle(at([(0.26, 1.14)])[0], 0.035 * size, fill="ink", color=None)
        fin = [(0.62, 0.3), (0.86, 0.26), (0.98, 0.1), (1.02, -0.05), (0.86, -0.04), (0.7, 0.06)]
    else:
        c.circle(at([(0.12, 0.46)])[0], 0.03 * size, fill="ink", color=None)
        fin = [(0.42, 0.2), (0.6, 0.17), (0.7, 0.06), (0.74, -0.04), (0.6, -0.03), (0.46, 0.05)]
    c.polygon(at(bent(fin, 6)), fill=fill, color="ink", width=width)
