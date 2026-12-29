"""L1, Chapter 9, fig:l1-09-four-ways (01-a-bite-and-a-kill.md). Two questions give four ways to feed on living things."""

import numpy as np

from _l1_09 import CODE, GREEN, LEAF, PALE, PLANTEATER, aphid, at, fly, leaf, lead, lines, mantis, say, sh, snail, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.5


@figure("l1-09-four-ways", size=(W, H), aspect="equal",
        alt="A square with four fields. The left column has the heading the eaten lives on, the right column the eaten dies. The upper row has the heading many are eaten from, the lower row one or"
            " a few. Upper left, grazer: a snail on a leaf with bites. Upper right, predator: a mantis with a fly. Lower left, parasite: two aphids on a stem. Lower right, parasitoid: a caterpillar"
            " cut open, with a pale larva inside it.")
def four_ways(c):
    c.view(0, W, 0, H)
    x0, x1, x2, y0, y1, y2 = 0.92, 3.08, 5.24, 0.05, 1.60, 3.15
    for x in (x0, x1, x2):
        c.segment((x, y0), (x, y2), color="muted", width=0.9)
    for y in (y0, y1, y2):
        c.segment((x0, y), (x2, y), color="muted", width=0.9)
    say(c, 2.0, 3.31, "the eaten lives on", color="mutedtext")
    say(c, 4.16, 3.31, "the eaten dies", color="mutedtext")
    lines(c, 0.45, 2.54, ["many", "are eaten", "from"], color="mutedtext")
    lines(c, 0.45, 0.90, ["one or", "a few"], color="mutedtext")
    for x, y, one in ((2.0, 2.98, "grazer"), (4.16, 2.98, "predator"), (2.0, 1.43, "parasite"), (4.16, 1.43, "parasitoid")):
        say(c, x, y, "\\textbf{" + one + "}")
    # grazer
    leaf(c, 1.18, 2.00, 1.65, 4, 1.05, holes=((0.24, 0.06, 0.04), (0.70, -0.06, 0.045)), bite=(0.80, 1, 0.13))
    snail(c, 1.92, 2.17, 0.66, angle=6)
    # predator
    c.segment((3.25, 1.76), (5.05, 1.76), color=GREEN, width=2.4)
    mantis(c, 3.92, 1.775, 1.05)
    fly(c, 4.62, 2.40, 0.36, 30)
    # parasite
    c.polygon(sh.tube(sh.spline(np.array([(1.10, 0.36), (2.0, 0.44), (2.95, 0.40)]), n=12), np.linspace(0.15, 0.11, 25)), fill=LEAF, color=GREEN, width=0.8)
    aphid(c, 1.62, 0.475, 0.62)
    aphid(c, 2.40, 0.495, 0.52)
    # parasitoid
    line = sh.resample(sh.spline(np.array([(3.32, 0.62), (3.75, 0.70), (4.20, 0.68), (4.62, 0.70), (4.98, 0.78)]), n=10), n=70)
    nrm = sh.normals(line)
    r = 0.24 * (0.80 + 0.20 * np.sin(np.linspace(0.2, 2.9, 70)))[:, None]
    side = 1 if nrm[35][1] > 0 else -1
    up, lo = line + side * nrm * r, line - side * nrm * r
    for k in (8, 12, 16, 30, 37, 44, 51, 60):
        c.segment(lo[k], lo[k] - (0, 0.075), color="ink", width=2.0)
    cap = [line[0] + np.array([-0.09 * np.sin(t), -0.195 * np.cos(t)]) for t in np.linspace(0.3, 2.8, 9)]
    c.polygon(np.vstack([up, lo[::-1], cap]), fill=PLANTEATER, color="ink", width=0.8)
    c.circle(line[-1], 0.20, fill="ink", color="ink", width=0.8, n=30)
    for k in (4, 57):
        c.polygon([up[k], up[k + 2], lo[k + 2], lo[k]], fill="ink", color=None)
    c.spline([up[10] * 0.65 + lo[10] * 0.35, up[20] * 0.90 + lo[20] * 0.10, up[34] * 0.92 + lo[34] * 0.08, up[47] * 0.90 + lo[47] * 0.10, up[54] * 0.6 + lo[54] * 0.4,
              up[46] * 0.16 + lo[46] * 0.84, up[33] * 0.12 + lo[33] * 0.88, up[19] * 0.14 + lo[19] * 0.86], closed=True, fill="white", color="ink", width=0.8)
    grub = sh.resample(sh.spline(np.array([(3.66, 0.62), (3.86, 0.73), (4.10, 0.71), (4.34, 0.68)]), n=8), n=40)
    c.polygon(sh.tube(grub, 0.23 * (0.55 + 0.45 * np.sin(np.linspace(0.25, 2.8, 40)))), fill=PALE, color="ink", width=0.8)
    g = sh.normals(grub)
    for k in range(6, 36, 5):
        h = 0.10 * (0.55 + 0.45 * np.sin(0.25 + 2.55 * k / 39))
        c.segment(grub[k] + g[k] * h, grub[k] - g[k] * h, color="ink", width=0.5)
    say(c, 4.16, 0.19, "larva")
    lead(c, (4.10, 0.28), (4.02, 0.62))
