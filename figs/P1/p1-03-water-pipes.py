"""P1, Chapter 3, fig:p1-03-water-pipes (section 4). Three tracheids and four vessel elements at one scale, each with an enlarged part. Lengths and widths in micrometres."""

import numpy as np

from _p1_03 import WATER, XYLEM, box, lead, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.55
K = 0.0039                                          # inches for one micrometre
TW, TL = 11.5 * K, 424 * K                          # a tracheid of a coconut shell
VW, VL = 28 * K, 200 * K                            # an element of a vessel of a young sugar maple
WALL = tint("series1", 0.45)


def tracheid(x, y, long, wide, tip):
    """An upright spindle with its middle at (x, y)."""
    t = np.linspace(-0.5, 0.5, 61) * long
    r = wide / 2 * np.clip((long / 2 - np.abs(t)) / tip, 0, 1) ** 0.6
    return np.vstack([np.stack([x + r, y + t], axis=1), np.stack([x - r, y + t], axis=1)[::-1]])


def pits(c, x, ys, a, b, width):
    for y in ys:
        c.polygon(sh.blob(a, b, 0, n=16) + (x, y), fill="white", color="series1", width=width)


@figure("p1-03-water-pipes", size=(W, H), aspect="equal",
        alt="Two groups of upright pipes at one scale, with a scale bar of 100 micrometres, and a round window beside each group that enlarges one place. Panel a: three "
            "slender tracheids with pointed closed ends that overlap. In the window two of them lie side by side, with oval pits in the wall between them, and a "
            "thin arrow goes up inside one, crosses through a pit, and goes up inside the next. Panel b: a wider vessel made of four elements, one on another. In the "
            "window the wall between two elements has a wide opening, and a thin arrow runs straight up through it.")
