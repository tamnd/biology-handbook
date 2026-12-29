"""Helpers shared by the figures of B1, Chapter 12, "The other small life". One unit of a drawing is one inch on the page."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "B1"
GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
WATER = tint("water", 0.90)
GOLD = tint("membrane", 0.45)
GREEN = tint("plastid", 0.50)
CELL = tint("water", 0.72)
WALL = tint("wall", 0.55)
YEAST = tint("wall", 0.74)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def lead(c, *pts):
    """A thin line from a label to its part."""
    c.path(list(pts), color="ink", width=0.5)


def oval(x, y, a, b=0.0, n=48, angle=0.0):
    return sh.place(sh.blob(a, b or a, rough=0, n=n), (x, y), angle)


def put(x, y, s=1.0, angle=0.0, flip=False):
    """A function that places points of a drawing at (x, y) with the scale s and turned by the angle."""
    return lambda pts: sh.place(np.asarray(pts, float), (x, y), angle, s, flip)


def curve(pts, n=120):
    return sh.resample(sh.spline(np.asarray(pts, float), 24), n=n)


def bar(c, x, y, long, words, pos="below"):
    """A scale bar with its middle at x."""
    c.path([(x - long / 2, y), (x + long / 2, y)], color="ink", width=1.8)
    say(c, x, y + (0.13 if pos == "above" else -0.13), words)


# ------------------------------------------------------------------------------------------------ cells with a nucleus
SLIPPER = [(0.500, 0.000), (0.482, 0.036), (0.430, 0.060), (0.320, 0.074), (0.120, 0.088), (-0.100, 0.099), (-0.270, 0.095), (-0.400, 0.064), (-0.475, 0.022), (-0.500, 0.000),
           (-0.475, -0.024), (-0.400, -0.066), (-0.270, -0.094), (-0.100, -0.096), (0.040, -0.082), (0.140, -0.060), (0.260, -0.052), (0.400, -0.052), (0.470, -0.032)]
MOUTH = (0.045, -0.022)      # the end of the throat, where the food vacuoles form


def slipper(c, x, y, long, angle=0.0, flip=False, fill=CELL, cilia=0.040, width=0.8, inner=True, vacuoles=(), hair=0.4):
    """Paramecium caudatum, five times as long as wide, with its front at the right. Returns the function that places points."""
    q = put(x, y, long, angle, flip)
    p = sh.resample(sh.spline(np.array(SLIPPER), 10, closed=True), n=int(max(60, 150 * min(1, long))), closed=True)
    nr = sh.normals(p, closed=True)
    if cilia:
        lean = np.array([-0.55, 0.0])
        for a, b in zip(p, nr, strict=True):
            d = b + lean
            d = d / np.hypot(*d)
            c.path(q([a, a + d * cilia]), color="ink", width=hair)
    c.polygon(q(p), fill=fill, color="ink", width=width)
    # the furrow and the throat
    if inner:
        c.spline(q([(0.40, -0.030), (0.28, -0.024), (0.16, -0.030), (0.095, -0.052)]), color="ink", width=width * 0.7)
        c.spline(q([(0.125, -0.050), (0.085, -0.044), MOUTH]), color="ink", width=width * 1.5)
        c.polygon(q(sh.place(sh.blob(0.085, 0.036, rough=0.06, rs=sh.rng("macro")), (-0.060, 0.036), 8)), fill=tint("dna", 0.55), color="ink", width=width * 0.6)
        c.polygon(q(oval(0.020, 0.012, 0.013)), fill=tint("dna", 0.2), color="ink", width=width * 0.4)
        for u in (-0.31, 0.27):
            m = np.array([u, 0.030 if u < 0 else 0.028])
            for k in range(6):
                a = math.radians(60 * k + 15)
                c.path(q([m + 0.017 * np.array([math.cos(a), math.sin(a)]), m + 0.038 * np.array([math.cos(a), math.sin(a)])]), color="water", width=width * 0.8)
            c.polygon(q(oval(*m, 0.017)), fill="white", color="water", width=width * 0.8)
    for (u, v), r, col in vacuoles:
        c.polygon(q(oval(u, v, r)), fill=col, color="ink", width=width * 0.6)
    return q


def barrel(c, x, y, long, angle=0.0, fill=tint("accent", 0.70), width=0.8):
    """Didinium nasutum: a barrel with a cone in front (at the right) and two belts of cilia."""
    q = put(x, y, long, angle)
    half = [(-0.44, 0.0), (-0.42, 0.14), (-0.32, 0.27), (-0.12, 0.34), (0.10, 0.33), (0.26, 0.27), (0.30, 0.13), (0.47, 0.05), (0.50, 0.0)]
    for u, h in ((-0.10, 0.34), (0.24, 0.28)):
        for v in np.linspace(-1, 1, 15):
            a = np.array([u - 0.05 * (1 - v * v) ** 0.5 + 0.02, v * h])
            d = np.array([-0.10, 0.05 * v + 0.0])
            c.path(q([a, a + d + (0, 0.05 * v)]), color="ink", width=width * 0.6)
    p = sh.spline(half, 8)
    c.polygon(q(np.vstack([p, (p * [1, -1])[::-1][1:-1]])), fill=fill, color="ink", width=width)
    for u, h in ((-0.10, 0.34), (0.24, 0.28)):
        t = np.linspace(-1, 1, 15)
        base = np.stack([u + 0.05 * (1 - t * t) ** 0.5, t * h * 0.98], axis=1)
        c.spline(q(base), color="ink", width=width * 0.6)
        for a, v in zip(base, t, strict=True):
            c.path(q([a, a + (-0.085, 0.02 * v)]), color="ink", width=width * 0.6)
    c.polygon(q(oval(-0.22, 0.02, 0.07, 0.11)), fill=tint("dna", 0.55), color="ink", width=width * 0.5)
    return q


def round_diatom(c, x, y, r, width=0.8, rays=20):
    """A round diatom seen on its lid, with golden chloroplasts and rows of pores."""
    c.polygon(oval(x, y, r), fill=tint("membrane", 0.72), color="ink", width=width)
    for k in range(rays):
        a = 2 * math.pi * k / rays
        c.path([(x + 0.80 * r * math.cos(a), y + 0.80 * r * math.sin(a)), (x + 0.97 * r * math.cos(a), y + 0.97 * r * math.sin(a))], color="ink", width=width * 0.4)
    rs = sh.rng("plastids")
    for k in range(9):
        a = 2 * math.pi * k / 9 + rs.uniform(-0.1, 0.1)
        c.polygon(oval(x + 0.52 * r * math.cos(a), y + 0.52 * r * math.sin(a), 0.16 * r, 0.10 * r, angle=math.degrees(a) + 90), fill=tint("membrane", 0.2), color=None)
    c.polygon(oval(x, y, 0.15 * r), fill=tint("dna", 0.55), color="ink", width=width * 0.4)


def boat(c, x, y, long, angle=0.0, width=0.8):
    """A boat-shaped diatom from above: the slit in the middle and two long golden chloroplasts."""
    q = put(x, y, long, angle)
    half = [(-0.5, 0.0), (-0.38, 0.055), (-0.18, 0.095), (0.0, 0.105), (0.18, 0.095), (0.38, 0.055), (0.5, 0.0)]
    p = sh.spline(half, 8)
    c.polygon(q(np.vstack([p, (p * [1, -1])[::-1][1:-1]])), fill=tint("membrane", 0.78), color="ink", width=width)
    for m in (1, -1):
        c.polygon(q([(-0.30, m * 0.020), (0.30, m * 0.020), (0.26, m * 0.058), (0.0, m * 0.076), (-0.26, m * 0.058)]), fill=tint("membrane", 0.25), color=None)
    c.path(q([(-0.42, 0), (-0.03, 0)]), color="ink", width=width * 0.6)
    c.path(q([(0.03, 0), (0.42, 0)]), color="ink", width=width * 0.6)


def yeast(c, x, y, d, seed=0, bud=0.0, angle=30.0, scar=None, nucleus=True, width=1.0, fill=YEAST):
    """A yeast cell of the width d, with a bud of the width bud * d."""
    q = put(x, y, d)
    a = np.array([math.cos(math.radians(angle)), math.sin(math.radians(angle))])
    if bud:
        c.polygon(q(oval(*(a * (0.48 + bud * 0.42)), bud / 2)), fill=fill, color="ink", width=width)
    c.polygon(q(sh.blob(0.52, 0.47, rough=0.02, rs=sh.rng("yeast", seed))), fill=fill, color="ink", width=width)
    if bud:      # the neck is open
        n = np.array([-a[1], a[0]])
        m = a * 0.485
        c.path(q([m - n * 0.085, m + n * 0.085]), color=fill, width=width * 1.8)
    if nucleus:
        c.polygon(q(oval(-0.13, 0.12, 0.13)), fill=tint("dna", 0.50), color="ink", width=width * 0.6)
        c.polygon(q(oval(0.13, -0.12, 0.19)), fill="white", color="water", width=width * 0.7)
        for u, v, t in ((-0.26, -0.18, 40), (0.20, 0.27, -20)):
            c.polygon(q(oval(u, v, 0.075, 0.035, angle=t)), fill=tint("energy", 0.45), color=None)
    if scar is not None:
        r = np.array([math.cos(math.radians(scar)), math.sin(math.radians(scar))]) * 0.455
        c.polygon(q(oval(*r, 0.055, 0.105, angle=scar)), fill="white", color="ink", width=width * 0.8)


def thread(c, pts, wide, crosses=(), fill=YEAST, width=0.8, n=120):
    """A thread of a mould along the points with a round tip and cross walls at parts of its length."""
    p = curve(pts, n)
    s = sh.steps(p)
    v = wide * np.sqrt(np.clip(1 - np.clip(1 - (s[-1] - s) / (wide / 2), 0, 1) ** 2, 0.0, 1))
    v = np.maximum(v, wide * 0.05)
    c.polygon(sh.tube(p, v), fill=fill, color="ink", width=width)
    nr = sh.normals(p)
    for u in crosses:
        k = int(u * (n - 1))
        c.path([p[k] + nr[k] * wide / 2, p[k] - nr[k] * wide / 2], color="ink", width=width * 0.8)
    return p


def web(c, lines, wide, crosses=(), fill=YEAST, width=0.8, grain=0.0):
    """Branched threads of a mould as one outline. lines are lists of points, crosses are pairs (number of the line, part of its length)."""
    runs = [curve(p, 90) for p in lines]
    tubes = []
    for p in runs:
        s = sh.steps(p)
        v = wide * np.sqrt(np.clip(1 - np.clip(1 - (s[-1] - s) / (wide / 2), 0, 1) ** 2, 0.0025, 1))
        tubes.append(sh.tube(p, v))
    out = sh.union(tubes, grain or wide / 12, 1.6, n=460)
    c.polygon(out, fill=fill, color="ink", width=width)
    for i, u in crosses:
        p = runs[i]
        k = int(u * 89)
        n = sh.normals(p)[k] * wide / 2
        c.path([p[k] + n, p[k] - n], color="ink", width=width * 0.8)


# ------------------------------------------------------------------------------------------------ cells without a nucleus
def rod(c, x, y, long, wide, angle=0.0, fill=GREY, width=0.8, dna=False):
    q = put(x, y, 1.0, angle)
    c.polygon(q(sh.capsule(long, wide, 120)), fill=fill, color="ink", width=width)
    if dna:
        c.polygon(q(sh.blob(0.30 * long, 0.24 * wide, 0.16, sh.rng("nucleoid"), n=40)), fill=tint("dna", 0.62), color=None)
    return q


def square_cell(c, x, y, side, angle=0.0, fill=tint("signal", 0.72), width=0.9, bubbles=True):
    """Haloquadratum from above: a thin square with bubbles of gas along its edges."""
    q = put(x, y, side, angle)
    e = sh.blob(0.5, 0.5, rough=0.0, n=200, power=9.0)
    c.polygon(q(e), fill=fill, color="ink", width=width)
    if bubbles:
        rs = sh.rng("gas")
        for k in range(20):
            t = (k + 0.5) / 20 * 4
            s, f = int(t), t - int(t) - 0.5
            p = [(f * 0.84, -0.41), (0.41, f * 0.84), (-f * 0.84, 0.41), (-0.41, -f * 0.84)][s]
            p = np.array(p) + rs.uniform(-0.025, 0.025, 2)
            c.polygon(q(oval(*p, rs.uniform(0.022, 0.036))), fill="white", color=None)


def bean(c, x, y, long, width=0.8):
    """Ostreococcus: one chloroplast that fills half of the cell, one nucleus, one mitochondrion."""
    q = put(x, y, long)
    c.polygon(q(sh.blob(0.5, 0.42, 0.03, sh.rng("bean"))), fill="white", color="ink", width=width)
    c.spline(q([(-0.40, 0.06), (-0.28, 0.27), (0.02, 0.35), (0.28, 0.27), (0.36, 0.10), (0.18, 0.08), (-0.05, 0.05), (-0.22, 0.00)]), closed=True, fill=GREEN, color=None)
    c.polygon(q(oval(-0.10, -0.18, 0.17, 0.14)), fill=tint("dna", 0.50), color="ink", width=width * 0.5)
    c.polygon(q(oval(0.24, -0.10, 0.09, 0.06)), fill=tint("energy", 0.45), color=None)


# ------------------------------------------------------------------------------------------------ guests of cells
HEAD = [(0, 119.5), (43, 90), (43, 29.5), (0, 0), (-43, 29.5), (-43, 90)]      # the outline of the head of T4 in nanometres


def phage(c, x, y, nm, angle=0.0, short=False, full=True, legs="stand", width=0.8, fill=tint("accent", 0.55), leg_width=None, stripes=True):
    """Phage T4 with the middle of its plate at (x, y); nm is the length of a nanometre in the drawing. The numbers in nanometres
    are those of the text: the head 119.5 by 86, the sheath 92.5 by 24, the plate 52 by 27 and legs of 2 x 70."""
    q = put(x, y, nm, angle)
    top = 13.5 + (42 if short else 92.5)
    wide = 34 if short else 24
    lw = leg_width or width
    for m in (1, -1):
        for k, (a, b) in enumerate(((66, 26), (50, 38), (28, 46))):
            foot = np.array([m * 18, 2])
            if legs == "stand":
                knee = foot + (m * a * 0.86, b)
                tip = np.array([knee[0] + m * (30 - 10 * k), -13.5 - (6 if short else 12) - 3 * k])
            elif legs == "up":
                knee = foot + (m * (30 - 8 * k), 62)
                tip = knee + (m * (4 - 3 * k), 70)
            else:
                break
            c.path(q([foot, knee, tip]), color="ink", width=lw)
    if short:
        c.polygon(q([(-4, -46), (4, -46), (4, 0), (-4, 0)]), fill=GREY, color="ink", width=width * 0.5)
    c.polygon(q([(-wide / 2, 10), (wide / 2, 10), (wide / 2, top), (-wide / 2, top)]), fill=tint("accent", 0.80), color="ink", width=width)
    if stripes:
        for v in np.linspace(10, top, 7 if short else 13)[1:-1]:
            c.path(q([(-wide / 2, v), (wide / 2, v)]), color="ink", width=width * 0.5)
    c.polygon(q([(-26, 4), (-17, 13.5), (17, 13.5), (26, 4), (17, -13.5), (-17, -13.5)]), fill="accent", color="ink", width=width * 0.8)
    c.polygon(q([(-7, top), (7, top), (7, top + 9), (-7, top + 9)]), fill=tint("accent", 0.80), color="ink", width=width * 0.8)
    h = np.array(HEAD) + (0, top + 3)
    c.polygon(q(h), fill=fill if full else "white", color="ink", width=width)
    if stripes:
        c.path(q(np.array([(-43, 29.5), (0, 44), (43, 29.5)]) + (0, top + 3)), color="ink", width=width * 0.5)
        c.path(q(np.array([(-43, 90), (0, 75), (43, 90)]) + (0, top + 3)), color="ink", width=width * 0.5)
        c.path(q(np.array([(0, 44), (0, 75)]) + (0, top + 3)), color="ink", width=width * 0.5)
    return q


def giant_virus(c, x, y, um, width=0.8, hairs=130, clip=None):
    """Mimivirus: a coat of 500 nm in a fur of fibres, 750 nm in all. um is the length of a micrometre in the drawing."""
    rs = sh.rng("fur")
    for k in range(hairs):
        a = 2 * math.pi * k / hairs
        d = np.array([math.cos(a), math.sin(a)])
        r = rs.uniform(0.355, 0.375)
        c.path([(x + 0.23 * um * d[0], y + 0.23 * um * d[1]), (x + r * um * d[0], y + r * um * d[1])], color="accent", width=width * 0.5)
    six = [(x + 0.25 * um * math.cos(math.radians(60 * k + 30)), y + 0.25 * um * math.sin(math.radians(60 * k + 30))) for k in range(6)]
    c.polygon(six, fill=tint("accent", 0.55), color="ink", width=width)
    return six


def ring_rna(c, x, y, long, wide=0.0, angle=0.0, width=1.0, rungs=15):
    """A viroid: a ring of RNA folded flat into a rod, with a few places where the sides do not pair."""
    q = put(x, y, long, angle)
    h = (wide or 0.05 * long) / long
    u = np.linspace(-0.5, 0.5, 60)
    v = h * (0.5 + 0.35 * np.exp(-((u + 0.22) / 0.025) ** 2) + 0.35 * np.exp(-((u - 0.08) / 0.025) ** 2) + 0.35 * np.exp(-((u - 0.33) / 0.025) ** 2)) * np.sqrt(np.clip(1 - (2 * np.abs(u)) ** 24, 0, 1))
    if rungs:
        for r in np.linspace(-0.45, 0.45, rungs):
            if min(abs(r + 0.22), abs(r - 0.08), abs(r - 0.33)) > 0.03:
                c.path(q([(r, -h / 2), (r, h / 2)]), color="rna", width=width * 0.6)
    c.path(q(np.vstack([np.stack([u, v], 1), np.stack([u, -v], 1)[::-1]])), color="rna", width=width, closed=True)
