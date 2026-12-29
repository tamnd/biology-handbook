"""G2, Chapter 1, fig:g2-01-chapter-map (index.md). Five sections, with a small picture for each."""

import numpy as np

from _g2_01 import WATER, coat, head, inch, oval, pair, phage, rod, rod_cell, say, tangle, thread, tube, w
from bhb.figlib import bio, figure, tint

W, H = w(1), 3.10
BW, BH = 1.60, 1.20
XS = [0.02, (W - BW) / 2, W - BW - 0.02]
TOP, LOW = 1.56, 0.02


def mice(c, x, y):
    pair(c, x - 0.46, y + 0.16, 0.27, dead=True)
    pair(c, x - 0.46, y - 0.16, 0.27, smooth=False)
    bio.mouse(c, at=(x - 0.10, y - 0.12), level=2, long=0.42)


def rack(c, x, y):
    for k, d in enumerate((-0.42, 0.0, 0.42)):
        tube(c, x + d, y - 0.34, 0.24, 0.70, 0.66, fill=tint("wall", 0.62) if k < 2 else WATER)
        if k == 0:
            tangle(c, x + d, y - 0.10, 0.07, 0.13, seed=5, n=3, width=1.0)


def blender(c, x, y):
    rod_cell(c, x - 0.16, y - 0.20, 0.84, 0.32)
    for d in (-0.38, -0.02):
        phage(c, x + d, y - 0.04, 0.23, full=False, legs=False)
    c.spline(np.array([(-0.42, -0.14), (-0.30, -0.26), (-0.18, -0.14), (-0.06, -0.26), (0.08, -0.16)]) + [x, y], color="dna", width=1.6, cap="round")
    coat(c, x + 0.48, y + 0.18, 0.24, -65)


def berry(c, x, y):
    q = np.array([(0, -0.36), (0.20, -0.18), (0.31, 0.08), (0.22, 0.25), (0, 0.22), (-0.22, 0.25), (-0.31, 0.08), (-0.20, -0.18)])
    c.spline(q + [x - 0.32, y], closed=True, fill=tint("accent", 0.35), color="accent", width=1.0)
    for u, v in ((-0.16, 0.08), (0, 0.06), (0.16, 0.08), (-0.09, -0.06), (0.08, -0.06), (0, -0.19)):
        c.path(oval(x - 0.32 + u, y + v, 0.014, 0.024, 12), closed=True, fill="white", color=None)
    for a, b in ((-0.20, 0.30), (-0.09, 0.36), (0.09, 0.36), (0.20, 0.30)):
        c.path([(x - 0.32, y + 0.25), (x - 0.32 + a, y + b - 0.09), (x - 0.32 + a * 0.6, y + 0.21)], closed=True, fill="plastid", color="plastid", width=0.6)
    c.path([(x + 0.34, y - 0.30), (x + 0.46, y + 0.38)], color="ink", width=3.4)
    c.path([(x + 0.34, y - 0.30), (x + 0.46, y + 0.38)], color="white", width=2.0)
    for k in range(7):
        u, v = x + 0.345 + 0.008 * k, y - 0.26 + 0.048 * k
        thread(c, [(u - 0.10, v - 0.02), (u, v + 0.015), (u + 0.10, v + 0.03)], 1.1)


def tmv(c, x, y):
    rod(c, x - 0.24, y, 0.86, 0.26, bare=0.40)


@figure("g2-01-chapter-map", size=(W, H), aspect="equal",
        alt="A map with five numbered boxes in two groups. Is it DNA: 1 mice and dead cells, 2 threads and enzymes, 3 a blender and two labels, joined by arrows from left to right. Below: 4 strawberry "
            "threads, and 5 genes of RNA. An arrow leads from box 2 to box 4 and another from box 3 to box 5. Each box holds a small picture.")
def chapter_map(c):
    inch(c, W, H)
    head(c, 0.02, H - 0.12, "Is it DNA?", "right")
    head(c, 0.02, LOW + BH / 2 + 0.11, "In your kitchen,", "right")
    head(c, 0.02, LOW + BH / 2 - 0.11, "and in viruses", "right")
    boxes = [(XS[0], TOP, "1  mice, dead cells", mice), (XS[1], TOP, "2  threads, enzymes", rack), (XS[2], TOP, "3  a blender, labels", blender),
             (XS[1], LOW, "4  a strawberry", berry), (XS[2], LOW, "5  genes of RNA", tmv)]
    for x, y, words, icon in boxes:
        c.rounded_rect(x, y, x + BW, y + BH, 0.08, color="muted", width=0.8)
        icon(c, x + BW / 2, y + 0.76)
        say(c, x + BW / 2, y + 0.16, words)
    for k in (0, 1):
        c.arrow((XS[k] + BW + 0.02, TOP + BH / 2), (XS[k + 1] - 0.02, TOP + BH / 2), color="ink", width=1.5)
        c.arrow((XS[k + 1] + BW / 2, TOP - 0.03), (XS[k + 1] + BW / 2, LOW + BH + 0.03), color="ink", width=1.5)
