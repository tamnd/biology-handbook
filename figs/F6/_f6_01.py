"""Helpers shared by the figures of F6, Chapter 1, "Hello, cell". One unit of a drawing is one inch on the page.

The yeast cell stands upright with its bud on top, as in the program of the chapter. Its septin ring has the accent
colour in each figure. A thing that a machine prints or shows stands on a tint.
"""

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh
from bhb.figlib.tikz import MAIN

GLASS = tint("ink", 0.93)
CASE = tint("ink", 0.70)
DARK = tint("ink", 0.25)
SHADE = tint("accent", 0.80)
PAPER = "white"

CELL = ["     .--.", "    (    )", "   .-====-.", "  (        )", " (    ()    )", "  (        )", "   '------'"]


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center", color="ink"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, color=color)


def put(x, y, s=1.0, angle=0.0):
    return lambda pts: sh.place(np.asarray(pts, float), (x, y), angle, s)


def lead(c, *pts):
    """A thin line from a label to a part."""
    c.path(list(pts), color="muted", width=0.6)


def yeast(c, x, y, s, angle=0.0, k=1.0, fine=True):
    """A yeast cell with its bud on top, cut through the middle. The mother cell is s wide, with its centre at (x, y).
    Gives back the function that puts a point of the cell on the page."""
    q = put(x, y, s, angle)
    a, b, r, up, gap = 0.50, 0.47, 0.285, 0.715, 0.135
    t0 = np.arcsin(gap / a)
    t = np.linspace(np.pi / 2 + t0, np.pi / 2 - t0 + 2 * np.pi, 90)
    mother = np.stack([a * np.cos(t), b * np.sin(t)], axis=1)
    u0 = np.arcsin(gap / r)
    u = np.linspace(-np.pi / 2 + u0, 3 * np.pi / 2 - u0, 60)
    bud = np.stack([r * np.cos(u), up + 0.97 * r * np.sin(u)], axis=1)
    out = sh.soften(sh.resample(np.vstack([mother, bud]), n=170, closed=True), 4)
    c.polygon(q(out), fill=tint("wall", 0.45), color="ink", width=0.9 * k)
    inner = sh.offset(out, -0.034)
    c.polygon(q(inner), fill=tint("membrane", 0.90), color="membrane", width=0.6 * k)
    if fine:  # ribosomes: small grains that keep clear of the nucleus, the vacuole and the edge
        rs = sh.rng("grains", 7)
        spots = []
        for v in rs.uniform((-0.47, -0.45), (0.47, 0.98), (900, 2)):
            low = np.hypot(v[0] / 0.44, v[1] / 0.41) < 1
            high = np.hypot(v[0], v[1] - up) < r - 0.06
            if not (low or high) or np.hypot((v[0] - 0.03) / 0.21, (v[1] - 0.10) / 0.20) < 1 or np.hypot((v[0] + 0.14) / 0.20, (v[1] + 0.20) / 0.17) < 1:
                continue
            if all(np.hypot(*(v - p)) > 0.042 for p in spots):
                spots.append(v)
        c.stipple(q(np.array(spots)), 0.011 * s, color=tint("rna", 0.35), layer=MAIN)
        c.polygon(q(sh.blob(0.165, 0.135, 0.05, sh.rng("sap", 2)) + (-0.14, -0.20)), fill=tint("water", 0.70), color="water", width=0.6 * k)
    nucleus = sh.blob(0.175, 0.165, 0.0, n=48) + (0.03, 0.10)
    c.polygon(q(nucleus), fill=tint("dna", 0.72), color="dna", width=0.9 * k)
    if fine:
        for i, (dx, dy) in enumerate([(-0.07, 0.05), (0.03, 0.07), (-0.02, -0.02), (0.07, -0.03), (-0.05, -0.08)]):
            th = np.linspace(0, 2.6 * np.pi, 26)
            curl = np.stack([0.030 * np.cos(th + i) + 0.010 * th / 3, 0.026 * np.sin(1.3 * th + i)], axis=1)
            c.path(q(curl + (0.02 + dx, 0.10 + dy)), color="dna", width=0.55 * k)
    ring(c, q, k)
    return q


