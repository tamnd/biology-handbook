"""P1, Chapter 15, fig:p1-15-three-grasses (02-rice-wheat-and-maize-side-by-side.md). Three staple grasses on one
scale, with a one metre bar at the left: rice in water, wheat a little lower, and a tall maize with a tassel."""

import numpy as np

from _p1_15 import blade, head, say, tuft_roots, w, GREEN, GREY, STRAW, WATER
from bhb.figlib import figure, tint

W, H = w(1), 3.55
SOIL = 0.66
SCALE = 0.98                     # drawing units for one metre

ALT = ("Three grass plants on one scale, a one metre bar at the left. (a) Rice: thin stems, narrow leaves, loose "
       "hanging ears, in shallow water, about 1 metre high. (b) Wheat: stiff stems, each with one dense upright ear, a "
       "little lower. (c) Maize: one thick stem about 2.3 metres high, broad leaves in two rows, a branched tassel at "
       "the top, one ear at half height. All three have tufted roots.")


def stem(c, p0, p1, width, fill=GREEN):
    c.spline([p0, ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2), p1], color=fill, width=width, cap="round")


def rice(c, xc):
    tuft_roots(c, xc, SOIL, 0.42, n=8)
    # a shallow film of water at the base
    c.polygon([(xc - 0.46, SOIL), (xc + 0.46, SOIL), (xc + 0.46, SOIL + 0.07), (xc - 0.46, SOIL + 0.07)],
              fill=tint(WATER, 0.4), color=None)
    for u in (-0.26, -0.09, 0.09, 0.26):
        top = (xc + u * 1.7, SOIL + SCALE * (0.92 + 0.08 * (1 - abs(u))))
        stem(c, (xc + u * 0.2, SOIL), top, 1.2)
        # a loose ear that arches over and hangs from the tip
        px0, py0 = top
        c.spline([(px0, py0), (px0 + 0.06, py0 + 0.06), (px0 + 0.15, py0 - 0.02),
                  (px0 + 0.18, py0 - 0.22)], color=STRAW, width=1.0, cap="round")
        for t in np.linspace(0, 1, 6):
            pxx = px0 + 0.03 + 0.15 * np.sin(t * 1.2)
            pyy = py0 + 0.05 - 0.27 * t
            c.circle((pxx, pyy), 0.021, fill=STRAW, color="ink", width=0.4)
    # two narrow leaves arching up from the clump
    for sgn in (-1, 1):
        c.spline([(xc + sgn * 0.05, SOIL + 0.06), (xc + sgn * 0.30, SOIL + 0.52),
                  (xc + sgn * 0.46, SOIL + 0.82)], color=GREEN, width=1.8, cap="round")


def wheat(c, xc):
    tuft_roots(c, xc, SOIL, 0.40, n=8)
    for u in (-0.20, 0.0, 0.20):
        top = (xc + u * 0.95, SOIL + SCALE * 0.57)
        stem(c, (xc + u * 0.3, SOIL), top, 1.3, fill=tint(GREEN, 0.15))
        # one dense upright ear
        ey0 = top[1]
        ex = top[0]
        c.rounded_rect(ex - 0.042, ey0, ex + 0.042, ey0 + 0.24, 0.035, fill=STRAW, color="ink", width=0.6)
        for k in range(4):
            yy = ey0 + 0.03 + k * 0.06
            c.segment((ex - 0.042, yy), (ex - 0.10, yy + 0.045), color="ink", width=0.4)
            c.segment((ex + 0.042, yy), (ex + 0.10, yy + 0.045), color="ink", width=0.4)
        # a couple of awns at the very top
        for dx in (-0.03, 0.0, 0.03):
            c.segment((ex + dx, ey0 + 0.24), (ex + dx * 2.2, ey0 + 0.34), color="ink", width=0.4)
    for sgn in (-1, 1):
        c.spline([(xc + sgn * 0.05, SOIL + 0.06), (xc + sgn * 0.20, SOIL + 0.34),
                  (xc + sgn * 0.28, SOIL + 0.52)], color=tint(GREEN, 0.1), width=1.6, cap="round")


def maize(c, xc):
    tuft_roots(c, xc, SOIL, 0.46, n=9)
    top = SOIL + SCALE * 2.16
    stem(c, (xc, SOIL), (xc, top - 0.22), 2.4)
    # broad leaves in two rows
    for k, hy in enumerate(np.linspace(0.72, 1.95, 5)):
        side = 1 if k % 2 == 0 else -1
        ang = -22 if side > 0 else 202
        blade(c, xc + side * 0.04, SOIL + SCALE * hy, 0.66 - 0.04 * k, angle=ang, droop=0.12, width=0.8, broad=0.95)
    # one ear with silk at half height
    ey = SOIL + SCALE * 1.00
    c.polygon(sh_oval(xc + 0.13, ey, 0.085, 0.26), fill=tint(GREEN, 0.12), color="ink", width=0.7)
    for hx in (-0.03, 0.03):
        c.spline([(xc + 0.13 + hx, ey - 0.22), (xc + 0.13 + hx, ey + 0.22)], color=tint(GREEN, 0.4), width=0.4)
    for dx in (-0.02, 0.02, 0.06):
        c.spline([(xc + 0.13 + dx, ey + 0.24), (xc + 0.21 + dx, ey + 0.36), (xc + 0.29 + dx, ey + 0.42)],
                 color=STRAW, width=0.6, cap="round")
    # the branched tassel at the top
    ta = top - 0.22
    for dx in (-0.16, -0.07, 0.02, 0.11, 0.20):
        c.spline([(xc, ta), (xc + dx * 0.5, ta + 0.16), (xc + dx, ta + 0.36)], color=STRAW, width=0.8, cap="round")


def sh_oval(x, y, a, b):
    t = np.linspace(0, 2 * np.pi, 40)
    return np.column_stack([x + a * np.cos(t), y + b * np.sin(t)])


@figure("p1-15-three-grasses", size=(W, H), aspect="equal", alt=ALT)
def three_grasses(c):
    c.view(0, W, 0, H)
    c.segment((0.12, SOIL), (W - 0.12, SOIL), color=GREY, width=1.0)
    # the one metre bar
    xb = 0.34
    c.segment((xb, SOIL), (xb, SOIL + SCALE), color="ink", width=1.4)
    for yy in (SOIL, SOIL + SCALE):
        c.segment((xb - 0.07, yy), (xb + 0.07, yy), color="ink", width=1.4)
    say(c, xb + 0.11, SOIL + SCALE / 2, "1 m", pos="right")

    rice(c, 1.28)
    wheat(c, 2.70)
    maize(c, 4.05)

    head(c, 1.28, H - 0.14, "(a)")
    head(c, 2.70, H - 0.14, "(b)")
    head(c, 4.05, H - 0.14, "(c)")
