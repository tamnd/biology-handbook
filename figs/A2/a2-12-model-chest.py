"""A2, Chapter 12, fig:a2-12-model-chest. A chest from the shared outlines of the body, and the model from a bottle and two balloons."""

import numpy as np

from _a2_12 import FAINT, LUNG, MUSCLE, closed, inch, lead, say, w
from _a2_body import TONE, Body, outlines
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

ALT = ("Panel a: the outline of a trunk from the front with the windpipe, two lungs and, under them, the dome of the diaphragm. A dashed line shows the dome lower down, after a breath in. "
       "Panel b: a bottle without a bottom. A balloon hangs in its neck, and a rubber sheet closes the bottom. A hand pulls the sheet down, and an arrow shows air that goes in through the neck.")
W, H = w(1), 3.05
S = 0.0045                    # inches for one millimetre of the body
LOW, HIGH = 1050, 1535        # the part of the body in the picture, mm above the ground
ABOUT = (0, LOW)
AT = (1.36, 0.58)


def clip(ring):
    """The runs of an outline that lie inside the picture."""
    inside = (ring[:, 1] > LOW) & (ring[:, 1] < HIGH) & (np.abs(ring[:, 0]) < 302)
    if inside.all():
        return [np.vstack([ring, ring[:1]])]
    k = int(np.argmin(inside))
    ring, inside = np.roll(ring, -k, axis=0), np.roll(inside, -k)
    runs, now = [], []
    for p, ok in zip(ring, inside, strict=True):
        if ok:
            now.append(p)
        elif now:
            runs.append(np.array(now))
            now = []
    if now:
        runs.append(np.array(now))
    return [r for r in runs if len(r) > 3]


def dome(n=60):
    """The upper edge of the diaphragm, from the right side of the body to the left, mm."""
    ring = np.vstack([s[0] for s in outlines("chest/diaphragm")])
    more = np.vstack([ring + (np.roll(ring, -1, axis=0) - ring) * t for t in np.linspace(0, 0.95, 12)])
    us = np.linspace(more[:, 0].min() + 2, more[:, 0].max() - 2, n)
    return np.array([(u, more[np.abs(more[:, 0] - u) < 6][:, 1].max()) for u in us])


@figure("a2-12-model-chest", size=(W, H), alt=ALT)
def model_chest(c):
    inch(c, W, H)
    b = Body(c, view="front", at=AT, s=S, about=ABOUT)
    for shape in outlines("surface/skin"):
        for run in clip(shape[0]):
            c.path([b.p(*q) for q in run], width=1.2)
    b.draw("chest/trachea", "chest/main-bronchus", fill=TONE["air"], width=0.7)
    b.draw("chest/lung", fill=LUNG, width=0.8)
    # the diaphragm in front, so that the lungs stand on its dome
    b.draw("chest/diaphragm", fill=MUSCLE, width=0.8)
    top = dome()
    wide = np.abs(top[:, 0]).max()
    c.path([b.p(u, v) for u, v in top], color="accent", width=2.0)
    c.path([b.p(u, v - 55 * (1 - (u / wide) ** 2)) for u, v in top], color="accent", width=1.6, dash="dashed")
    say(c, *b.p(-72, 1335), "lung")
    say(c, 2.36, 2.70, "windpipe")
    lead(c, (2.00, 2.66), b.p(5, 1478))
    say(c, AT[0], 0.42, "diaphragm")
    lead(c, (AT[0] + 0.16, 0.51), b.p(45, 1175))
    say(c, AT[0], 0.12, "(a)~a chest")

    # the model
    x = 4.16
    y0, y1 = 1.12, 2.20
    side = [(0.48, y0), (0.48, y1), (0.42, 2.36), (0.20, 2.54), (0.145, 2.62), (0.145, 2.82)]
    low = y0 - 0.28
    sheet = sh.spline([(x - 0.48, y0), (x - 0.30, y0 - 0.13), (x, low), (x + 0.30, y0 - 0.13), (x + 0.48, y0)], 10)
    inner = np.array([(x - a, v) for a, v in side[::-1]] + [tuple(q) for q in sheet] + [(x + a, v) for a, v in side])
    c.polygon(inner, fill=FAINT, color=None)
    for m in (-1, 1):
        c.path([(x + m * a, v) for a, v in side], width=2.2)
    bag = sh.spline([(x - 0.10, 2.82), (x - 0.10, 2.56), (x - 0.22, 2.34), (x - 0.31, 2.04), (x - 0.21, 1.74), (x, 1.62),
                     (x + 0.21, 1.74), (x + 0.31, 2.04), (x + 0.22, 2.34), (x + 0.10, 2.56), (x + 0.10, 2.82)], 10)
    c.polygon(bag, fill=LUNG, color=None)
    c.path(bag, width=1.4)
    for m in (-1, 1):
        c.path([(x + m * 0.10, 2.82), (x + m * 0.17, 2.85), (x + m * 0.20, 2.74)], width=1.6)
    c.path(sheet, color="accent", width=2.4)
    for m in (-1, 1):
        c.segment((x + m * 0.515, y0 - 0.02), (x + m * 0.515, y0 + 0.10), color="accent", width=2.6)
    c.path([(x, 3.02), (x, 2.40)], width=1.8, arrow="->")
    fist(c, x, low - 0.13)
    c.path([(x - 0.42, 0.80), (x - 0.42, 0.42)], width=1.8, arrow="->")
    say(c, x, 1.98, "balloon")
    say(c, 3.32, 2.70, "neck")
    lead(c, (3.52, 2.70), (x - 0.17, 2.70))
    say(c, 5.04, 0.74, "sheet")
    lead(c, (4.80, 0.86), (x + 0.36, 1.00))
    say(c, x, 0.12, "(b)~the model")


def fist(c, x, y):
    """A closed hand from the front that holds the middle of the sheet, with a piece of the arm below it."""
    skin = tint("membrane", 0.45)
    c.polygon([(x - 0.11, y - 0.10), (x + 0.15, y - 0.10), (x + 0.17, y - 0.42), (x - 0.13, y - 0.42)], fill=skin, color=None)
    for a, b in ((-0.11, -0.13), (0.15, 0.17)):
        c.segment((x + a, y - 0.12), (x + b, y - 0.42), width=1.0)
    c.polygon(closed((x - 0.17, y - 0.12), (x - 0.21, y + 0.02), (x - 0.19, y + 0.13), (x - 0.12, y + 0.16), (x, y + 0.17), (x + 0.12, y + 0.15), (x + 0.20, y + 0.10), (x + 0.21, y - 0.02), (x + 0.16, y - 0.13), (x, y - 0.16)), fill=skin, width=1.0)
    for a in (-0.10, 0.005, 0.105):
        c.path([(x + a, y + 0.155), (x + a + 0.006, y + 0.05), (x + a, y - 0.03)], width=0.8)
    c.polygon(closed((x - 0.23, y - 0.06), (x - 0.20, y + 0.01), (x - 0.10, y - 0.005), (x + 0.03, y - 0.05), (x + 0.07, y - 0.09), (x + 0.03, y - 0.13), (x - 0.08, y - 0.12), (x - 0.19, y - 0.13)), fill=skin, width=1.0)
