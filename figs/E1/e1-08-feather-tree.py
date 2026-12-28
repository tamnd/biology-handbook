"""E1, Chapter 8, fig:e1-08-feather-tree (03-an-old-part-with-a-new-effect.md). Where threads, feathers with a vane and
powered flight first appear on a simplified tree of some two-legged dinosaurs. The order of the branches follows Xu and
others 2014, ref xu2014; the feathers follow xu2012, ji1998 and prum1999. The lengths of the lines show no time."""

import numpy as np

from _e1_08 import CODE, at, feather, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.55
TIPS = [0.5, 1.5, 2.6, 3.7, 4.72]
TOP, SLOPE = 2.05, 0.8
NAMES = ["\\textit{Allosaurus}", "\\textit{Yutyrannus}", "\\textit{Sinosauropteryx}", "\\textit{Caudipteryx}", "living birds"]
KINDS = ["none known", "threads", "threads", "even vane", "uneven vane"]


def threads(c, x, y, s, n=7):
    """A tuft of simple threads."""
    for k in range(n):
        u = (k - (n - 1) / 2) / n
        c.spline([(x + 0.12 * u, y), (x + 0.5 * u * s, y + 0.5 * s), (x + (1.1 * u + 0.12) * s, y + (0.95 - 0.5 * u * u) * s)],
                 color="ink", width=1.0)


def back(x):
    """The height of the main line at x."""
    return TOP - SLOPE * (TIPS[-1] - x)


@figure("e1-08-feather-tree", size=(W, H), aspect="equal",
        alt="A tree of Allosaurus, Yutyrannus, Sinosauropteryx, Caudipteryx and living birds. Threads appear on the line"
            " after Allosaurus splits off, feathers with a vane after Sinosauropteryx, and powered flight on the line to"
            " the birds.")
def feather_tree(c):
    c.view(0, W, 0, H)
    root = 2.45
    c.path([(root, back(root)), (TIPS[-1], TOP)], color="ink", width=1.3)
    nodes = []
    for x in TIPS[:-1]:
        m = (TIPS[-1] + x) / 2
        nodes.append(m)
        c.path([(m, back(m)), (x, TOP)], color="ink", width=1.3)
    ends = [*nodes, TIPS[-1]]
    for i, words in ((0, "threads"), (2, "feathers with a vane"), (3, "powered flight")):
        x = (ends[i] + ends[i + 1]) / 2
        p = np.array((x, back(x)))
        d = np.array((SLOPE, -1)) / np.hypot(SLOPE, 1) * 0.09
        c.path([p - d, p + d], color="accent", width=2.6)
        if i < 3:
            c.text(p + (0.12, -0.06), "\\strut " + words, pos="right")
        else:
            c.text((W - 0.03, back(x) - 0.17), "\\strut " + words, pos="left", gap=0)
    for i, x in enumerate(TIPS):
        c.text((x, TOP + 0.15), "\\strut " + NAMES[i])
        c.text((x, TOP + 0.38), "\\strut " + KINDS[i], color="mutedtext")
    y = TOP + 0.55
    c.path([(TIPS[0] - 0.09, y + 0.35), (TIPS[0] + 0.09, y + 0.35)], color="muted", width=1.2)
    threads(c, TIPS[1], y, 0.72)
    threads(c, TIPS[2], y, 0.5)
    feather(c, TIPS[3], y, 0.86, left=0.17, right=0.17)
    feather(c, TIPS[4], y, 0.86, left=0.07, right=0.24)
    c.text((0.05, 0.1), "\\strut not to scale", pos="right", color="mutedtext")