def ring(c, q, k=1.0):
    """The ring of septins, seen a little from above, round the neck."""
    t = np.linspace(0, 2 * np.pi, 50)
    band = np.stack([0.148 * np.cos(t), 0.452 + 0.034 * np.sin(t)], axis=1)
    c.path(q(band), color="accent", width=2.3 * k, closed=True)


def sheet(c, x, y, wide, tall, rows=((0, 0.5), (0, 0.7), None, (0, 0.6), (1, 0.6), (1, 0.45), (0, 0.1)), k=1.0):
    """A sheet of paper with a folded corner; (x, y) is its lower left corner. rows are the lines of the text: how many
    steps to the right, and the length as a share of the width."""
    f = 0.20 * wide
    c.polygon([(x, y), (x + wide, y), (x + wide, y + tall - f), (x + wide - f, y + tall), (x, y + tall)], fill=PAPER, color="ink", width=1.0 * k)
    c.polygon([(x + wide - f, y + tall), (x + wide - f, y + tall - f), (x + wide, y + tall - f)], fill=CASE, color="ink", width=0.8 * k)
    step = (tall - 1.6 * f) / max(len(rows), 1)
    for i, row in enumerate(rows):
        if row:
            x0, yy = x + wide * (0.13 + 0.13 * row[0]), y + tall - 1.35 * f - i * step
            c.path([(x0, yy), (x0 + wide * row[1], yy)], color="muted", width=1.3 * k)


def screen(c, x, y, wide, tall, k=1.0, stand=True):
    """A screen; (x, y) is the lower left corner of its case. Gives back the glass as (x0, y0, x1, y1)."""
    if stand:
        m = x + wide / 2
        c.polygon([(m - 0.10, y), (m + 0.10, y), (m + 0.13, y - 0.11), (m - 0.13, y - 0.11)], fill=CASE, color="ink", width=0.8 * k)
        c.segment((m - 0.26, y - 0.115), (m + 0.26, y - 0.115), color="ink", width=1.8 * k)
    c.rounded_rect(x, y, x + wide, y + tall, 0.06, fill=CASE, color="ink", width=1.0 * k)
    e = 0.055
    c.rounded_rect(x + e, y + e, x + wide - e, y + tall - e, 0.03, fill=GLASS, color="ink", width=0.6 * k)
    return x + e, y + e, x + wide - e, y + tall - e


def signs(c, x, y, rows, cw=0.075, ch=0.15, color="ink", width=1.1):
    """The rows of the yeast cell of the program, sign by sign, drawn with strokes: x is the left edge of the first
    place, y the middle of the first row, cw the width of a place and ch the height of a row."""
    for j, row in enumerate(rows):
        for i, s in enumerate(row):
            p = put(x + (i + 0.5) * cw, y - j * ch, ch)
            if s in "()":
                a = np.radians(np.linspace(-58, 58, 14))
                arc = np.stack([0.62 * np.cos(a) - 0.42, 0.50 * np.sin(a)], axis=1)
                c.path(p(arc if s == ")" else arc * (-1, 1)), color=color, width=width)
            elif s == "-":
                c.path(p([(-0.17, 0.0), (0.17, 0.0)]), color=color, width=width)
            elif s == "=":
                for v in (-0.10, 0.10):
                    c.path(p([(-0.20, v), (0.20, v)]), color=color, width=width)
            elif s == ".":
                c.stipple(p([(0.0, -0.27)]), 0.17 * ch, color=color, layer=MAIN)
            elif s == "'":
                c.path(p([(0.0, 0.38), (0.0, 0.12)]), color=color, width=width)


