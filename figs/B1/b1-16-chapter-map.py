"""B1, Chapter 16, fig:b1-16-chapter-map (index.md). Seven sections in four groups, with a small picture for each."""

import numpy as np

from _b1_16 import FAINT, GREY, PALE, WATER, bubbles, cheese, flake, head, loaf, oval, pot, say, tank, w, yeast
from bhb.figlib import figure, tint

W, H = w(1), 2.55
BW, BH, GAP = 1.16, 1.02, 0.205


def bread(c, x, y):
    loaf(c, x - 0.16, y - 0.18, 0.62)
    c.polygon([(x + 0.24, y - 0.18), (x + 0.44, y - 0.18), (x + 0.48, y + 0.18), (x + 0.20, y + 0.18)], fill=tint("muted", 0.62), color="ink", width=0.8)
    c.polygon(oval(x + 0.34, y + 0.21, 0.15, 0.06), fill="white", color="ink", width=0.8)


def dirty(c, x, y):
    c.path([(x - 0.46, y + 0.18), (x - 0.46, y - 0.20), (x + 0.46, y - 0.20), (x + 0.46, y + 0.18)], color="ink", width=1.1)
    c.polygon([(x - 0.44, y - 0.18), (x + 0.44, y - 0.18), (x + 0.44, y + 0.10), (x - 0.44, y + 0.10)], fill=WATER, color=None)
    flake(c, x - 0.20, y - 0.04, 0.28, "m1", 14, 1.6)
    flake(c, x + 0.18, y - 0.02, 0.24, "m2", 12, 1.6)
    bubbles(c, x - 0.40, x + 0.40, y - 0.16, y + 0.06, 9, "mb", 0.016)


def lumps(c, x, y):
    c.spline([(x - 0.34, y + 0.24), (x - 0.30, y), (x - 0.36, y - 0.22)], color="ink", width=1.6)
    c.spline([(x - 0.31, y + 0.06), (x - 0.18, y - 0.04), (x - 0.10, y - 0.20)], color="ink", width=1.0)
    for a, b in ((-0.27, 0.10), (-0.36, -0.06), (-0.17, -0.06), (-0.09, -0.17)):
        c.circle((x + a, y + b), 0.045, fill="accent", color="ink", width=0.6)
    t = np.linspace(0, np.pi, 24)
    c.polygon(np.stack([x + 0.24 + 0.25 * np.cos(t), y - 0.20 + 0.28 * np.sin(t)], axis=1), fill=tint("ink", 0.45), color="ink", width=0.8)
    for d in (-0.08, 0.0, 0.08):
        c.spline([(x + 0.24 + d, y + 0.12), (x + 0.27 + d, y + 0.17), (x + 0.22 + d, y + 0.22), (x + 0.25 + d, y + 0.27)], color=GREY, width=0.8)


def factory(c, x, y):
    tank(c, x - 0.20, y - 0.22, x + 0.16, y + 0.27)
    c.path([(x - 0.02, y + 0.27), (x - 0.02, y - 0.10)], color="ink", width=1.0)
    c.path([(x - 0.12, y - 0.10), (x + 0.08, y - 0.10)], color="ink", width=1.8)
    bubbles(c, x - 0.14, x + 0.10, y - 0.16, y + 0.08, 7, "fb", 0.013)


def tame(c, x, y):
    yeast(c, x - 0.10, y - 0.02, 0.44, 12, True, fill=PALE)
    c.polygon(oval(x - 0.10, y - 0.03, 0.09, 0.08), fill="accent", color=None)
    c.polygon(oval(x - 0.22, y + 0.05, 0.05, 0.035), fill="white", color=None)


@figure("b1-16-chapter-map", size=(W, H), aspect="equal",
        alt="Seven numbered boxes in four groups with arrows between the groups. Food: 1 bread and beer, 2 cheese. Waste and soil: 3 dirty water, 4 nodules and "
            "compost. Factory: 5 insulin and tanks, 6 a tamed yeast. Milestone: 7 a drop, a pot and a genome.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("Food", [(("1  bread, beer",), bread), (("2  cheese",), lambda c, x, y: cheese(c, x, y - 0.24, 0.80))]),
              ("Waste and soil", [(("3  dirty water",), dirty), (("4  nodule, compost",), lumps)]),
              ("Factory", [(("5  insulin, tank",), factory), (("6  tamed yeast",), tame)]),
              ("Milestone", [(("7  a drop, a pot,", "a genome"), None)])]
    mid = (H - 0.26) / 2
    for g, (name, boxes) in enumerate(groups):
        x0 = 0.02 + g * (BW + GAP)
        xm = x0 + BW / 2
        head(c, xm, H - 0.11, name)
        for k, (words, icon) in enumerate(boxes):
            tall = BH if len(boxes) == 2 else 1.75
            y = mid + (0.565 - 1.13 * k if len(boxes) == 2 else 0)
            c.rounded_rect(x0, y - tall / 2, x0 + BW, y + tall / 2, 0.08, color="muted", width=0.8, fill="white")
            if icon:
                icon(c, xm, y + 0.14)
            else:
                t = np.linspace(0, 2 * np.pi, 60)
                c.polygon(np.stack([xm - 0.30 + 0.15 * np.cos(t), y + 0.42 + 0.15 * np.sin(t) + 0.10 * np.maximum(0, np.sin(t)) ** 6], axis=1), fill=WATER, color="ink", width=0.9)
                pot(c, xm + 0.28, y + 0.24, 0.36)
                c.circle((xm, y - 0.04), 0.17, fill="white", color="accent", width=2.0)
            for j, word in enumerate(reversed(words)):
                say(c, xm, y - tall / 2 + 0.15 + 0.19 * j, word)
        if g < 3:
            c.arrow((x0 + BW + 0.02, mid), (x0 + BW + GAP - 0.02, mid), color="ink", width=1.4)
