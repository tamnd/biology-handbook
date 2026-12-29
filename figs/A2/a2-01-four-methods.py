"""A2, Chapter 1, fig:a2-01-four-methods (Section 6). One slice of the belly as X-ray, CT, MRI and ultrasound show it. A scheme: the shades follow from what each method measures, and no picture of a patient is copied."""

import numpy as np

from _a2_01 import head, part_above, say, sheet, w
from _a2_body import TONE, Body, outlines
from bhb.figlib import figure, tint

W, H = w(1), 3.6
COLON = ("cut-belly/transverse-colon", "cut-belly/ascending-colon", "cut-belly/descending-colon")
SOFT = ("cut-belly/liver", "cut-belly/duodenum", "cut-belly/pancreas", "cut-belly/kidney-right", "cut-belly/kidney-left", "cut-belly/aorta", "cut-belly/inferior-vena-cava")
BONE = ("cut-belly/vertebra", "cut-belly/ribs")
GAS = 74                       # mm: the gas in the bowel lies in front, because the person lies on the back


def grey(k):
    """k = 0 is black, k = 1 is white."""
    return tint("ink", k)


def gas(b, fill):
    for shape in outlines("cut-belly/transverse-colon", "cut"):
        ring = part_above(shape[0], GAS)
        if len(ring) > 2:
            b.c.shapes([np.array([b.p(*p) for p in ring])], fill=fill, color=None, spline=False)


def inside(rings, u, v):
    """Which of the points (u, v) lie inside the outline."""
    hit = np.zeros(np.shape(u), bool)
    for ring in rings:
        for (x0, y0), (x1, y1) in zip(ring, np.roll(ring, -1, axis=0), strict=True):
            if y0 != y1:
                hit ^= ((y0 > v) != (y1 > v)) & (u < x0 + (v - y0) / (y1 - y0) * (x1 - x0))
    return hit


def attenuation(u, v):
    """What the tissue takes from the beam, in 1/cm at 60 keV: fat 0.19, soft tissue 0.21, bone 0.35 (a mixture of hard bone and marrow), gas and air 0."""
    out = np.zeros(np.shape(u))
    for names, value in ((("cut-belly/body",), 0.19), (("cut-belly/muscle",) + SOFT + COLON, 0.21), (BONE, 0.35)):
        for name in names:
            for shape in outlines(name, "cut"):
                out[inside(shape, u, v)] = value
    for shape in outlines("cut-belly/transverse-colon", "cut"):
        out[inside(shape, u, v) & (v > GAS)] = 0.0
    return out


def xray(c, x, y):
    b = Body(c, view="cut", at=(x, y + 0.755), s=1.27 / 292, about=(0, 26))
    b.draw("cut-belly/body", fill=TONE["skin"], width=0.8)
    b.draw("cut-belly/muscle", fill=TONE["meat"], color=None)
    b.draw(*COLON, *SOFT, fill=TONE["gut"], width=0.3)
    b.draw(*BONE, fill=TONE["bone"], width=0.5)
    gas(b, "white")
    for u in range(-140, 141, 35):
        c.path([(b.p(u, 0)[0], y + 1.34), (b.p(u, 0)[0], y + 0.23)], color="accent", width=0.7, arrow="->")
    us = np.arange(-166, 166.1, 4.0)
    p, q = np.meshgrid(us, np.arange(-90, 140, 1.5))
    through = attenuation(p, q).sum(0) * 0.15
    for u, t in zip(us, through, strict=True):
        c.shapes([np.array([b.p(u - 2, 0), b.p(u + 2.8, 0), b.p(u + 2.8, 0), b.p(u - 2, 0)]) * [1, 0] + [[0, y], [0, y], [0, y + 0.19], [0, y + 0.19]]], fill=grey(min(1.0, (t / 5.6) ** 1.4)), color=None, spline=False)
    c.path([(b.p(-168, 0)[0], y), (b.p(168.2, 0)[0], y), (b.p(168.2, 0)[0], y + 0.19), (b.p(-168, 0)[0], y + 0.19)], closed=True, width=0.7)


def dark(c, x, y):
    sheet(c, x - 1.02, y, x + 1.02, y + 1.32, fill="ink", color=None)
    return Body(c, view="cut", at=(x, y + 0.66), s=1.62 / 292, about=(0, 26))


def ct(c, x, y):
    b = dark(c, x, y)
    b.draw("cut-belly/body", fill=grey(0.30), color=None)
    b.draw("cut-belly/muscle", fill=grey(0.55), color=None)
    b.draw(*COLON, *SOFT, fill=grey(0.60), color="ink", width=0.3)
    gas(b, "ink")
    b.draw(*BONE, fill="white", color=None)


