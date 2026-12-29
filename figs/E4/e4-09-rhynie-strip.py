"""E4, Chapter 9, fig:e4-09-rhynie-strip. How a hot spring keeps a plant. Schematic, not to scale.

The steps and the times of panels 2 and 3 follow the experiment of Channing and Edwards (2003) in a hot spring of
Yellowstone: first films on the walls by 30 days, a solid framework by 330 days. Panels 1 and 4 follow Channing (2018)."""
import math
import random

from _e4_09 import GREEN, Stems, ell, smooth, w

from bhb.figlib import figure, tint

PANELS = 4
W, H = w(1), 2.0
SIL = "series2"


def walls(c, k):
    """Nine cells with silica: k = 1 a film on the walls, k = 2 filled."""
    for i in range(3):
        for j in range(3):
            x, y = -0.56 + 0.375 * i, -0.47 + 0.375 * j
            c.rounded_rect(x, y, x + 0.365, y + 0.365, 0.06, color=GREEN, width=1.6,
                           fill=tint("water", 0.80) if k == 1 else tint(SIL, 0.55))
            n = 11
            for q in range(4 * n if k == 1 else 0):
                s, m = q // n, 0.055 + 0.255 * (q % n) / (n - 1)
                px, py = ((m, 0.038), (0.327, m), (m, 0.327), (0.038, m))[s]
                c.circle((x + px, y + py), 0.0135, color=None, width=0, fill=SIL, n=12)
            if k == 2:
                rng = random.Random(10 * i + j)
                for _ in range(9):
                    c.circle((x + rng.uniform(0.07, 0.295), y + rng.uniform(0.07, 0.295)), rng.uniform(0.012, 0.026),
                             color=SIL, width=0.5, fill=tint(SIL, 0.25), n=14)


@figure("e4-09-rhynie-strip", size=(W, H), aspect="equal", panels=PANELS, cols=4,
        alt="Four drawings with the numbers one to four. One: warm water with dots of dissolved silica stands around three green "
            "stalks. Two: nine plant cells enlarged, with a line of silica grains along the inside of each wall. Three: the "
            "same cells are full of silica and keep their shape. Four: a block of grey rock in which cut stalks show as round "
            "and long sections with their cells.")
def strip(a, b, c, d):
    for n, k in enumerate((a, b, c, d), 1):
        k.view(-0.64, 0.64, -0.60, 0.98)
        k.circle((-0.50, 0.85), 0.115, color="ink", width=0.8, fill="white")
        k.text((-0.50, 0.85), str(n), pos="center")
    rng = random.Random(2)
    a.polygon([(-0.62, -0.58), (0.62, -0.58), (0.62, -0.36), (-0.62, -0.32)], fill=tint("wall", 0.55), color=None, width=0)
    for x, h in ((-0.28, 1.05), (0.08, 1.15), (0.40, 0.95)):
        st = Stems(a, width=0.7)
        st.fork(x, -0.40, 90 + rng.uniform(-4, 4), 0.62 * h, 0.062, 1, 16, rng,
                lambda p, g: ell(a, (p[0], p[1] + 0.03), 0.06, 0.038, g, fill=tint("rna", 0.45), color="rna", width=0.6), shrink=0.62)
        st.draw()
    top = smooth([(-0.62, 0.30), (-0.3, 0.34), (0.1, 0.29), (0.62, 0.34)])
    a.polygon([(-0.62, -0.34), *top, (0.62, -0.36)], fill=tint("water", 0.55), color=None, width=0, opacity=0.45)
    a.path(top, color="water", width=1.0)
    for _ in range(46):
        a.circle((rng.uniform(-0.58, 0.58), rng.uniform(-0.28, 0.24)), 0.015, color=None, width=0, fill=SIL, n=12)
    walls(b, 1)
    walls(c, 2)
    d.polygon([(-0.60, -0.50), (0.20, -0.56), (0.60, -0.40), (0.57, 0.40), (0.10, 0.62), (-0.52, 0.52)],
              fill=tint("muted", 0.55), color="muted", width=1.0)
    for x, y, r in ((-0.36, 0.30, 0.10), (0.02, 0.38, 0.085), (0.36, 0.20, 0.11), (-0.12, 0.10, 0.12), (0.18, -0.08, 0.09)):
        d.circle((x, y), r, color=GREEN, width=1.0, fill=tint(SIL, 0.72))
        for i in range(7):
            t = 2 * math.pi * i / 7
            d.circle((x + 0.66 * r * math.cos(t), y + 0.66 * r * math.sin(t)), 0.20 * r, color=GREEN, width=0.4, fill="white", n=16)
        d.circle((x, y), 0.26 * r, color=GREEN, width=0.6, fill=GREEN, n=20)
    for (x, y), L, g in (((-0.48, -0.16), 0.50, 6), ((-0.30, -0.38), 0.66, 4)):
        q = math.radians(g)
        u, v = (math.cos(q), math.sin(q)), (-math.sin(q), math.cos(q))
        P = lambda s, t: (x + s * u[0] + t * v[0], y + s * u[1] + t * v[1])
        d.polygon([P(0, -0.06), P(L, -0.06), P(L, 0.06), P(0, 0.06)], fill=tint(SIL, 0.72), color=GREEN, width=1.0)
        d.segment(P(0, 0.0), P(L, 0.0), color=GREEN, width=1.4)
        for i in range(1, 8):
            d.segment(P(L * i / 8, -0.06), P(L * i / 8, 0.06), color=GREEN, width=0.4)
    a.caption = "flood"
    b.caption = "30 days"
    c.caption = "330 days"
    d.caption = "chert"
