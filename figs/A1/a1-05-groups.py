"""A1, Chapter 5, fig:a1-05-groups (05-anemones-bells-and-boxes.md). The tree of the cnidarians after kayal2018, with a small
drawing at each tip."""

import numpy as np

from _a1_05 import CLEAR, CODE, FLESH, at, bell, curve, hydra, leader, lines, polyp, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.55
DY = 0.58
TOP = 3.26
FORKS = [0.45, 1.1, 1.75, 2.2, 2.6]
END = 3.0
XI, XT = 3.32, 3.72


def anemone(c, x, y):
    polyp(c, x, y - 0.2, 0.32, arms=7, tall=0.62, reach=0.42, fill=FLESH, stem=0.33, cup=0.36, thick=0.11, edge=0.7)


def spore(c, x, y):
    c.polygon(at(sh.blob(0.17, 0.12, rough=0, n=30), x, y), fill=tint("muted", 0.7), color="ink", width=0.8)
    for d in (-0.065, 0.065):
        c.polygon(at(sh.blob(0.045, 0.065, rough=0, n=20), x + d, y + 0.02), fill="white", color="ink", width=0.6)
        c.path(at([(-0.025, -0.02), (0.025, 0.0), (-0.025, 0.02), (0.02, 0.04)], x + d, y + 0.02), color="ink", width=0.4)


def pond(c, x, y):
    hydra(c, x - 0.03, y - 0.24, 0.32)


def stalked(c, x, y):
    cup = curve((0.02, -0.24), (0.035, -0.08), (0.12, 0.0), (0.2, 0.12))
    c.polygon(np.vstack([cup, curve((0.2, 0.12), (0.1, 0.07), (0, 0.09), (-0.1, 0.07), (-0.2, 0.12)), (cup * (-1, 1))[::-1]]) + (x, y), fill=CLEAR,
              color="ink", width=0.8)
    for u in (-0.2, -0.07, 0.07, 0.2):
        for d in (-0.03, 0.0, 0.03):
            c.segment((x + u, y + (0.12 if abs(u) > 0.1 else 0.085)), (x + u * 1.12 + d, y + 0.21), color="ink", width=0.5)


def box(c, x, y):
    for u, v in ((-0.14, -0.02), (-0.05, -0.05), (0.07, -0.05), (0.15, -0.02)):
        c.path(curve((x + u, y + v), (x + u * 1.2, y + v - 0.1), (x + u * 1.1, y + v - 0.21)), color="ink", width=0.8)
    c.polygon(at([(-0.15, -0.02), (-0.05, -0.06), (0.16, -0.02), (0.15, 0.13), (0.09, 0.2), (-0.08, 0.2), (-0.14, 0.13)], x, y), fill=CLEAR, color="ink", width=0.8)
    c.path(at([(-0.05, -0.06), (-0.045, 0.1), (-0.08, 0.2)], x, y), color="ink", width=0.5)


def disc(c, x, y):
    bell(c, x, y - 0.0, 0.21, threads=9, long=0.5)


TIPS = [(anemone, ["anemones and corals"]), (spore, ["Myxozoa, parasites", "of a few cells"]), (pond, ["hydrozoans"]),
        (stalked, ["stalked jellyfish"]), (box, ["box jellyfish"]), (disc, ["true jellyfish"])]


@figure("a1-05-groups", size=(W, H), aspect="equal",
        alt="A tree with six tips from top to bottom, each with a small drawing: anemones and corals, Myxozoa, hydrozoans, stalked"
            " jellyfish, box jellyfish, true jellyfish. They part in this order, and the last fork parts box jellyfish and true"
            " jellyfish. A mark on the branch after the Myxozoa says medusa arises.")
def groups(c):
    c.view(0, W, 0, H)
    ys = [TOP - DY * k for k in range(6)]
    fy = [0.0] * 5
    fy[4] = (ys[4] + ys[5]) / 2
    for k in range(3, -1, -1):
        fy[k] = (ys[k] + fy[k + 1]) / 2
    c.segment((0.1, fy[0]), (FORKS[0], fy[0]), width=1.3)
    for k, x in enumerate(FORKS):
        nx, low = (FORKS[k + 1], fy[k + 1]) if k < 4 else (END, ys[5])
        c.path([(END, ys[k]), (x, ys[k]), (x, low), (nx, low)], width=1.3)
    m = (FORKS[1] + FORKS[2]) / 2
    c.segment((m, fy[2] - 0.1), (m, fy[2] + 0.1), color="accent", width=2.6)
    lines(c, 0.75, 0.62, ["medusa", "arises"], color="accent")
    leader(c, (0.95, 0.75), (m - 0.03, fy[2] - 0.13))
    for (icon, words), y in zip(TIPS, ys):
        icon(c, XI, y)
        lines(c, XT, y + 0.0825 * (len(words) - 1), words, pos="right", gap=0)