def mri(c, x, y):
    b = dark(c, x, y)
    b.draw("cut-belly/body", fill=grey(0.95), color=None)
    b.draw("cut-belly/muscle", fill=grey(0.30), color=None)
    b.draw(*COLON, *SOFT, fill=grey(0.48), color="ink", width=0.3)
    gas(b, "ink")
    b.draw("cut-belly/ribs", fill="ink", color=None)
    b.draw("cut-belly/vertebra", fill=grey(0.68), color="ink", width=2.0)


def sound(c, x, y):
    """Beams go out from the right side of the body. An echo comes from each border, all sound comes back from gas, and nearly all from bone."""
    b = dark(c, x, y)
    b.draw("cut-belly/body", fill=None, color=grey(0.45), width=0.8)
    start = np.array([-150.0, 14.0])
    far, step = 165.0, 0.5
    parts = [("cut-belly/liver", 0), ("cut-belly/ascending-colon", 1), ("cut-belly/transverse-colon", 1), ("cut-belly/kidney-right", 0), ("cut-belly/duodenum", 0), ("cut-belly/pancreas", 0), ("cut-belly/inferior-vena-cava", 0), ("cut-belly/aorta", 0), ("cut-belly/vertebra", 1), ("cut-belly/muscle", 0)]
    angles = np.radians(np.arange(-33, 33.1, 0.75))
    r = np.arange(6, far, step)
    fan = [start + 6 * np.array([np.cos(a), np.sin(a)]) for a in angles] + [start + far * np.array([np.cos(a), np.sin(a)]) for a in angles[::-1]]
    c.shapes([np.array([b.p(*p) for p in fan])], fill=tint("ink", 0.12), color=grey(0.55), width=0.6, spline=False)
    ends, echoes = {}, {}
    for k, a in enumerate(angles):
        u, v = start[0] + r * np.cos(a), start[1] + r * np.sin(a)
        stop = len(r)
        hits = []
        for name, hard in parts:
            for n, shape in enumerate(outlines(name, "cut")):
                now = inside(shape, u, v)
                for i in np.flatnonzero(now[1:] != now[:-1]):
                    hits.append((i, name, n, bool(now[i + 1]), hard))
                    if hard and now[i + 1]:
                        stop = min(stop, i)
        ends[k] = stop
        for i, name, n, into, hard in hits:
            if i <= stop:
                echoes.setdefault((name, n, into, hard), []).append((k, i))
    grain = np.random.default_rng(3)
    dots = [[], [], []]
    for k in range(len(angles)):
        for i in range(0, ends[k], 5):
            j, a = i + grain.uniform(0, 5), angles[k] + np.radians(grain.uniform(-0.37, 0.37))
            rr = 6 + step * j
            dots[grain.integers(3)].append(b.p(start[0] + rr * np.cos(a), start[1] + rr * np.sin(a)))
    for shade, pts in zip((0.30, 0.42, 0.55), dots, strict=True):
        c.stipple(np.array(pts), 0.009, color=grey(shade))
    for (_name, _n, into, hard), pts in echoes.items():
        run = []
        for k, i in [*pts, (10 ** 6, 0)]:
            if run and (k - run[-1][0] > 1 or abs(i - run[-1][1]) > 14):
                if len(run) > 1:
                    line = [b.p(start[0] + (6 + step * i2) * np.cos(angles[k2]), start[1] + (6 + step * i2) * np.sin(angles[k2])) for k2, i2 in run]
                    c.path(line, color="white", width=2.4 if hard else 1.1)
                run = []
            if not run or k != run[-1][0]:
                run.append((k, i))
    c.shapes([np.array([b.p(u, v) for u, v in ((-170, -6), (-149, -6), (-149, 34), (-170, 34))])], fill="white", color=None, spline=False)


@figure("a2-01-four-methods", size=(W, H), aspect="equal", alt="The same slice of the belly four times. X-ray: beams from the front go through the slice, and a strip below shows one row of shadows with light bone and dark gas. CT: the slice with white bone, grey organs, darker fat and black gas. MRI: the slice with bright fat, grey organs and dark hard bone. Ultrasound: a fan from the right side shows bright borders, and it is dark behind gas and bone.")
def methods(c):
    c.view(0, W, 0, H)
    cells = (("X-ray", "shadows on a film", xray, 1.32, 1.86), ("CT", "the shadow of each point", ct, 3.97, 1.86), ("MRI", "signals of hydrogen", mri, 1.32, 0.06), ("ultrasound", "echoes from borders", sound, 3.97, 0.06))
    for name, what, body, x, y in cells:
        head(c, x - 1.02, y + 1.62, name, pos="right")
        say(c, x - 1.02, y + 1.44, what, pos="right")
        body(c, x, y)
