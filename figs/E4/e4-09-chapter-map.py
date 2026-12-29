"""E4, Chapter 9, fig:e4-09-chapter-map. Seven boxes with small pictures, in the order of the sections."""
import math
import random

from _e4_09 import GREEN, Stems, arbuscule, cooksonia_tip, ell, frond_tree, smooth, tetrad, w

from bhb.figlib import figure, tint

W, H = w(1), 2.5
BW, BH = 1.13, 1.08


def spores(c, x, y):
    c.circle((x, y), 0.29, color=GREEN, width=0.9, fill=tint(GREEN, 0.85))
    tetrad(c, x, y - 0.01, 0.115, width=0.7)


def stalk(c, x, y):
    st = Stems(c, width=0.7)
    st.add([(x, y - 0.32), (x + 0.01, y - 0.18), (x, y - 0.04)], 0.045, 0.045)
    ends = []
    for s in (1, -1):
        st.add([(x, y - 0.06), (x + s * 0.10, y + 0.04), (x + s * 0.17, y + 0.20)], 0.042, 0.038)
        ends.append((x + s * 0.17, y + 0.20))
    st.draw()
    for q in ends:
        cooksonia_tip(c, q, 90 - 14 * (1 if q[0] > x else -1), 0.24)


def chert(c, x, y):
    c.polygon([(x - 0.42, y - 0.24), (x + 0.30, y - 0.30), (x + 0.43, y + 0.10), (x + 0.10, y + 0.30), (x - 0.36, y + 0.22)],
              fill=tint("muted", 0.55), color="muted", width=0.9)
    for u, v, r in ((-0.20, 0.05, 0.10), (0.08, 0.12, 0.085), (0.20, -0.10, 0.10), (-0.08, -0.15, 0.075)):
        c.circle((x + u, y + v), r, color=GREEN, width=0.9, fill="white", n=40)
        c.circle((x + u, y + v), r * 0.32, color=GREEN, width=0.5, fill=GREEN, n=20)


def fungus(c, x, y):
    c.rounded_rect(x - 0.32, y - 0.31, x + 0.32, y + 0.31, 0.07, color=GREEN, width=1.4, fill=tint(GREEN, 0.9))
    arbuscule(c, x, y - 0.27, 90, 0.15, 5, 1.8, rng=random.Random(2))


def beast(c, x, y):
    for i in range(9):
        u = x - 0.36 + 0.09 * i
        v = y + 0.05 * math.sin(i * 0.8)
        for s in (-0.02, 0.02):
            c.segment((u + s, v - 0.05), (u + s - 0.015, v - 0.17), color="membrane", width=0.7)
        ell(c, (u, v), 0.052, 0.085, 0, fill=tint("membrane", 0.5), color="membrane", width=0.8)
    c.path(smooth([(x + 0.40, y + 0.04), (x + 0.45, y + 0.10), (x + 0.49, y + 0.09)], 5), color="membrane", width=0.8)


def forest(c, x, y):
    for u, h, s in ((-0.26, 0.34, 1), (0.02, 0.46, 2), (0.29, 0.38, 5)):
        frond_tree(c, x + u, y - 0.18, h * 0.85, 0.035, 7, 0.36, rng=random.Random(s), twig=0.05, width=0.5)
        for a in (-150, -115, -65, -30):
            t = math.radians(a)
            c.segment((x + u, y - 0.18), (x + u + 0.13 * math.cos(t), y - 0.18 + 0.13 * math.sin(t)), color="membrane", width=0.8)
    c.segment((x - 0.46, y - 0.18), (x + 0.46, y - 0.18), color="ink", width=0.7)


def river(c, x, y):
    c.rounded_rect(x - 0.44, y - 0.29, x + 0.44, y + 0.29, 0.05, color="muted", width=0.8, fill=tint("wall", 0.6))
    c.path(smooth([(x - 0.43, y - 0.16), (x - 0.16, y - 0.18), (x - 0.02, y + 0.02), (x + 0.12, y + 0.19), (x + 0.43, y + 0.13)]),
           color=tint("water", 0.25), width=5.0)
    for u, v in ((-0.32, 0.10), (-0.18, 0.16), (-0.24, -0.02), (0.18, -0.10), (0.30, -0.18), (0.32, -0.02), (0.10, -0.21)):
        for s in (-1, 0, 1):
            c.segment((x + u, y + v), (x + u + 0.022 * s, y + v + 0.07), color=GREEN, width=0.8)


@figure("e4-09-chapter-map", size=(W, H), aspect="equal",
        alt="A map with seven numbered boxes, each with a small picture. In the upper row: one, spores; two, stalks; three, "
            "the chert; four, fungi. In the lower row: five, animals; six, forests; seven, rivers and air. Arrows lead from one to "
            "two, from two to three, from three to four and to five, from five to six and from six to seven.")
def chapter_map(c):
    c.view(0, W, 0, H)
    gap = (W - 4 * BW - 0.04) / 3
    xs = [0.02 + BW / 2 + k * (BW + gap) for k in range(4)]
    yu, yl = H - BH / 2 - 0.02, BH / 2 + 0.02
    items = [(xs[0], yu, "1  spores", spores), (xs[1], yu, "2  stalks", stalk), (xs[2], yu, "3  chert", chert), (xs[3], yu, "4  fungi", fungus)]
    lo = [(xs[1], yl, "5  animals", beast), (xs[2], yl, "6  forests", forest), (xs[3], yl, "7  rivers, air", river)]
    for x, y, name, icon in items + lo:
        c.rounded_rect(x - BW / 2, y - BH / 2, x + BW / 2, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
        icon(c, x, y + 0.12)
        c.text((x, y - 0.40), name, pos="center")
    e = 0.03
    for i in (0, 1, 2):
        c.arrow((xs[i] + BW / 2 + e, yu), (xs[i + 1] - BW / 2 - e, yu), color="ink", width=1.0)
    for i in (1, 2):
        c.arrow((xs[i] + BW / 2 + e, yl), (xs[i + 1] - BW / 2 - e, yl), color="ink", width=1.0)
    c.arrow((xs[2] - 0.42, yu - BH / 2 - e), (xs[1] + 0.42, yl + BH / 2 + e), color="ink", width=1.0)
