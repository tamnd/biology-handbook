"""Helpers shared by the figures of G2, Chapter 11, "Gene control in eukaryotes". One unit of a drawing is one inch on the page.

The two strands of DNA are two shades of grey-blue. A spool of histones is a sand-coloured disc with two turns of the thread. The donor nucleus, LexA and the enhancers are orange,
RNA polymerase is a rounded body in plum, a message is a teal wave. A dashed arrow means closed, a full arrow means read."""

import csv
import math
import os

import numpy as np

from bhb.figlib import BACK, FILL, MAIN, MARK, tint
from bhb.figlib.bio import shape as sh

CODE = os.path.basename(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", os.path.basename(os.path.dirname(os.path.abspath(__file__))))
STRAND = (tint("muted", 0.0), tint("muted", 0.45))
REP, REP_FILL = "series2", tint("series2", 0.45)
POL, POL_FILL = "protein", tint("protein", 0.62)
RNA = "series3"
GEN = tint("wall", 0.72)
SPOOL = tint("membrane", 0.55)
HAZE = tint("muted", 0.86)
CELL = tint("wall", 0.90)
GAP = 0.055      # between the two strands


def rows(folder, name):
    with open(os.path.join(DATA, folder, "extract", name), newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def inch(c, w=None, h=None):
    """Fix the scale of the canvas: one unit is one inch."""
    c.scale_for = lambda width, height: (2.54, 2.54)
    if w:
        c.view(0, w, 0, h)
    return c


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def put(pts, x, y, s=1.0, turn=0.0):
    a = math.radians(turn)
    r = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
    return s * np.asarray(pts, float) @ r.T + np.array([x, y])


# ------------------------------------------------------------------------------------------------ DNA
def dna(c, x0, x1, y, ends=True, width=1.5):
    """Two strands from x0 to x1. The coding strand is the upper one, with its 5' end on the left."""
    for k, dy in enumerate((GAP / 2, -GAP / 2)):
        c.segment((x0, y + dy), (x1, y + dy), color=STRAND[k], width=width, layer=BACK)
    if ends:
        for x, up, low, pos in ((x0 - 0.01, "5'", "3'", "left"), (x1 + 0.01, "3'", "5'", "right")):
            c.label((x, y + 0.075), up, pos=pos, gap=0, math=False, tick=True)
            c.label((x, y - 0.075), low, pos=pos, gap=0, math=False, tick=True)


def gene(c, x0, x1, y, word, fill=None, h=0.20, color="ink", broken=False, italic=True):
    """A gene or a control place as a box on the DNA."""
    c.rounded_rect(x0, y - h / 2, x1, y + h / 2, 0.03, fill=fill or "white", color=color, width=0.8, layer=FILL)
    if word:
        say(c, (x0 + x1) / 2, y + (h / 2 + 0.11 if broken else 0), r"\textit{" + word + "}" if italic else word)
    if broken:
        c.segment((x0 - 0.03, y - h / 2 - 0.04), (x1 + 0.03, y + h / 2 + 0.04), color="series5", width=1.6, layer=MARK)
        c.segment((x0 - 0.03, y + h / 2 + 0.04), (x1 + 0.03, y - h / 2 - 0.04), color="series5", width=1.6, layer=MARK)


def reading(c, x0, x1, y, on):
    """The arrow of the reading: full when the genes are read, dashed when they are closed."""
    c.arrow((x0, y), (x1, y), color="ink" if on else "muted", width=1.9 if on else 1.1, dash="solid" if on else "dashed")


def helix(c, x0, x1, y, r=0.16, pitch=0.62, width=2.6, rungs=True, phase=0.0):
    """A right-handed double helix along the page: a strand in front goes down from left to right."""
    w = 2 * math.pi / pitch
    lag = 2.45
    if rungs:
        for x in np.arange(x0 + pitch / 21, x1, pitch / 10.5):
            a, b = y + r * math.cos(w * (x - x0) + phase), y + r * math.cos(w * (x - x0) + phase + lag)
            c.segment((x, a), (x, b), color=HAZE, width=1.2, layer=BACK)
    n = max(60, int((x1 - x0) / pitch * 40))
    xs = np.linspace(x0, x1, n)
    for front in (False, True):
        for k, f in enumerate((phase, phase + lag)):
            t = w * (xs - x0) + f
            ok = (np.sin(t) > 0) == front
            i = 0
            while i < n:
                if not ok[i]:
                    i += 1
                    continue
                j = i
                while j + 1 < n and ok[j + 1]:
                    j += 1
                a, b = max(0, i - 1), min(n - 1, j + 1)
                pts = [(x, y + r * math.cos(w * (x - x0) + f)) for x in xs[a:b + 1]]
                if len(pts) > 1:
                    if front:
                        c.path(pts, color="white", width=width + 1.6, layer=FILL)
                    c.path(pts, color=STRAND[k], width=width, layer=FILL if front else BACK)
                i = j + 1


# ------------------------------------------------------------------------------------------------ proteins
CHAIN = [(0.012, 0.40), (0.10, 0.435), (0.185, 0.395), (0.212, 0.325), (0.135, 0.268), (0.212, 0.205), (0.175, 0.145), (0.125, 0.115), (0.185, 0.06), (0.155, 0.0), (0.075, 0.0), (0.05, 0.065),
         (0.07, 0.12), (0.012, 0.17)]


def repressor(c, x, y, s=1.0, turn=0.0, full=False, layer=MAIN, fill=None):
    """A pair of repressor chains. (x, y) is the middle between its feet. Each chain has its pocket on the outer side. With an inducer (full) the feet spread."""
    for m in (-1, 1):
        half = [(m * (a + (0.05 if full and b < 0.1 else 0.0)), b + (0.02 if full and b < 0.1 else 0.0)) for a, b in CHAIN]
        c.spline(put(half, x, y, s, turn), closed=True, fill=fill or REP_FILL, color=REP, width=1.0, layer=layer)
        if full:
            c.circle(put([(m * 0.185, 0.268)], x, y, s, turn)[0], 0.045 * s, fill="series1", color="series1", width=0.4, layer=MARK)


def polymerase(c, x, y, s=1.0, flip=False):
    """RNA polymerase round the DNA: a body behind the DNA."""
    m = -1 if flip else 1
    pts = [(-0.30, 0.02), (-0.27, 0.20), (-0.08, 0.27), (0.14, 0.25), (0.31, 0.15), (0.33, 0.04), (0.20, 0.02), (0.20, -0.03), (0.31, -0.06), (0.27, -0.16), (0.08, -0.21), (-0.18, -0.19)]
    c.spline([(x + m * s * a, y + s * b) for a, b in pts], closed=True, fill=POL_FILL, color=POL, width=1.1, layer=BACK)


def wave(c, pts, amp=0.035, waves=7, width=1.7, color=RNA, layer=MAIN):
    """A message as a wave along the line through pts."""
    line = sh.resample(sh.spline(pts), n=waves * 14)
    n = sh.normals(line)
    t = np.linspace(0, waves * 2 * math.pi, len(line))
    c.path(line + n * (amp * np.sin(t))[:, None], color=color, width=width, layer=layer)


def dot(c, x, y, r=0.042, color="series1"):
    c.circle((x, y), r, fill=color, color=color, width=0.4, layer=MARK)


# ------------------------------------------------------------------------------------------------ packed DNA
def spool(c, x, y, r=0.10, turn=0.0, layer=MAIN):
    """A nucleosome from the side: a disc with two turns of the thread in front."""
    c.circle((x, y), r, fill=SPOOL, color="membrane", width=0.8, layer=layer)
    for d in (0.34, -0.26):
        t = np.linspace(-1, 1, 15)
        h = math.sqrt(1 - d * d)
        q = np.stack([1.10 * h * t, d - 0.24 * (1 - t * t)], axis=1)
        c.path(put(q, x, y, r, turn), color=STRAND[0], width=1.7, layer=layer)


def beads(c, pts, r=0.10, skip=(), thread=1.7):
    """A thread through pts with a spool at each point that is not in skip."""
    pts = np.asarray(pts, float)
    c.spline(pts, color=STRAND[0], width=thread, layer=BACK)
    for k, p in enumerate(pts):
        if k in skip:
            continue
        a, b = pts[max(k - 1, 0)], pts[min(k + 1, len(pts) - 1)]
        spool(c, p[0], p[1], r, math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])))