def printed(c, glass, rows, ch, width=1.0, top=None):
    """The rows of the cell on the glass of a screen, in the middle from left to right."""
    x0, y0, x1, y1 = glass
    cw = 0.52 * ch
    full = 13 * cw
    top = y1 - 0.10 - ch / 2 if top is None else top
    signs(c, (x0 + x1 - full) / 2, top, rows, cw, ch, width=width)


def envelope(c, x, y, wide, tall, k=1.0, opened=False):
    """An envelope from the back; (x, y) is its lower left corner. opened shows the flap up and a letter that looks out."""
    m = x + wide / 2
    if opened:
        c.polygon([(x, y + tall), (x + wide, y + tall), (m, y + 1.55 * tall)], fill=CASE, color="ink", width=1.0 * k)
        c.polygon([(x + 0.12 * wide, y + 0.4 * tall), (x + 0.88 * wide, y + 0.4 * tall), (x + 0.88 * wide, y + 1.42 * tall), (x + 0.12 * wide, y + 1.42 * tall)], fill=PAPER, color="ink", width=0.8 * k)
        for i, v in enumerate((1.26, 1.11, 0.96)):
            c.segment((x + 0.22 * wide, y + v * tall), (x + (0.78, 0.70, 0.50)[i] * wide, y + v * tall), color="accent" if i == 0 else "muted", width=1.3 * k)
        c.polygon([(x, y), (x + wide, y), (x + wide, y + tall), (m, y + 0.42 * tall), (x, y + tall)], fill=GLASS, color="ink", width=1.0 * k)
    else:
        c.polygon([(x, y), (x + wide, y), (x + wide, y + tall), (x, y + tall)], fill=GLASS, color="ink", width=1.0 * k)
        c.path([(x, y + tall), (m, y + 0.42 * tall), (x + wide, y + tall)], color="ink", width=1.0 * k)
    c.segment((x, y), (x + 0.40 * wide, y + 0.53 * tall), color="ink", width=0.6 * k)
    c.segment((x + wide, y), (x + 0.60 * wide, y + 0.53 * tall), color="ink", width=0.6 * k)


def pencil(c, x, y, long, angle=0.0, k=1.0, wide=0.09):
    """A pencil with its tip at (x, y); the angle is the direction from the tip to its end."""
    q = put(x, y, 1.0, angle)
    h = wide / 2
    c.polygon(q([(0, 0), (0.15, h), (0.15, -h)]), fill="white", color="ink", width=0.8 * k)
    c.polygon(q([(0, 0), (0.055, h * 0.37), (0.055, -h * 0.37)]), fill="ink", color="ink", width=0.5 * k)
    c.polygon(q([(0.15, h), (long - 0.09, h), (long - 0.09, -h), (0.15, -h)]), fill=tint("accent", 0.55), color="ink", width=0.8 * k)
    c.segment(q([(0.15, 0.0)])[0], q([(long - 0.09, 0.0)])[0], color="ink", width=0.4 * k)
    c.polygon(q([(long - 0.09, h), (long, h), (long, -h), (long - 0.09, -h)]), fill=CASE, color="ink", width=0.8 * k)


def gear(c, x, y, r, teeth=9, turn=0.0, k=1.0, fill=CASE):
    pts = []
    for i in range(teeth):
        for d, rr in ((-0.30, 0.80), (-0.18, 1.0), (0.18, 1.0), (0.30, 0.80)):
            a = np.radians(turn) + (i + d) * 2 * np.pi / teeth
            pts.append((x + r * rr * np.cos(a), y + r * rr * np.sin(a)))
    c.polygon(pts, fill=fill, color="ink", width=0.7 * k)
    c.circle((x, y), 0.30 * r, fill="white", color="ink", width=0.7 * k)