def pipes(c):
    c.view(0, W, 0, H)
    say(c, 0.02, H - 0.12, "(a)", pos="right")
    say(c, 2.86, H - 0.12, "(b)", pos="right")
    # tracheids at the true scale
    x0, low, step = 0.62, 0.10, 0.86
    for k in range(3):
        x = x0 + (k % 2) * TW * 1.02
        q = tracheid(x, low + TL / 2 + k * step, TL, TW, 0.16)
        c.polygon(q, fill=WALL, color="series1", width=0.5)
        ys = np.arange(low + 0.12 + k * step, low + TL - 0.10 + k * step, 0.055)
        c.stipple(np.stack([np.full(len(ys), x), ys], axis=1), 0.013, color="white", layer=2)
    # the scale bar
    c.segment((0.16, 0.12), (0.16, 0.12 + 100 * K), color="ink", width=2.0)
    say(c, 0.02, 0.70, "100 µm", pos="right")
    # the window on the overlap
    X, Y, R = 1.82, 1.98, 0.76
    spot = (x0 + TW / 2, low + 1.5 * step + TL / 2 - step / 2 + 0.05)
    c.circle(spot, 0.09, color="ink", width=0.7)
    for m in (1, -1):
        c.path([(spot[0] + 0.02, spot[1] + m * 0.088), (X - 0.12, Y + m * R * 0.985)], color="muted", width=0.6)
    disc = sh.blob(R, R, 0, n=96) + (X, Y)
    c.polygon(disc, fill="white", color=None)
    wide, wall = 0.46, 0.055
    for m in (-1, 1):
        # the left one ends above, the right one ends below
        y = np.linspace(-1.1, 1.1, 90)
        u = np.clip((0.80 + m * y) / 1.1, 0.0, 1.0)
        end = np.sqrt(1 - (1 - u) ** 2.4)
        a, b = np.full(90, X), X + m * wide * np.maximum(end, 0.001)
        outer = np.vstack([np.stack([a, Y + y], axis=1), np.stack([b, Y + y], axis=1)[::-1]])
        i = X + m * np.maximum(wide * end - wall, wall)
        ok = wide * end > 2.0 * wall
        inner = np.vstack([np.stack([a[ok] + m * wall, Y + y[ok]], axis=1), np.stack([i[ok], Y + y[ok]], axis=1)[::-1]])
        c.shapes([outer], fill=WALL, color="series1", width=0.8, layer=2, spline=False, clip=disc)
        c.shapes([inner], fill=WATER, color="series1", width=0.8, layer=2, spline=False, clip=disc)
        for yy in (-0.42, -0.21, 0.0, 0.21, 0.42):
            if m == 1 and yy < -0.3 or m == -1 and yy > 0.3:
                continue
            c.polygon(sh.blob(0.040, 0.026, 0, n=16) + (X + m * (wide * 0.70), Y + yy + 0.06 * m), fill="white", color="series1", width=0.7)
    for yy in (-0.21, 0.0, 0.21):
        c.polygon(box(X - wall - 0.012, Y + yy - 0.030, X + wall + 0.012, Y + yy + 0.030), fill=WATER, color=None)
        for s in (1, -1):
            c.segment((X - wall, Y + yy + s * 0.030), (X + wall, Y + yy + s * 0.030), color="series1", width=0.8)
        c.segment((X, Y + yy - 0.03), (X, Y + yy + 0.03), color="series1", width=0.5)
    c.spline([(X - 0.19, Y - 0.62), (X - 0.19, Y - 0.20), (X - 0.14, Y - 0.03), (X, Y), (X + 0.14, Y + 0.04), (X + 0.19, Y + 0.22), (X + 0.19, Y + 0.60)], color="ink", width=1.2, arrow="->")
    c.polygon(disc, color="ink", width=1.0)
    say(c, X, 0.92, "through pits")
    # the vessel at the true scale
    x = 3.18
    for k in range(4):
        y0, y1 = low + k * VL, low + (k + 1) * VL
        q = sh.spline([(x - VW / 2 * 0.90, y0), (x - VW / 2, y0 + VL / 2), (x - VW / 2 * 0.90, y1)], 8)
        c.polygon(np.vstack([q, (q * [-1, 1] + [2 * x, 0])[::-1]]), fill=WALL, color="series1", width=0.6)
        g = [(x + dx * VW * 0.27, yy) for i, yy in enumerate(np.arange(y0 + 0.06, y1 - 0.04, 0.045)) for dx in ((-1, 1) if i % 2 else (0,))]
        c.stipple(g, 0.013, color="white", layer=2)
    # the window on the joint
    X = 4.44
    spot = (x, low + 2 * VL + 0.0)
    c.circle(spot, 0.11, color="ink", width=0.7)
    for m in (1, -1):
        c.path([(spot[0] + 0.03, spot[1] + m * 0.106), (X - 0.12, Y + m * R * 0.985)], color="muted", width=0.6)
    disc = sh.blob(R, R, 0, n=96) + (X, Y)
    c.polygon(disc, fill="white", color=None)
    half, wall = 0.50, 0.07
    y = np.linspace(-1, 1, 81)
    r = half + 0.05 * np.minimum(np.abs(y) / 0.5, 1) ** 1.2
    for m in (-1, 1):
        c.shapes([np.vstack([np.stack([X + m * r, Y + y], axis=1), np.stack([X + m * (r - wall), Y + y], axis=1)[::-1]])], fill=WALL, color="series1", width=0.8, layer=2, spline=False, clip=disc)
    c.shapes([np.vstack([np.stack([X + (r - wall), Y + y], axis=1), np.stack([X - (r - wall), Y + y], axis=1)[::-1]])], fill=WATER, color=None, layer=2, spline=False, clip=disc)
    for m in (-1, 1):
        rim = sh.spline([(X + m * (half - 0.055), Y + 0.05), (X + m * 0.36, Y + 0.02), (X + m * 0.32, Y), (X + m * 0.36, Y - 0.02), (X + m * (half - 0.055), Y - 0.05)], 6)
        c.polygon(rim, fill=WALL, color="series1", width=0.8)
        for yy in (-0.44, -0.29, -0.14, 0.14, 0.29, 0.44):
            c.polygon(sh.blob(0.042, 0.024, 0, n=16) + (X + m * 0.29, Y + yy), fill="white", color="series1", width=0.7)
    c.arrow((X, Y - 0.62), (X, Y + 0.62), color="ink", width=1.2)
    c.polygon(disc, color="ink", width=1.0)
    say(c, X, 0.92, "through open ends")
