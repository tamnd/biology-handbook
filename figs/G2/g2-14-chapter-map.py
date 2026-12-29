"""G2, Chapter 14, fig:g2-14-chapter-map (index.md). Six sections, with a small picture for each."""

import numpy as np

from _g2_14 import ELEM, HOST, bar, enzyme, inch, kernel, rail_curve, rails, rna, say, scatter, w, wave
from bhb.figlib import figure, tint

W, H = w(1), 2.72
BW, BH = 1.60, 1.20
XS = [0.02, (W - BW) / 2, W - BW - 0.02]
TOP, LOW = 1.50, 0.02


def spots(c, x, y):
    kernel(c, x - 0.38, y, 0.66, spots=scatter(2, 5, 0.075))
    kernel(c, x + 0.38, y, 0.66, spots=scatter(9, 30, 0.024))


def cut(c, x, y):
    rails(c, x - 0.62, x - 0.16, y - 0.18)
    rails(c, x + 0.16, x + 0.62, y - 0.18)
    rail_curve(c, [(x - 0.13, y + 0.08), (x - 0.18, y + 0.24), (x, y + 0.35), (x + 0.18, y + 0.24), (x + 0.13, y + 0.08)], step=0.07)
    enzyme(c, x - 0.08, y + 0.04, 0.10, 0.09)
    enzyme(c, x + 0.08, y + 0.04, 0.10, 0.09)


def back(c, x, y):
    rna(c, wave(x - 0.60, x + 0.60, y + 0.08, 0.035, 0.24), 2.2)
    c.spline(wave(x - 0.08, x + 0.60, y - 0.08, 0.035, 0.24), color="dna", width=2.2, cap="round")
    enzyme(c, x - 0.12, y, 0.16, 0.18)


def copy(c, x, y):
    bar(c, x - 0.66, x + 0.66, y - 0.20, 0.13)
    bar(c, x - 0.52, x - 0.22, y - 0.20, 0.13, fill=ELEM)
    bar(c, x + 0.22, x + 0.52, y - 0.20, 0.13, fill=ELEM)
    rna(c, np.array([(x - 0.37, y - 0.08), (x - 0.30, y + 0.14), (x - 0.14, y + 0.20), (x, y + 0.27), (x + 0.13, y + 0.20)]), 2.0)
    c.arrow((x + 0.13, y + 0.20), (x + 0.37, y - 0.10), color="rna", width=1.6)


def share(c, x, y):
    s = 0.066
    for k in range(100):
        i, j = k // 10, k % 10
        u, v = x + (i - 5) * s, y + (j - 5) * s
        c.path([(u, v), (u + s * 0.86, v), (u + s * 0.86, v + s * 0.86), (u, v + s * 0.86)], closed=True, fill=ELEM if k < 46 else HOST, color=None)


def lock(c, x, y):
    bar(c, x - 0.66, x + 0.66, y - 0.16, 0.13)
    bar(c, x - 0.34, x + 0.34, y - 0.16, 0.13, fill=ELEM)
    for d in (-0.26, -0.09, 0.09, 0.26):
        c.path([(x + d, y - 0.09), (x + d, y + 0.10)], color="ink", width=0.9)
        c.circle((x + d, y + 0.14), 0.05, n=24, fill=tint("ink", 0.25), color="ink", width=0.6)


@figure("g2-14-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six numbered boxes. Upper row: 1 spots on a kernel, 2 cut and paste, 5 how much of us. Lower row: 3 RNA into DNA, 4 copy and paste, 6 harm, use, control. Arrows lead from 1 to 2, "
            "from 3 to 4, from 2 to 5, from 4 to 5 and from 5 to 6. Each box holds a small picture.")
def chapter_map(c):
    inch(c, W, H)
    boxes = [(XS[0], TOP, "1  spots on a kernel", spots), (XS[1], TOP, "2  cut and paste", cut), (XS[2], TOP, "5  how much of us", share),
             (XS[0], LOW, "3  RNA into DNA", back), (XS[1], LOW, "4  copy and paste", copy), (XS[2], LOW, "6  harm, use, control", lock)]
    for x, y, words, icon in boxes:
        c.rounded_rect(x, y, x + BW, y + BH, 0.08, color="muted", width=0.8)
        icon(c, x + BW / 2, y + 0.74)
        say(c, x + BW / 2, y + 0.16, words)
    for y, k in ((TOP, 0), (TOP, 1), (LOW, 0)):
        c.arrow((XS[k] + BW + 0.02, y + BH / 2), (XS[k + 1] - 0.02, y + BH / 2), color="ink", width=1.5)
    c.arrow((XS[1] + BW - 0.02, LOW + BH + 0.02), (XS[2] + 0.03, TOP - 0.02), color="ink", width=1.5)
    c.arrow((XS[2] + BW / 2 + 0.2, TOP - 0.03), (XS[2] + BW / 2 + 0.2, LOW + BH + 0.03), color="ink", width=1.5)
