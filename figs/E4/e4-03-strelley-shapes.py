"""E4, Chapter 3, fig:e4-03-strelley-shapes (02-cones-at-strelley-pool.md). Four of the seven shapes of the Strelley Pool rock on a
cut face, drawn in outline after the descriptions and measurements of Allwood and co-workers (2007). Each picture has its scale."""

import numpy as np

from _e4_03 import SAND, SAND_PALE, STONE, cone_row, oval, scale_bar, w
from bhb.figlib import figure

W, H = 2.56, 1.32
TOP = 0.26          # the room for the scale bar below the rock


def bed(c, y0, y1, n, fill=SAND_PALE):
    c.polygon([(0.05, y0), (W - 0.05, y0), (W - 0.05, y1), (0.05, y1)], fill=fill, color=None)
    for y in np.linspace(y0, y1, n):
        c.segment((0.05, y), (W - 0.05, y), color="ink", width=0.5)


@figure("e4-03-strelley-shapes", size=(w(1), 3.55), panels=4, cols=2,
        alt="Four layered shapes with scale bars: a row of small pointed bumps; two steep cones, one layer stacked far above another; layers that drape over a boulder; a row of leaning"
            " waves with steep sides.")
def shapes(a, b, d, e):
    for c in (a, b, d, e):
        c.view(0, W, 0, H)
    # (a) egg carton: 0.1 in is 1 cm; bumps 1 to 3 cm high
    bed(a, TOP, TOP + 0.2, 4)
    tops = [(0.05 + 0.4 * k + 0.2, h, 0.2) for k, h in enumerate((0.2, 0.26, 0.17, 0.28, 0.22, 0.25))]
    cone_row(a, 0.05, W - 0.05, TOP + 0.2, tops, layers=8, step=0.062, grow=0.75, fill=SAND)
    scale_bar(a, 0.05, 0.1, 0.5, "5 cm")
    a.caption = "egg carton"
    # (b) large cones: 0.03 in is 1 cm; cones 15 cm high, stacked
    bed(b, TOP, TOP + 0.08, 3)
    cone_row(b, 0.05, W - 0.05, TOP + 0.08, [(0.78, 0.45, 0.32), (1.75, 0.4, 0.3)], layers=9, step=0.056, grow=0.7, sharp=1.35, fill=SAND)
    scale_bar(b, 0.05, 0.1, 0.3, "10 cm")
    b.caption = "large cones"
    # (c) domes over a boulder: 0.02 in is 1 cm
    x = np.linspace(0.05, W - 0.05, 140)
    m, s, r = 1.22, 0.62, 0.36
    base = np.where(np.abs(x - m) < s, r * np.sqrt(np.clip(1 - ((x - m) / s) ** 2, 0, 1)), 0)
    lines = []
    for k in range(1, 9):
        g = np.exp(-0.5 * (np.arange(-30, 31) / (1.2 + 0.75 * k)) ** 2)
        soft = np.convolve(np.pad(base, 30, mode="edge"), g / g.sum(), mode="valid")
        bump = 0.022 * k / 8 * np.cos((x - m) * 14) * np.exp(-((x - m) / 0.55) ** 2)
        lines.append(np.stack([x, TOP + 0.1 + soft + 0.055 * k + bump], axis=1))
    d.polygon(list(lines[-1]) + [(W - 0.05, TOP), (0.05, TOP)], fill=SAND, color=None)
    d.polygon([(0.05, TOP), (W - 0.05, TOP), (W - 0.05, TOP + 0.1), (0.05, TOP + 0.1)], fill=STONE, color=None)
    for p in lines:
        d.path(p, color="ink", width=0.5)
    d.path(lines[-1], color="ink", width=0.8)
    stone = oval(m, TOP + 0.08, s, r)
    d.polygon([q for q in stone if q[1] >= TOP - 1e-9], fill=STONE, color="ink", width=0.9)
    d.segment((0.05, TOP), (W - 0.05, TOP), color="ink", width=0.8)
    d.path([(0.05, TOP + 0.1), (m - s + 0.01, TOP + 0.1)], color="ink", width=0.5)
    d.path([(m + s - 0.01, TOP + 0.1), (W - 0.05, TOP + 0.1)], color="ink", width=0.5)
    scale_bar(d, 0.05, 0.1, 0.4, "20 cm")
    d.caption = "domes over a boulder"
    # (d) waves: 0.1 in is 1 cm; 5 cm high, about 10 cm apart, steep on one side
    bed(e, TOP, TOP + 0.12, 3)
    crest = lambda q: np.interp(q % 1.0, [0, 0.35, 0.58, 0.66, 0.74, 1.0], [0, 0.22, 0.46, 0.48, 0.42, 0])  # noqa: E731
    u = np.linspace(0.05, W - 0.05, 260)
    rows = []
    for k in range(8):
        y = np.convolve(np.pad(crest(u + 0.1 - 0.012 * k), 5, mode="edge"), np.ones(11) / 11, mode="valid")
        rows.append(np.stack([u, TOP + 0.12 + 0.05 * k + y * (0.62 + 0.38 * k / 7)], axis=1))
    e.polygon(list(rows[-1]) + [(W - 0.05, TOP + 0.12), (0.05, TOP + 0.12)], fill=SAND, color=None)
    for k, p in enumerate(rows):
        e.path(p, color="ink", width=0.9 if k == 7 else 0.5)
    scale_bar(e, 0.05, 0.1, 0.5, "5 cm")
    e.caption = "leaning waves"