def along(line, step, start=0.0):
    """Points every step inches along a curve."""
    q = sh.resample(line, step=0.005)
    k = max(1, int(round(step / 0.005)))
    return q[int(start / 0.005)::k]


# ------------------------------------------------------------------------------------------------ proteins and animals
def lump(c, x, y, r, fam, rough=0.10, key=0, a=1.0, layer=MAIN, k=0.45):
    """A protein as a rounded lump."""
    c.path(sh.place(sh.blob(r * a, r, rough, sh.rng("lump", key)), (x, y)), closed=True, fill=tint(fam, k), color=fam, width=1.0, layer=layer)


def donor(c, x, y, r):
    c.circle((x, y), r, fill=tint("series2", 0.40), color="series2", width=1.0, layer=MARK)


def egg(c, x, y, r):
    """An egg of the clawed frog with its dark upper side."""
    c.circle((x, y), r, fill=tint("wall", 0.80), color="ink", width=0.0, layer=BACK)
    t = np.radians(np.linspace(8, 172, 40))
    cap = np.stack([x + r * np.cos(t), y + r * np.sin(t)], axis=1)
    s = np.linspace(-1, 1, 24)
    low = np.stack([x + 0.99 * r * s, y + 0.14 * r + 0.05 * r * np.sin(7 * s)], axis=1)
    c.path(np.vstack([cap, low]), closed=True, fill=tint("wall", 0.15), color=None, layer=BACK)
    c.circle((x, y), r, color="ink", width=1.0, layer=FILL)


