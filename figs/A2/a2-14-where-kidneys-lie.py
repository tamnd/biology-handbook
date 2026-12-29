"""A2, Chapter 14, fig:a2-14-where-kidneys-lie (section 1). (a) The trunk from the front with ribs, spine, kidneys, ureters and bladder, from the shared outlines. (b) One kidney cut open; this panel is a drawing."""

import math

import numpy as np
from _a2_14 import BLOOD, CORTEX, FLUID, MEDULLA, VEIN, WALL, bean, lead, say, smooth, w
from _a2_body import TONE, Body, outlines

from bhb.figlib import figure, tint

W, H = w(1), 3.42
S = 1 / 176          # one inch is 176 mm of the body
LOW, TOP, SIDE = 812.0, 1330.0, 190.0          # the window on the body, in mm

LABELS = [(2.72, "ribs", (116, 1262)), (1.98, "kidneys", (72, 1118)), (1.16, "ureters", (32, 1010)), (0.52, "bladder", (18, 886))]          # height on the page, word, end of the line on the body
PARTS = [(3.42, 2.98, "cortex", (3.52, 2.88), (3.66, 2.42)), (4.12, 3.02, "medulla", (4.12, 2.92), (4.20, 2.28)), (3.40, 0.24, "pelvis", (3.52, 0.34), (4.26, 1.44)), (4.98, 2.32, "artery"), (5.00, 1.34, "vein"), (4.44, 0.24, "ureter")]


def part(c, b, name, fill, color="muted", width=0.5):
    """Draw the piece of a part that lies in the window."""
    window = [b.p(u, v) for u, v in ((-SIDE, LOW), (SIDE, LOW), (SIDE, TOP), (-SIDE, TOP))]
    for shape in outlines(name):
        c.shapes([np.array([b.p(*p) for p in r]) for r in shape], color=color, width=width, fill=fill, clip=window, layer=2)


def trunk(c):
    b = Body(c, view="front", at=(1.10, 0.10), s=S, about=(0, LOW))
    part(c, b, "surface/skin", TONE["skin"], width=0.9)
    part(c, b, "skeleton/hip-bone", tint("membrane", 0.86))
    part(c, b, "skeleton/sacrum", tint("membrane", 0.86))
    part(c, b, "skeleton/ribs", TONE["bone"])
    part(c, b, "skeleton/spine", TONE["bone"])
    part(c, b, "urinary/ureter", FLUID, WALL, 0.6)
    part(c, b, "urinary/bladder", FLUID, WALL, 1.0)
    part(c, b, "urinary/kidney", "#C97B67", "ink", 0.9)
    return b


def cut(c, x, y, s):
    """One kidney cut open, with its notch at the right."""
    q = bean(x, y, s)
    o = np.array([x + 0.17 * s, y])
    # the vessels come from the right and end at the notch
    c.path(smooth([(x + 1.02 * s, y + 0.42 * s), (x + 0.70 * s, y + 0.34 * s), (x + 0.16 * s, y + 0.13 * s)]), color="ink", width=8.4)
    c.path(smooth([(x + 1.02 * s, y + 0.42 * s), (x + 0.70 * s, y + 0.34 * s), (x + 0.16 * s, y + 0.13 * s)]), color=BLOOD, width=7.0)
    c.path(smooth([(x + 1.02 * s, y + 0.16 * s), (x + 0.65 * s, y + 0.12 * s), (x + 0.16 * s, y + 0.02 * s)]), color="ink", width=10.4)
    c.path(smooth([(x + 1.02 * s, y + 0.16 * s), (x + 0.65 * s, y + 0.12 * s), (x + 0.16 * s, y + 0.02 * s)]), color=VEIN, width=9.0)
    c.polygon(q, fill=CORTEX, color="ink", width=1.2)

    # the edge between cortex and medulla, from the upper lobe round the outer side to the lower lobe
    inner = (q - [x - 0.10 * s, y]) * [0.74, 0.80] + [x - 0.10 * s, y]
    run = np.vstack([inner[-7:], inner[:60]])
    far = np.r_[0, np.cumsum(np.hypot(*np.diff(run, axis=0).T))]

    def at(t):
        """The point at the share t of the way along that edge."""
        return np.array([np.interp(t * far[-1], far, run[:, k]) for k in (0, 1)])

    tips = []
    for k in range(7):
        mid = (k + 0.5) / 7
        arc = [at(mid + t) for t in np.linspace(-0.058, 0.058, 9)]
        tip = o + 0.42 * (at(mid) - o)
        d = (at(mid) - o) / np.hypot(*(at(mid) - o))
        side = np.array([-d[1], d[0]]) * 0.035 * s
        c.polygon([*arc, tip + side, tip - side], fill=MEDULLA, color=WALL, width=0.7)
        for t in (-0.6, -0.2, 0.2, 0.6):
            end = at(mid + 0.058 * t)
            c.path([end + 0.06 * (tip - end), tip + side * t], color="#BE8D7A", width=0.5)
        tips.append(tip)
    # the pelvis of the kidney with a small cup at each wedge, and the ureter
    tube = [smooth([t + 0.12 * (t - o), t - 0.5 * (t - o), o + (0.02 * s, -0.02 * s)]) for t in tips]
    down = smooth([o, (x + 0.36 * s, y - 0.10 * s), (x + 0.55 * s, y - 0.42 * s), (x + 0.58 * s, y - 1.08 * s)])
    for edge, more in ((WALL, 1.8), (FLUID, 0.0)):
        for t in tube:
            c.path(t, color=edge, width=6.0 + more)
        c.path(down, color=edge, width=7.0 + more)
        c.circle(tuple(o + (-0.02 * s, 0)), 0.13 * s + more / 144, fill=edge, color=None)
    return o


@figure("a2-14-where-kidneys-lie", size=(W, H), aspect="equal",
        alt="Panel a: the outline of a trunk from the front with the lowest ribs, the spine, two kidneys, two thin tubes that run down from them, and the bladder in the pelvis. The kidney on the left side of the picture, the right one of the person, is a little lower. "
            "Panel b: a kidney cut open from top to bottom. A pale outer layer is named cortex. Inside it lie seven darker wedges, the medulla, whose tips point to a hollow in the middle, the pelvis of the kidney. An artery, a vein and the ureter leave at the notch.")
def where(c):
    c.view(0, W, 0, H)
    c.text((0.10, H - 0.12), "(a)", pos="center")
    b = trunk(c)
    for y, words, *way in LABELS:
        say(c, 2.26, y, words, pos="right", gap=0)
        lead(c, (2.22, y), *(b.p(*p) for p in way))
    c.text((3.10, H - 0.12), "(b)", pos="center")
    cut(c, 4.12, 1.52, 1.14)
    for x, y, words, *way in PARTS:
        say(c, x, y, words)
        if way:
            lead(c, *way)
