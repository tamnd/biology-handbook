"""Helpers shared by the figures of F5, Chapter 12, "Small numbers". On a sheet one unit is one inch of the print, so a
gap between two labels keeps its size in both languages."""

import math
import os
import random

from bhb.figlib import physics as ph
from bhb.figlib import tint

CODE = "F5"
PAD = 0.12                 # inches, the two margins of the canvas together
HERE = os.path.dirname(os.path.abspath(__file__))
BIRTH, DEATH = 0.2845, 0.2350          # black robin, for one female in one year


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


def plot(c, xr, yr, box, xticks, yticks, xname="", yname="", xlabels=None, ylabels=None, over=0.1):
    """The axes of a graph whose data range fills the box (x0, y0, x1, y1) of the sheet. The name of the level axis
    stands under it, and the name of the upright axis over its arrow."""
    f = ph.Frame(c, xr, yr, box=box)
    x0, y0, x1, y1 = box
    c.segment((x0, y0), (x1 + over, y0), width=0.6, arrow="->")
    c.segment((x0, y0), (x0, y1 + over), width=0.6, arrow="->")
    for k, t in enumerate(xticks):
        p = f(t, yr[0])
        c.tick(p, (0, 1))
        c.label(p, xlabels[k] if xlabels else f"{t:g}", pos="below", size="footnotesize", gap=2.6, tick=True,
                math=not xlabels)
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


def rod(c, x, y, half, r, angle, share, first, second, edge="ink", width=0.8, dots=True):
    """A rod-shaped cell with the middle at (x, y). The first colour fills `share` of its length, from the left end; the
    second colour fills the rest and carries small dots, so that the two parts read without colour too."""
    ca, sa = math.cos(math.radians(angle)), math.sin(math.radians(angle))

    def at(u, v):
        return (x + u * ca - v * sa, y + u * sa + v * ca)

    def reach(u):
        over = abs(u) - half
        return r if over <= 0 else math.sqrt(max(0.0, r * r - over * over))

    end = half + r
    cut = -end + 2 * end * share
    for a, b, fill in ((-end, cut, first), (cut, end, second)):
        us = [a + (b - a) * k / 40 for k in range(41)]
        c.polygon([at(u, reach(u)) for u in us] + [at(u, -reach(u)) for u in reversed(us)], fill=fill, color=None)
    if dots:
        step = 0.52 * r
        k = 0
        u = cut + 0.6 * step
        while u < end - 0.3 * r:
            for v in ((-0.5, 0.5) if k % 2 else (0.0,)):
                if abs(v * r) < reach(u) - 0.25 * r:
                    c.circle(at(u, v * r), 0.075 * r + 0.004, n=16, fill="ink", color=None)
            u += step
            k += 1
    us = [-end + 2 * end * k / 80 for k in range(81)]
    c.polygon([at(u, reach(u)) for u in us] + [at(u, -reach(u)) for u in reversed(us)], color=edge, width=width)


def thread(c, x, y, long=0.3, angle=0.0, color="accent", width=1.3, high=0.035, waves=2.0, part=(0.0, 1.0)):
    """A wavy thread, the sign of one messenger RNA, with its middle at (x, y)."""
    ca, sa = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    pts = []
    for k in range(41):
        t = part[0] + (part[1] - part[0]) * k / 40
        u, v = (t - 0.5) * long, high * math.sin(2 * math.pi * waves * t)
        pts.append((x + u * ca - v * sa, y + u * sa + v * ca))
    c.path(pts, color=color, width=width)


def bead(c, x, y, r=0.06, full=False, width=0.7):
    """A cell in a tree. A filled one is a mutant."""
    c.circle((x, y), r, fill="accent" if full else "white", color="ink", width=width)


def tree(c, x, top, wide, drop, rows, mutant, r=0.055, width=0.7):
    """A tree of dividing cells from the top down. `mutant` is (row, place) of the cell in which the mutation comes. Gives
    the places of the cells, row by row."""
    at = []
    for j in range(rows):
        n = 2 ** j
        at.append([(x + wide * ((i + 0.5) / n - 0.5), top - j * drop) for i in range(n)])

    def full(j, i):
        return j >= mutant[0] and i >> (j - mutant[0]) == mutant[1]

    for j in range(1, rows):
        for i, p in enumerate(at[j]):
            hot = full(j, i) and full(j - 1, i // 2)
            c.segment(at[j - 1][i // 2], p, color="accent" if hot else "ink", width=1.5 * width if hot else width)
    for j in range(rows):
        for i, p in enumerate(at[j]):
            bead(c, *p, r, full(j, i), width)
    return at


def flash(c, x, y, size=0.09):
    """A star with eight points: here the mutation comes."""
    pts = []
    for k in range(16):
        q = size if k % 2 == 0 else 0.45 * size
        pts.append((x + q * math.cos(math.pi * k / 8), y + q * math.sin(math.pi * k / 8)))
    c.polygon(pts, fill="ink", color=None)


def poisson(mean, n):
    """The share of the count n, eq:f5-12-poisson."""
    return math.exp(-mean + n * math.log(mean) - math.lgamma(n + 1))


def flock(n0, years, rnd, b=BIRTH, d=DEATH):
    """One run of births and deaths by the method of Gillespie: the times of the steps and the counts after them."""
    t, n, times, counts = 0.0, n0, [0.0], [n0]
    while n > 0:
        t += -math.log(1.0 - rnd.random()) / ((b + d) * n)
        if t >= years:
            break
        n += 1 if rnd.random() < b / (b + d) else -1
        times.append(t)
        counts.append(n)
    return times, counts


def stairs(times, counts, end):
    """The corners of a stepped line. A flock that has died out stops at its last step."""
    pts = [(times[0], counts[0])]
    for k in range(1, len(times)):
        pts += [(times[k], counts[k - 1]), (times[k], counts[k])]
    if counts[-1] > 0:
        pts.append((end, counts[-1]))
    return pts


BIRD = [(-0.36, 0.13), (-0.28, 0.2), (-0.17, 0.2), (-0.09, 0.12), (0.06, 0.08), (0.2, 0.0), (0.3, -0.03), (0.47, 0.03),
        (0.46, -0.03), (0.3, -0.12), (0.14, -0.17), (-0.04, -0.19), (-0.2, -0.13), (-0.29, 0.0)]


def bird(c, x, y, size=1.0, fill=None):
    """A small dark bird on two thin legs, seen from the left side."""
    def at(pts):
        return [(x + size * a, y + size * b) for a, b in pts]
    for u in (-0.06, 0.06):
        c.path(at([(u, -0.17), (u - 0.03, -0.31)]), color="ink", width=0.9)
        c.path(at([(u - 0.1, -0.31), (u + 0.04, -0.31)]), color="ink", width=0.9)
    c.polygon(at([(-0.34, 0.15), (-0.45, 0.115), (-0.335, 0.09)]), fill="ink", color=None)
    c.polygon(at(bent(BIRD)), fill=fill or tint("ink", 0.35), color="ink", width=0.8)
    c.path(at([(-0.08, 0.03), (0.06, -0.07), (0.27, -0.06)]), color="ink", width=0.8)
    c.circle(at([(-0.27, 0.135)])[0], 0.022 * size, fill="white", color=None)


def shake(seed):
    return random.Random(seed)
