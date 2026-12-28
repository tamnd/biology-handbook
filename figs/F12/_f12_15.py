"""Helpers shared by the figures of F12, Chapter 15, "It runs in the family". One unit of a drawing is one inch on the page.

`bust` draws a head from the front with its shoulders; the head is about one unit tall and `put` moves and scales it.
"""

import random

import numpy as np

from _f12_11 import DARK, FAINT, GREY, PALE, RED, SHADE, SOFT, closed, face, head, limb, line, oval, put, say, w
from bhb.figlib.bio import shape as sh

__all__ = ["DARK", "FAINT", "GREY", "PALE", "RED", "SHADE", "SOFT", "bust", "card", "closed", "envelope", "face", "families", "frame", "head", "house", "limb", "line", "oval", "put",
           "say", "table_icon", "w"]


def families(seed=1):
    """16 families of 4 children. Each parent holds one wet and one dry card and gives one of the two by lot. True: the child has two dry cards."""
    r = random.Random(seed)
    return [[(r.randrange(2), r.randrange(2)) == (1, 1) for _ in range(4)] for _ in range(16)]


_n = [sum(f) for f in families()]
assert _n == [2, 1, 0, 0, 0, 1, 1, 2, 1, 2, 0, 2, 1, 0, 0, 3] and sum(_n) == 16
assert [_n.count(k) for k in range(5)] == [6, 5, 4, 1, 0]


def arc(a, b, t0, t1, n=30, x=0.0, y=0.0):
    t = np.radians(np.linspace(t0, t1, n))
    return np.stack([x + a * np.cos(t), y + b * np.sin(t)], axis=1)


def cap(low=0.10, fringe=0.31):
    """The hair on the top of a head, from ear to ear, with its hair line."""
    line_ = sh.spline([(-0.335, low), (-0.28, 0.22), (-0.10, fringe), (0.10, fringe + 0.02), (0.27, 0.23), (0.335, low)], 8)
    return np.vstack([arc(0.395, 0.52, 12, 168), line_])


