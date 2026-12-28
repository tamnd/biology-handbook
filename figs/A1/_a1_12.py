"""Helpers shared by the figures of A1, Chapter 12, "Starfish and acorn worms".

Every canvas of the chapter is drawn in inches. Rows of tube feet and the growing star are in the accent; bodies are in
light tints. The two cuts through grown bodies use the layer colours of the volume and no accent."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "A1"

LINE = 0.165                       # the distance of two lines of a label, in inches
SKIN = tint("membrane", 0.72)      # the grown echinoderm
CLEAR = tint("water", 0.86)        # a larva
GUT = tint("muted", 0.55)
STAR = tint("accent", 0.35)        # the growing star
WORM = tint("membrane", 0.55)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), "\\strut " + words, pos=pos, color=color, **kw)


def lines(c, x, y, words, **kw):
    """The lines of a label under each other, the first at the height y."""
    for k, one in enumerate(words):
        c.text((x, y - LINE * k), "\\strut " + one, **kw)


def lead(c, *pts, width=0.6):
    """A thin line from a label to its thing."""
    c.path(list(pts), color="ink", width=width)


def oval(x, y, a, b=0.0, n=48):
    return sh.blob(a, b or a, rough=0, n=n) + np.array([x, y])


def at(pts, x, y, s=1.0, angle=0.0, mirror=False):
    return sh.place(np.asarray(pts, float), (x, y), angle, s, mirror)


def polar(x, y, r, deg):
    return np.array([x + r * math.cos(math.radians(deg)), y + r * math.sin(math.radians(deg))])


ARMS = (90, 162, 234, 306, 18)


# ------------------------------------------------------------------------------------------------ grown animals
def star(arm=1.0, waist=0.36, half=0.11, turn=90.0, n=5):
    """The outline of a starfish with the arm length 1. half is the half width of an arm near its tip."""
    pts = []
    for k in range(n):
        a = turn + 360 / n * k
        u, v = polar(0, 0, 1, a), polar(0, 0, 1, a + 90)
        for d, m in ((0.62, -1.55), (0.9, -1.0), (1.0, 0.0), (0.9, 1.0), (0.62, 1.55)):
            pts.append(u * arm * d + v * half * m * (arm if d < 1 else 0))
        pts.append(polar(0, 0, waist * arm, a + 180 / n))
    return np.array(pts)


def starfish(c, x, y, r, fill=SKIN, width=0.8, grooves=True, feet="accent", turn=90.0, mouth=True, **kw):
    c.spline(star(turn=turn, **kw) * r + np.array([x, y]), closed=True, fill=fill, color="ink", width=width)
    if grooves:
        for a in ARMS:
            c.segment(polar(x, y, 0.13 * r, a + turn - 90), polar(x, y, 0.88 * r, a + turn - 90), color=feet, width=1.6)
    if mouth:
        c.circle((x, y), 0.075 * r, fill="white", color="ink", width=0.8, n=24)


def urchin(c, x, y, r, spines=26, rows=True, mouth=True):
    """A sea urchin from the side: a flat ball with spines, and rows of feet from the mouth to the top."""
    body = oval(x, y, r, 0.8 * r)
    for k in range(spines):
        a = 360 * k / spines + 4
        if 238 < a < 302:
            continue
        p = np.array([x + r * math.cos(math.radians(a)), y + 0.8 * r * math.sin(math.radians(a))])
        c.segment(p, polar(*p, 0.34 * r, a), color="ink", width=0.9)
    c.polygon(body, fill=SKIN, color="ink", width=0.8)
    if rows:
        for f in (-0.62, 0.0, 0.62):
            t = np.linspace(-80, 82, 24)
            p = np.stack([x + f * r * np.cos(np.radians(t)), y + 0.8 * r * np.sin(np.radians(t))], axis=1)
            c.path(p, color="accent", width=1.6)
    if mouth:
        c.polygon(oval(x, y - 0.8 * r, 0.15 * r, 0.075 * r), fill="white", color="ink", width=0.8)


def arm_line(x, y, pts, s):
    return sh.spline(np.array(pts, float) * s + np.array([x, y]), n=8)


def brittle(c, x, y, s, row=True):
    """A brittle star from above: a small disc and five long thin arms."""
    for k, a in enumerate(ARMS):
        u, v = polar(0, 0, 1, a), polar(0, 0, 1, a + 90)
        m = (1, -1, 1, -1, 1)[k]
        p = sh.spline(np.array([u * 0.12, u * 0.42 + v * 0.07 * m, u * 0.72 - v * 0.09 * m, u * 1.0 + v * 0.06 * m]) * s + np.array([x, y]), n=10)
        c.polygon(sh.tube(p, np.linspace(0.085, 0.03, len(p)) * s), fill=SKIN, color="ink", width=0.7)
        if row:
            c.path(p[2:-2], color="accent", width=1.0)
    c.circle((x, y), 0.17 * s, fill=SKIN, color="ink", width=0.8, n=40)
    c.circle((x, y), 0.07 * s, fill="white", color="ink", width=0.8, n=24)


def cucumber(c, x, y, s, rows=True):
    """A sea cucumber of the length s on its side with the mouth at the right."""
    for a in (-52, -26, 0, 26, 52):
        p, q = polar(x + 0.36 * s, y, 0.0, a), polar(x + 0.36 * s, y, 0.18 * s, a)
        c.segment(p, q, color="ink", width=1.2)
        for d in (-28, 28):
            c.segment(q, polar(*q, 0.05 * s, a + d), color="ink", width=0.9)
    c.polygon(at(sh.capsule(0.90, 0.34), x - 0.05 * s, y, s), fill=SKIN, color="ink", width=0.8)
    if rows:
        for v in (-0.1, 0.0, 0.1):
            t = np.linspace(-0.40, 0.34, 20)
            c.path(np.stack([x + t * s, y + s * v * (1 - (np.abs(t) / 0.52) ** 4)], axis=1), color="accent", width=1.5)
    c.polygon(oval(x + 0.395 * s, y, 0.022 * s, 0.05 * s), fill="white", color="ink", width=0.8)


def feather(c, x, y, s, row=True):
    """A feather star from the side: a cup with claws below and ten feathered arms above."""
    for m in (1, -1):
        for u in (0.02, 0.06, 0.1):
            c.spline([(x + m * u * s, y - 0.03 * s), (x + m * (u + 0.05) * s, y - 0.12 * s), (x + m * (u + 0.03) * s, y - 0.2 * s)], color="ink", width=0.9)
    for m in (1, -1):
        for u, v in ((0.05, 0.8), (0.2, 0.78), (0.36, 0.71), (0.51, 0.58), (0.62, 0.4)):
            p = sh.spline(np.array([(0.02 + 0.06 * u, 0.02), (0.55 * u, 0.42 * v + 0.06), (u, v)]) * np.array([m * s, s]) + np.array([x, y]), n=10)
            c.path(p, color="accent" if row else "ink", width=1.3)
            nr = sh.normals(p)
            for k in range(5, len(p) - 1, 2):
                for g in (1, -1):
                    d = p[k] - p[k - 1]
                    d = d / np.hypot(*d)
                    c.segment(p[k], p[k] + (nr[k] * g * 0.05 + d * 0.035) * s, color="ink", width=0.45)
    c.polygon(oval(x, y, 0.11 * s, 0.07 * s), fill=SKIN, color="ink", width=0.8)
    c.polygon(oval(x, y + 0.055 * s, 0.04 * s, 0.022 * s), fill="white", color="ink", width=0.8)


def acorn_worm(c, x, y, s, slits=True, fill=WORM, width=0.8, wave=0.05):
    """An acorn worm of the length s with its middle at (x, y) and the proboscis at the left."""
    t = np.linspace(0, 1, 60)
    p = np.stack([-0.2 + 0.7 * t, wave * np.sin(2 * np.pi * t * 1.15)], axis=1)
    c.polygon(at(sh.tube(p, np.linspace(0.105, 0.06, 60)), x, y, s), fill=fill, color="ink", width=width)
    if slits:
        for k in range(6):
            c.segment(at([(-0.165 + 0.022 * k, 0.045)], x, y, s)[0], at([(-0.158 + 0.022 * k, 0.012)], x, y, s)[0], color="ink", width=0.9)
    c.polygon(at(sh.blob(0.135, 0.052, 0, n=40), x - 0.345 * s, y - 0.002 * s, s), fill=fill, color="ink", width=width)
    c.polygon(at(sh.blob(0.032, 0.066, 0, n=40, power=3), x - 0.21 * s, y, s), fill=fill, color="ink", width=width)


# ------------------------------------------------------------------------------------------------ larvae
def bipinnaria(arm=0.35):
    """The outline of a starfish larva in units of its half height, with its front at the top; arm sets how far the arms reach."""
    half = [(0.0, 1.0), (0.17, 0.95), (0.25, 0.78), (0.27, 0.62), (0.30 + 0.62 * arm, 0.62 + 0.25 * arm), (0.30, 0.42), (0.25, 0.27), (0.30, 0.13),
            (0.34 + 0.85 * arm, 0.10 - 0.05 * arm), (0.37, -0.10), (0.38, -0.28), (0.40 + 0.85 * arm, -0.36 - 0.35 * arm), (0.37, -0.52),
            (0.33, -0.66), (0.28 + 0.5 * arm, -0.74 - 0.55 * arm), (0.19, -0.84), (0.0, -0.9)]
    r = np.array(half)
    left = r[1:-1][::-1] * np.array([-1, 1])
    return np.vstack([r, left])


def larva(c, x, y, s, arm=0.35, band=True, fill=CLEAR, gut=True, width=0.7, wide=1.0):
    out = bipinnaria(arm) * np.array([wide, 1])
    c.spline(at(out, x, y, s), closed=True, fill=fill, color="ink", width=width)
    if band:
        c.spline(at(out * np.array([0.8, 0.88]), x, y, s), closed=True, color="ink", width=0.5, dash="densely dotted")
    if gut:
        gut_of(c, x, y, s)


def gut_of(c, x, y, s, fill=GUT):
    """Mouth, gullet, stomach and hind gut in the middle of a larva."""
    c.polygon(at(sh.tube(np.array([(0, 0.34), (0, 0.24), (0, 0.1), (0, 0.0)]), np.array([0.16, 0.1, 0.09, 0.12])), x, y, s), fill=fill, color="ink", width=0.5)
    c.polygon(at(sh.tube(np.array([(0, -0.3), (0, -0.45), (0, -0.6)]), np.array([0.14, 0.09, 0.07])), x, y, s), fill=fill, color="ink", width=0.5)
    c.polygon(at(sh.blob(0.15, 0.2, 0), x, y - 0.17 * s, s), fill=fill, color="ink", width=0.6)


def pluteus(c, x, y, s, fill=CLEAR, width=0.8, rods=True):
    """The larva of a sea urchin with four long arms, which point up; s is its height."""
    half = [(0.0, -0.5), (0.10, -0.38), (0.22, -0.1), (0.36, 0.2), (0.44, 0.48), (0.37, 0.5), (0.24, 0.24), (0.165, 0.14), (0.155, 0.3), (0.14, 0.42), (0.085, 0.42), (0.07, 0.25), (0.0, 0.1)]
    r = np.array(half)
    out = np.vstack([r, r[1:-1][::-1] * np.array([-1, 1])])
    c.spline(at(out, x, y, s), closed=True, fill=fill, color="ink", width=width)
    if rods:
        for m in (1, -1):
            c.path(at([(m * 0.02, -0.42), (m * 0.19, -0.02), (m * 0.39, 0.44)], x, y, s), color="ink", width=0.7)
            c.path(at([(m * 0.11, 0.0), (m * 0.112, 0.38)], x, y, s), color="ink", width=0.7)
    c.polygon(at(sh.blob(0.075, 0.11, 0), x, y - 0.1 * s, s), fill=GUT, color="ink", width=0.5)
    c.polygon(at(sh.blob(0.04, 0.05, 0), x, y + 0.05 * s, s), fill=GUT, color="ink", width=0.5)


# ------------------------------------------------------------------------------------------------ a tube foot
def foot(c, top, tip, bulb, wide=0.13, disc=0.13, fill=tint("water", 0.55)):
    """A foot from the point top (in the body wall) to the point tip on the ground, with a bladder of the radius bulb above it."""
    (x0, y0), (x1, y1) = top, tip
    c.polygon(sh.tube(np.array([(x0, y0 + 0.16), (x0, y0)]), np.array([0.07, 0.07])), fill=fill, color="ink", width=0.7)
    p = sh.spline(np.array([(x0, y0), (x0 + 0.42 * (x1 - x0), y0 + 0.5 * (y1 - y0)), (x1, y1 + 0.075)]), n=10)
    c.polygon(sh.tube(p, np.full(len(p), wide)), fill=fill, color="ink", width=0.8)
    c.polygon(oval(x1, y1 + 0.035, disc, 0.035), fill=fill, color="ink", width=0.8)
    a, b = bulb
    c.polygon(oval(x0, y0 + 0.13 + b, a, b), fill=fill, color="ink", width=0.8)
