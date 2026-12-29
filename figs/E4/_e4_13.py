"""Shared helpers for the figures of E4, Chapter 13, The Mesozoic world. The drawings are our own and simplified; none is traced.

One unit of a drawing is one inch on the page. Animals are given as lines with widths, in units of their own, and `put`
brings them to the page. Time runs from left (past) to right (present). Parts that were found are drawn full, restored parts light
or dashed. In the wings one colour keeps one meaning: ONE the upper arm bone, TWO the two bones after it, MANY the
bones of the hand, DIGIT the fingers."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "E4"
LINE = 0.165                    # the distance of two lines of one label
GREY = tint("ink", 0.42)
SKIN = tint("membrane", 0.72)
CLEAR = tint("membrane", 0.88)
STONE = tint("muted", 0.78)
BONE = tint("muted", 0.86)
FUR = tint("accent", 0.55)
ONE, TWO, MANY, DIGIT = "series1", "series2", "series3", "series4"
TRIAS, JURA, CRETA = tint("plastid", 0.66), tint("plastid", 0.8), tint("plastid", 0.9)
PERM, CENO = tint("membrane", 0.86), tint("rna", 0.86)


def w(frac):
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    """A label; a list of words gives lines under each other, the first at the height y."""
    for k, one in enumerate([words] if isinstance(words, str) else words):
        c.text((x, y - LINE * k), "\\strut " + one, pos=pos, color=color, **kw)


def lead(c, *pts, width=0.6, color="ink"):
    c.path(list(pts), color=color, width=width)


def box(c, x0, x1, y0, y1, fill, color=None, width=0.6):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width)


def oval(x, y, a, b=0.0, n=40, turn=0.0):
    return sh.place(sh.blob(a, b or a, rough=0, n=n), (x, y), turn, 1.0, False)


def curve(pts, n=10, closed=False):
    return sh.spline(np.array(pts, float), n=n, closed=closed)


def put(pts, x, y, s=1.0, turn=0.0, flip=False):
    """Points of a unit drawing moved to (x, y) on the page."""
    return sh.place(np.asarray(pts, float), (x, y), turn, s, flip)


def limb(pts, wide, n=10):
    """A body part along a smooth line; wide is the width at places spread evenly along the points."""
    p = curve(pts, n)
    return sh.tube(p, np.interp(np.linspace(0, 1, len(p)), np.linspace(0, 1, len(wide)), wide))


def merge(parts, grain):
    return sh.union([np.asarray(p, float) for p in parts], grain=grain)


def fill_of(color):
    return tint(color, 0.45) if str(color).startswith("series") else color


def bone(c, p, q, wide, color, width=0.6, end=1.35):
    """A bone from p to q that is a little thicker at both ends."""
    p, q = np.array(p, float), np.array(q, float)
    k = np.linspace(0, 1, 13)
    c.polygon(sh.tube(p + (q - p) * k[:, None], wide * (1 + (end - 1) * np.abs(2 * k - 1) ** 3)), fill=fill_of(color), color="ink", width=width)


def bar(c, x, y, long, words, below=True):
    """A scale bar with its number."""
    c.segment((x, y), (x + long, y), color="ink", width=1.6)
    for u in (x, x + long):
        c.segment((u, y - 0.035), (u, y + 0.035), color="ink", width=0.9)
    say(c, x + long / 2, y - 0.12 if below else y + 0.12, words)


def person(c, x, y, h, color=GREY):
    """A standing person of height h with the feet at (x, y)."""
    q = lambda pts: put(pts, x, y, h)  # noqa: E731
    parts = [oval(0, 0.925, 0.062, 0.075), limb([(0, 0.88), (0, 0.8)], [0.07, 0.07]), limb([(0, 0.83), (0, 0.65), (0, 0.48)], [0.17, 0.2, 0.17]),
             limb([(-0.05, 0.52), (-0.055, 0.27), (-0.06, 0.0)], [0.1, 0.075, 0.055]), limb([(0.05, 0.52), (0.055, 0.27), (0.06, 0.0)], [0.1, 0.075, 0.055]),
             limb([(-0.09, 0.8), (-0.14, 0.6), (-0.15, 0.42)], [0.06, 0.05, 0.04]), limb([(0.09, 0.8), (0.14, 0.6), (0.15, 0.42)], [0.06, 0.05, 0.04])]
    c.polygon(q(merge(parts, 0.012)), fill=color, color=color, width=0.3)


# ------------------------------------------------------------------------------------------------ animals, facing right
def beast(c, parts, x, y, s, back=(), fill=SKIN, color="ink", width=0.9, grain=0.006, flip=False, dash="solid", eye=None, dark=None):
    """Parts grown together into one outline; `back` are limbs of the far side, drawn first and darker."""
    for p in back:
        c.polygon(put(merge([p], grain), x, y, s, 0, flip), fill=dark or tint("membrane", 0.52), color=color, width=width * 0.8)
    c.polygon(put(merge(parts, grain), x, y, s, 0, flip), fill=fill, color=color, width=width, dash=dash)
    if eye:
        c.circle(put([eye[:2]], x, y, s, 0, flip)[0], eye[2] * s, fill="ink", color=None, n=20)


def sauropod(c, x, y, s, **kw):
    """Giraffatitan in metres: tail tip at (0, 2), feet at height 0, head 13 m up. s is inches for one metre."""
    axis = limb([(0, 1.9), (3.0, 3.1), (6.0, 4.6), (8.6, 5.3), (11.0, 5.9), (12.7, 7.4), (13.8, 9.5), (14.5, 11.4), (15.1, 12.5)],
                [0.12, 0.7, 1.9, 2.9, 2.7, 1.55, 1.05, 0.8, 0.62])
    head = curve([(14.8, 12.7), (15.2, 13.0), (15.6, 12.85), (16.2, 12.5), (16.25, 12.25), (15.6, 12.2), (14.95, 12.2)], closed=True)
    fore = [(10.9, 5.6), (10.72, 3.0), (10.95, 1.5), (10.95, 0.12)]
    hind = [(6.6, 4.8), (7.0, 2.6), (6.75, 1.2), (6.9, 0.12)]
    move = lambda pts, d: [(a + d, b) for a, b in pts]  # noqa: E731
    beast(c, [axis, head, limb(fore, [1.5, 0.85, 0.65, 0.7]), limb(hind, [1.9, 1.05, 0.7, 0.85])], x, y, s,
          back=[limb(move(fore, 0.85), [1.3, 0.75, 0.6, 0.65]), limb(move([(6.6, 3.9)] + hind[1:], -0.95), [1.2, 0.95, 0.65, 0.8])], grain=0.12, eye=(15.45, 12.62, 0.09), **kw)


ICHTHYO = [(0.08, -0.02), (0.22, 0.045), (0.40, 0.1), (0.58, 0.112), (0.72, 0.085), (0.80, 0.055), (0.90, 0.022), (1.0, 0.004), (1.0, -0.012),
           (0.90, -0.022), (0.79, -0.045), (0.70, -0.08), (0.56, -0.105), (0.40, -0.088), (0.22, -0.045), (0.10, -0.05)]


def ichthyosaur(tail=1.0):
    """The outline of an ichthyosaur of length 1, facing right."""
    fin = np.array(curve([(0.13, 0.02), (0.08, 0.07), (0.03, 0.14), (-0.01, 0.16), (0.02, 0.05), (0.03, 0.0), (0.0, -0.08), (-0.04, -0.15), (0.0, -0.14), (0.06, -0.08), (0.13, -0.035)], n=6, closed=True))
    fin[:, 1] *= tail
    return merge([curve(ICHTHYO, closed=True), fin, curve([(0.56, 0.09), (0.49, 0.17), (0.45, 0.175), (0.46, 0.09)]),
                  curve([(0.36, -0.07), (0.28, -0.14), (0.26, -0.125), (0.3, -0.06)]), curve([(0.74, -0.06), (0.67, -0.14), (0.56, -0.2), (0.52, -0.19), (0.55, -0.13), (0.63, -0.08)])], 0.004)


def early_ichthyosaur():
    """The outline of a long, slender ichthyosaur of the Triassic, length 1.04 from tail to snout, facing right: low tail fin, long narrow paddles."""
    body = [(1.0, -0.004), (0.90, 0.012), (0.83, 0.034), (0.78, 0.046), (0.72, 0.05), (0.62, 0.066), (0.50, 0.07), (0.38, 0.056), (0.25, 0.034), (0.12, 0.014), (0.04, -0.008), (-0.04, -0.05),
            (-0.035, -0.066), (0.03, -0.05), (0.10, -0.04), (0.17, -0.032), (0.25, -0.03), (0.36, -0.052), (0.48, -0.074), (0.60, -0.076), (0.70, -0.062), (0.79, -0.044), (0.90, -0.022)]
    return merge([curve(body, closed=True), curve([(0.14, 0.012), (0.10, 0.045), (0.055, 0.075), (0.045, 0.07), (0.055, 0.03), (0.06, -0.005)]), curve([(0.53, 0.06), (0.47, 0.096), (0.445, 0.095), (0.44, 0.055)]),
                  limb([(0.70, -0.05), (0.665, -0.105), (0.60, -0.155), (0.53, -0.18)], [0.034, 0.042, 0.034, 0.008]), limb([(0.35, -0.04), (0.32, -0.085), (0.265, -0.125), (0.21, -0.142)], [0.026, 0.032, 0.026, 0.006])], 0.003)


def hunter(c, x, y, s, **kw):
    """A small early dinosaur on two legs, length 1 from tail to snout, feet at 0."""
    axis = limb([(0.0, 0.3), (0.2, 0.32), (0.42, 0.35), (0.6, 0.37), (0.72, 0.42), (0.8, 0.5), (0.86, 0.53)], [0.008, 0.04, 0.1, 0.13, 0.095, 0.055, 0.05])
    head = curve([(0.82, 0.52), (0.85, 0.57), (0.9, 0.57), (0.99, 0.525), (1.0, 0.5), (0.9, 0.49), (0.83, 0.49)], closed=True)
    leg = [(0.47, 0.34), (0.56, 0.22), (0.47, 0.11), (0.52, 0.02), (0.6, 0.012)]
    far = [(0.47, 0.34), (0.5, 0.2), (0.39, 0.12), (0.38, 0.03), (0.45, 0.012)]
    beast(c, [axis, head, limb(leg, [0.12, 0.075, 0.035, 0.026, 0.02]), limb([(0.7, 0.38), (0.7, 0.28), (0.77, 0.25)], [0.05, 0.026, 0.014])], x, y, s,
          back=[limb(far, [0.1, 0.07, 0.035, 0.026, 0.02])], grain=0.005, eye=(0.89, 0.545, 0.011), **kw)


def shrew(c, x, y, s, fill=FUR, **kw):
    """Morganucodon or a relative: length 1 from rump to snout, tail behind, feet at 0."""
    axis = limb([(0.0, 0.2), (0.12, 0.27), (0.35, 0.33), (0.55, 0.28), (0.72, 0.25), (0.84, 0.22), (0.95, 0.165), (1.0, 0.145)], [0.09, 0.25, 0.3, 0.26, 0.22, 0.17, 0.075, 0.03])
    tail = limb([(0.06, 0.2), (-0.12, 0.12), (-0.35, 0.09), (-0.55, 0.13), (-0.68, 0.11)], [0.09, 0.06, 0.045, 0.03, 0.01])
    legs = [limb([(0.17, 0.2), (0.25, 0.1), (0.16, 0.05), (0.2, 0.014), (0.28, 0.012)], [0.15, 0.08, 0.04, 0.03, 0.02]), limb([(0.6, 0.22), (0.56, 0.1), (0.62, 0.02), (0.69, 0.012)], [0.11, 0.055, 0.035, 0.022])]
    far = [limb([(0.3, 0.2), (0.38, 0.09), (0.31, 0.04), (0.4, 0.012)], [0.12, 0.07, 0.035, 0.02]), limb([(0.68, 0.2), (0.69, 0.1), (0.74, 0.02), (0.81, 0.012)], [0.09, 0.05, 0.032, 0.02])]
    beast(c, [axis, tail, *legs], x, y, s, back=far, dark=tint("accent", 0.35), fill=fill, grain=0.006, eye=(0.86, 0.24, 0.014), **kw)
    c.polygon(put(oval(0.76, 0.315, 0.04, 0.033, turn=20), x, y, s), fill=tint("accent", 0.35), color="ink", width=0.6)
    for d in (0.02, 0.05, -0.01):
        c.path(put([(0.95, 0.155), (0.9, 0.09 + d)], x, y, s), color="ink", width=0.4)


def flier(c, x, y, s, fill=SKIN, width=0.8):
    """A pterosaur in flight from the front and above, span 1."""
    half = [(0.0, 0.05), (0.09, 0.06), (0.17, 0.11), (0.33, 0.075), (0.5, -0.06), (0.32, 0.0), (0.16, -0.03), (0.05, -0.1), (0.0, -0.06)]
    for d in (1, -1):
        c.polygon(put(curve([(d * a, b) for a, b in half[:4]], 8).tolist() + curve([(d * a, b) for a, b in half[3:]], 8).tolist(), x, y, s), fill=fill, color="ink", width=width)
        c.path(put(curve([(d * a, b) for a, b in half[1:5]], 8), x, y, s), color="ink", width=width * 1.6)
    c.polygon(put(oval(0, 0, 0.038, 0.1), x, y, s), fill=fill, color="ink", width=width)
    c.polygon(put([(-0.02, 0.08), (-0.045, 0.14), (-0.02, 0.2), (0.0, 0.19), (0.105, 0.225), (0.022, 0.125), (0.02, 0.08)], x, y, s), fill=fill, color="ink", width=width)
    c.circle(put([(-0.005, 0.165)], x, y, s)[0], 0.009 * s, fill="ink", color=None, n=12)


def feather(c, x, y, s, turn=0.0, front=0.5, fill="white", width=0.7, barbs=11, spread=0.22):
    """A vaned feather of length 1 that points along +x before the turn; front is the share of the width on the upper side."""
    q = lambda pts: put(pts, x, y, s, turn)  # noqa: E731
    up, low = spread * front, spread * (1 - front)
    out = curve([(0.2, 0.0), (0.26, 0.7 * up), (0.5, up), (0.8, 0.9 * up), (0.97, 0.25 * up), (1.0, -0.1 * low), (0.93, -0.6 * low), (0.75, -low), (0.45, -0.95 * low), (0.25, -0.6 * low)], closed=True)
    c.polygon(q(out), fill=fill, color="ink", width=width)
    for k in np.linspace(0.27, 0.86, barbs):
        for side, wide, slope in ((1, up, 0.09), (-1, low, 0.09)):
            edge = np.array([p for p in out if side * p[1] > 0.02 * wide])
            edge = edge[np.argsort(edge[:, 0])]
            far = np.interp(k + slope, edge[:, 0], np.abs(edge[:, 1])) * 0.93
            c.path(q([(k, 0), (k + slope, side * far)]), color="ink", width=width * 0.5)
    c.path(q([(0.0, 0), (0.6, 0.0), (0.97, -0.05 * low)]), color="ink", width=width * 2.0)


def rings(c, x, y, r0, r1, n, width=0.5):
    """A root from the end: dentine in the middle, then n pairs of rings, light and dark."""
    wave = lambda r: np.array([(x + r * (1.0 + 0.035 * math.cos(2 * t + 0.5)) * math.cos(t), y + r * (0.94 + 0.03 * math.sin(3 * t)) * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 90)[:-1]])  # noqa: E731
    step = (r1 - r0) / n
    for k in range(n, 0, -1):
        c.polygon(wave(r0 + k * step), fill=tint("accent", 0.25), color=None)
        c.polygon(wave(r0 + (k - 0.3) * step), fill=tint("accent", 0.86), color=None)
    c.polygon(wave(r1), fill=None, color="ink", width=0.8)
    c.polygon(wave(r0), fill="white", color="ink", width=width)
    c.polygon(oval(x, y, 0.16 * r1, 0.13 * r1), fill=STONE, color="ink", width=width)


def flower(c, x, y, s, color="accent"):
    """A small flower on a stalk; the stalk is s long."""
    c.spline([(x, y), (x + 0.05 * s, y + 0.5 * s), (x, y + s)], color="ink", width=1.4)
    c.polygon(put(curve([(0, 0), (0.18, 0.12), (0.42, 0.1), (0.24, -0.02)], closed=True), x + 0.04 * s, y + 0.4 * s, s, 15), fill=SKIN, color="ink", width=0.6)
    for k in range(5):
        c.polygon(put(oval(0.2, 0, 0.17, 0.1), x, y + s, s, 90 + 72 * k), fill=tint(color, 0.6), color="ink", width=0.6)
    c.circle((x, y + s), 0.085 * s, fill="white", color="ink", width=0.6, n=24)


# ------------------------------------------------------------------------------------------------ time
def when(x0, x1, old, young):
    """The place of an age in million years on a line from x0 (old) to x1 (young)."""
    return lambda t: x0 + (old - t) / (old - young) * (x1 - x0)


def periods(c, at, y0, y1, names, name_y):
    """Shaded periods; names is a list of (words, start, end, colour)."""
    for words, a, b, fill in names:
        box(c, at(a), at(b), y0, y1, fill)
        if words:
            say(c, (at(a) + at(b)) / 2, name_y, words)


def ticks(c, at, y, ages, words="million years ago", words_y=None):
    c.segment((at(ages[0]), y), (at(ages[-1]), y), color="ink", width=0.9)
    for t in ages:
        c.segment((at(t), y), (at(t), y - 0.05), color="ink", width=0.9)
        say(c, at(t), y - 0.15, str(t))
    say(c, (at(ages[0]) + at(ages[-1])) / 2, words_y if words_y is not None else y - 0.34, words)