def bust(c, x, y, s, hair="short", hue="ink", shirt="white", mouth=0.0, brow=1.4, k=1.0, beard=False, glasses=False, lines=False, eyes="open", box=None):
    """A person from the front. mouth: 0 a small smile, 1 an open laugh. hue: the hair. box: the edges that cut the shoulders."""
    q = put(x, y, s)
    # hair that hangs behind the head
    if hair in ("long", "plaits"):
        back = [(-0.40, 0.15), (-0.43, -0.10), (-0.42, -0.42), (-0.30, -0.50), (0.0, -0.46), (0.30, -0.50), (0.42, -0.42), (0.43, -0.10), (0.40, 0.15), (0.22, 0.46), (0.0, 0.52), (-0.22, 0.46)]
        if hair == "long":
            c.polygon(q(closed(*back)), fill=hue, color="ink", width=0.8 * k)
    if hair == "bun":
        c.polygon(q(oval(0.0, 0.60, 0.17, 0.14)), fill=hue, color="ink", width=0.8 * k)
    if hair == "curls":
        for t in np.linspace(-8, 188, 11):
            a = np.radians(t)
            c.circle(tuple(q([(0.36 * np.cos(a), 0.12 + 0.38 * np.sin(a))])[0]), 0.135 * s, fill=hue, color="ink", width=0.7 * k)
    # shoulders and neck
    low = -0.95 if box is None else -1.60
    body = q(sh.spline([(-0.62, -0.95), (-0.58, -0.70), (-0.38, -0.60), (-0.15, -0.54), (0.15, -0.54), (0.38, -0.60), (0.58, -0.70), (0.62, -0.95)], 8))
    if box is not None:  # the edge of a photograph cuts the shoulders
        body = np.clip(np.vstack([body, q([(0.62, low), (-0.62, low)])]), (box[0], box[1]), (box[2], box[3]))
    c.polygon(body, fill=shirt, color="ink", width=1.0 * k)
    c.polygon(q([(-0.13, -0.36), (-0.14, -0.55), (0.0, -0.66), (0.14, -0.55), (0.13, -0.36)]), fill="white", color="ink", width=0.8 * k)
    for m in (-1, 1):
        c.polygon(q(oval(0.355 * m, -0.02, 0.055, 0.085, n=20)), fill="white", color="ink", width=0.8 * k)
    c.polygon(q(closed((0.0, -0.46), (0.17, -0.41), (0.29, -0.25), (0.345, 0.0), (0.335, 0.22), (0.21, 0.42), (0.0, 0.48), (-0.21, 0.42), (-0.335, 0.22), (-0.345, 0.0), (-0.29, -0.25),
                       (-0.17, -0.41))), fill="white", color="ink", width=1.0 * k)
    if hair == "bald":
        for m in (-1, 1):
            c.polygon(q(closed((0.33 * m, 0.24), (0.40 * m, 0.17), (0.41 * m, 0.03), (0.35 * m, 0.02), n=6)), fill=hue, color="ink", width=0.7 * k)
    elif hair == "baby":
        line(c, *q([(-0.03, 0.47), (0.06, 0.40), (0.02, 0.33), (-0.05, 0.37)]), width=1.1 * k)
    elif hair == "curls":
        c.polygon(q(cap(0.16, 0.27)), fill=hue, color=None)
    else:
        c.polygon(q(cap()), fill=hue, color="ink", width=0.8 * k)
    if hair == "plaits":
        for m in (-1, 1):
            for i in range(4):
                c.polygon(q(oval(0.41 * m, -0.12 - 0.155 * i, 0.085, 0.095, n=20)), fill=hue, color="ink", width=0.7 * k)
            c.polygon(q(oval(0.41 * m, -0.70, 0.05, 0.07, n=16)), fill="white", color="ink", width=0.7 * k)
    # eyes, brows, nose
    for m in (-1, 1):
        if eyes == "shut" or mouth == 1:
            line(c, *q([(0.09 * m, 0.02), (0.145 * m, 0.055), (0.20 * m, 0.02)]), width=1.1 * k)
        else:
            c.polygon(q(oval(0.145 * m, 0.03, 0.030, 0.040, n=16)), fill="ink", color=None)
        if hair != "baby":
            line(c, *q([(0.075 * m, 0.125), (0.15 * m, 0.155), (0.225 * m, 0.115)]), width=brow * k)
    line(c, *q([(0.0, 0.0), (0.035, -0.11), (-0.015, -0.125)]), width=0.8 * k)
    if beard:
        c.polygon(q(closed((-0.30, -0.18), (-0.17, -0.17), (0.0, -0.15), (0.17, -0.17), (0.30, -0.18), (0.24, -0.40), (0.0, -0.53), (-0.24, -0.40), n=6)), fill=hue, color="ink", width=0.7 * k)
        c.polygon(q(oval(0.0, -0.245, 0.10, 0.035, n=20)), fill="white", color=None)
    if mouth == 1:
        c.polygon(q(closed((-0.15, -0.195), (0.0, -0.215), (0.15, -0.195), (0.08, -0.33), (-0.08, -0.33), n=6)), fill=DARK, color="ink", width=0.8 * k)
    else:
        line(c, *q([(-0.12, -0.225), (0.0, -0.27), (0.12, -0.225)]), width=1.1 * k)
    if glasses:
        for m in (-1, 1):
            c.path(q(np.vstack([oval(0.15 * m, 0.02, 0.105, 0.095, n=30), oval(0.15 * m, 0.02, 0.105, 0.095, n=30)[:1]])), color="ink", width=0.9 * k)
        c.segment(tuple(q([(-0.045, 0.03)])[0]), tuple(q([(0.045, 0.03)])[0]), color="ink", width=0.9 * k)
    if lines:
        for m in (-1, 1):
            line(c, *q([(0.17 * m, -0.13), (0.215 * m, -0.20), (0.20 * m, -0.28)]), width=0.7 * k)
            line(c, *q([(0.24 * m, 0.01), (0.29 * m, 0.03)]), width=0.6 * k)


DROP = closed((0.0, 0.62), (0.16, 0.30), (0.34, -0.05), (0.30, -0.36), (0.0, -0.52), (-0.30, -0.36), (-0.34, -0.05), (-0.16, 0.30))