def pipette(c, tip, deg, long=0.6, r0=0.045, r1=0.11):
    """A thin glass tube with its tip at tip."""
    a = math.radians(deg)
    d, n = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])
    tip = np.asarray(tip, float)
    one = [tip + r0 * n, tip + 0.45 * long * d + 1.25 * r0 * n, tip + long * d + r1 * n]
    two = [tip - r0 * n, tip + 0.45 * long * d - 1.25 * r0 * n, tip + long * d - r1 * n]
    c.path(one + two[::-1], closed=True, fill=tint("water", 0.80), color=None, layer=FILL)
    for q in (one, two):
        c.path(q, color="ink", width=0.9, layer=MAIN)


def tadpole(c, x, y, s, gut=True):
    """A tadpole of the clawed frog from the side, its snout at (x, y) on the left, s inches long. Gives back the middle of the belly."""
    def q(pts):
        return np.array([(x + s * a, y + s * b) for a, b in pts])
    fin = [(0.30, 0.03), (0.42, 0.10), (0.60, 0.125), (0.80, 0.09), (0.93, 0.035), (1.0, 0.0), (0.93, -0.035), (0.78, -0.085), (0.58, -0.115), (0.42, -0.12), (0.34, -0.09)]
    c.spline(q(fin), closed=True, fill=tint("membrane", 0.85), color="muted", width=0.8, layer=BACK)
    c.spline(q([(0.28, 0.055), (0.45, 0.05), (0.72, 0.028), (0.95, 0.002), (0.95, -0.004), (0.72, -0.024), (0.45, -0.045), (0.30, -0.06)]), closed=True, fill=tint("wall", 0.45), color="muted", width=0.7,
             layer=FILL)
    body = [(0.0, 0.0), (0.03, 0.055), (0.12, 0.10), (0.24, 0.105), (0.34, 0.07), (0.40, 0.01), (0.385, -0.08), (0.31, -0.145), (0.20, -0.15), (0.10, -0.105), (0.025, -0.04)]
    c.spline(q(body), closed=True, fill=tint("wall", 0.70), color="ink", width=1.0, layer=FILL)
    c.spline(q([(0.02, -0.025), (0.0, -0.09), (-0.04, -0.13)]), color="ink", width=0.7, layer=FILL)
    c.circle(q([(0.105, 0.045)])[0], 0.024 * s, fill="ink", color="ink", width=0.4)
    c.circle(q([(0.099, 0.052)])[0], 0.007 * s, fill="white", color="white", width=0.2, layer=MARK)
    mid = q([(0.265, -0.045)])[0]
    if gut:
        t = np.linspace(0.9, 5.0 * math.pi, 150)
        rad = 0.083 * s * t / t[-1]
        spiral = np.stack([mid[0] + 1.12 * rad * np.cos(t), mid[1] + rad * np.sin(t)], axis=1)
        c.path(spiral, color=tint("series2", 0.05), width=3.4 * s / 2, layer=MAIN)
        c.path(spiral, color=tint("series2", 0.72), width=2.1 * s / 2, layer=MAIN)
    return mid


# ------------------------------------------------------------------------------------------------ in space
def smooth(pts, n=12):
    """A Catmull-Rom curve through points in space."""
    p = np.asarray(pts, float)
    p = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    out = []
    for i in range(1, len(p) - 2):
        a, b, c, d = p[i - 1:i + 3]
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out + [p[-2]])


def tube_items(line, color, width, casing=1.3, cut=4):
    """Depth and drawing for pieces of a thick line in space (page inches)."""
    pts, out = np.asarray(line, float), []
    for i in range(0, len(pts) - 1, cut):
        q, inner = pts[max(i - 1, 0):i + cut + 2], pts[i:i + cut + 1]

        def draw(c, q=q, inner=inner):
            if casing:
                c.path(inner[:, :2], color="white", width=width + 2 * casing)
            c.path(q[:, :2], color=color, width=width)
        out.append((q[:, 2].mean(), draw))
    return out


def paint(c, items):
    for _, draw in sorted(items, key=lambda t: t[0]):
        draw(c)


# ------------------------------------------------------------------------------------------------ paws
def print_of(c, x, y, s, toes, extra=()):
    """The print of a front paw of a cat: one large pad and the toes; the toes named in extra are orange."""
    pad = [(-0.36, -0.30), (-0.42, -0.02), (-0.20, 0.22), (0.0, 0.30), (0.20, 0.22), (0.42, -0.02), (0.36, -0.30), (0.16, -0.26), (0.0, -0.34), (-0.16, -0.26)]
    c.spline(put(pad, x, y, s), closed=True, fill=tint("ink", 0.45), color="ink", width=0.8, layer=MAIN)
    for k, (a, d, r) in enumerate(toes):
        t = math.radians(a)
        p = (x + s * d * math.cos(t), y + s * d * math.sin(t))
        fam = "series2" if k in extra else "ink"
        c.path(put(sh.blob(1.32 * r, r, 0.03, sh.rng("toe", k)), p[0], p[1], s, a), closed=True, fill=tint(fam, 0.45), color=fam, width=0.8, layer=MAIN)