def compiler(c, x, y, wide, tall, k=1.0, word=True):
    """The machine that translates: a box with two gears behind a window; (x, y) is its lower left corner."""
    c.rounded_rect(x, y, x + wide, y + tall, 0.07, fill=tint("ink", 0.84), color="ink", width=1.1 * k)
    m, v = x + wide / 2, y + tall * (0.64 if word else 0.5)
    r = 0.24 * tall
    gear(c, m - 0.80 * r, v + 0.12 * r, r, k=k)
    gear(c, m + 0.98 * r, v - 0.18 * r, 0.80 * r, teeth=7, turn=30, k=k, fill="white")
    if word:
        say(c, m, y + 0.17 * tall, "compiler")


def program(c, x, y, wide, tall, k=1.0):
    """A file for the machine: a dark block with short white marks that no person reads."""
    c.rounded_rect(x, y, x + wide, y + tall, 0.04, fill=DARK, color="ink", width=1.0 * k)
    rs = sh.rng("machine", 1)
    n, m = 9, 7
    for j in range(m):
        for i in range(n):
            u, v = x + wide * (0.12 + 0.76 * i / (n - 1)), y + tall * (0.86 - 0.72 * j / (m - 1))
            if rs.uniform() < 0.5:
                c.segment((u, v - 0.026), (u, v + 0.026), color="white", width=0.9 * k)
            else:
                c.path([(u + 0.014 * np.cos(a), v + 0.026 * np.sin(a)) for a in np.linspace(0, 2 * np.pi, 13)], color="white", width=0.7 * k, closed=True)


def helix(c, x, y, long, r, angle=0.0, turns=2.5, k=1.0):
    """A right-handed double helix with its axis through (x, y): the strands with their far parts below the pairs."""
    q = put(x, y, 1.0, angle)
    z = np.linspace(0, 1, int(48 * turns))
    v = long * (z - 0.5)
    for i in np.arange(0.03, 1.0, 1 / (turns * 9)):
        a = i * turns * 2 * np.pi
        c.path(q([(r * np.cos(a), long * (i - 0.5)), (r * np.cos(a + 2.5), long * (i - 0.5))]), color=tint("dna", 0.45), width=1.2 * k)
    for front in (False, True):
        for ph, col in ((0.0, "dna"), (2.5, tint("dna", 0.35))):
            a = z * turns * 2 * np.pi + ph
            keep = (np.sin(a) < 0) if front else (np.sin(a) >= -0.02)
            run = []
            for i in range(len(z)):
                if keep[i]:
                    run.append((r * np.cos(a[i]), v[i]))
                if (not keep[i] or i == len(z) - 1) and run:
                    if len(run) > 1:
                        if front:
                            c.path(q(run), color="white", width=4.6 * k)
                        c.path(q(run), color=col, width=2.6 * k)
                    run = []


def ribosome(c, x, y, s, k=1.0):
    """A ribosome on its messenger RNA with the growing chain; s is the width of the large part."""
    q = put(x, y, s)
    c.path(q([(t, -0.16 + 0.02 * np.sin(9 * t)) for t in np.linspace(-0.85, 0.85, 50)]), color="rna", width=1.6 * k)
    small = sh.blob(0.44, 0.17, 0.05, sh.rng("small part", 3)) + (0, -0.27)
    large = sh.blob(0.50, 0.36, 0.05, sh.rng("large part", 5), power=2.3) + (0, 0.18)
    c.polygon(q(small), fill=tint("rna", 0.45), color="ink", width=0.8 * k)
    c.polygon(q(large), fill=tint("rna", 0.68), color="ink", width=0.8 * k)
    chain = sh.resample(sh.spline([(0.02, 0.10), (0.03, 0.40), (0.0, 0.62), (0.16, 0.76), (0.36, 0.70), (0.52, 0.84), (0.70, 0.78)], 10), step=0.098)
    for p in q(chain):
        c.circle(p, 0.048 * s, n=20, fill=tint("protein", 0.35), color="ink", width=0.5 * k)