def card(c, x, y, kind, s=1.0, faded=False, angle=0.0):
    """A card, 0.26 wide and 0.37 tall. wet: a drop on red. dry: three flakes on white. The sign tells them apart without colour."""
    q = put(x, y, s, angle)
    out = np.vstack([arc(0.03, 0.03, 0, 90, 6, 0.10, 0.155), arc(0.03, 0.03, 90, 180, 6, -0.10, 0.155), arc(0.03, 0.03, 180, 270, 6, -0.10, -0.155), arc(0.03, 0.03, 270, 360, 6, 0.10, -0.155)])
    edge = "muted" if faded else "ink"
    c.polygon(q(out), fill="white" if (faded or kind == "dry") else RED, color=edge, width=0.8 if faded else 1.1, dash="dashed" if faded else "solid")
    if kind == "wet":
        c.polygon(q(DROP * 0.17), fill="white", color=edge, width=0.8)
    else:
        for u, v, t in ((-0.045, 0.07, 10), (0.05, 0.005, 50), (-0.035, -0.075, -20)):
            c.polygon(q(sh.place(np.array([(-0.045, -0.02), (0.0, -0.035), (0.045, -0.01), (0.02, 0.03), (-0.03, 0.025)]), (u, v), t, 0.95)), fill="white" if faded else SOFT, color=edge, width=0.6)


def frame(c, x0, y0, x1, y1, edge=0.05, fill=SOFT, inner="white", k=1.0):
    c.polygon([(x0 + 0.03, y0 - 0.03), (x1 + 0.03, y0 - 0.03), (x1 + 0.03, y1 - 0.03), (x0 + 0.03, y1 - 0.03)], fill=GREY, color=None)
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color="ink", width=1.1 * k)
    c.polygon([(x0 + edge, y0 + edge), (x1 - edge, y0 + edge), (x1 - edge, y1 - edge), (x0 + edge, y1 - edge)], fill=inner, color="ink", width=0.7 * k)


def house(c, x, y, s, filled=True, k=1.0):
    """A small house with its middle bottom at (x, y), s tall."""
    q = put(x, y, s)
    c.polygon(q([(-0.40, 0.0), (0.40, 0.0), (0.40, 0.55), (-0.40, 0.55)]), fill="white", color="ink", width=1.0 * k)
    c.polygon(q([(-0.52, 0.52), (0.52, 0.52), (0.0, 1.0)]), fill=GREY if filled else "white", color="ink", width=1.0 * k)
    c.polygon(q([(-0.10, 0.0), (0.10, 0.0), (0.10, 0.34), (-0.10, 0.34)]), fill=GREY if filled else "white", color="ink", width=0.8 * k)


def table_icon(c, x, y, s, k=1.0):
    """A table with a pot of soup, its middle bottom at (x, y), about 1.6 wide and one tall for s = 1."""
    q = put(x, y, s)
    for m in (-1, 1):
        c.segment(tuple(q([(0.62 * m, 0.0)])[0]), tuple(q([(0.56 * m, 0.46)])[0]), color="ink", width=1.8 * k)
    c.polygon(q([(-0.80, 0.46), (0.80, 0.46), (0.80, 0.55), (-0.80, 0.55)]), fill=SOFT, color="ink", width=0.9 * k)
    c.polygon(q(closed((-0.26, 0.56), (0.26, 0.56), (0.32, 0.78), (0.29, 0.90), (-0.29, 0.90), (-0.32, 0.78), n=5)), fill=RED, color="ink", width=0.9 * k)
    for u in (-0.55, 0.55):
        c.polygon(q([(u - 0.13, 0.66), (u - 0.07, 0.555), (u + 0.07, 0.555), (u + 0.13, 0.66)]), fill="white", color="ink", width=0.8 * k)
    for u in (-0.10, 0.10):
        line(c, *q([(u, 0.95), (u + 0.04, 1.03), (u - 0.02, 1.10), (u + 0.03, 1.18)]), width=0.8 * k, color="muted")


def envelope(c, x, y, s, k=1.0, stamp=True):
    """An envelope with its middle at (x, y), 1.5 wide and one tall for s = 1."""
    q = put(x, y, s)
    c.polygon(q([(-0.75, -0.5), (0.75, -0.5), (0.75, 0.5), (-0.75, 0.5)]), fill="white", color="ink", width=1.1 * k)
    c.path(q([(-0.75, 0.5), (0.0, -0.05), (0.75, 0.5)]), color="ink", width=1.0 * k)
    if stamp:
        c.polygon(q([(0.42, -0.40), (0.65, -0.40), (0.65, -0.12), (0.42, -0.12)]), fill=RED, color="ink", width=0.7 * k)
