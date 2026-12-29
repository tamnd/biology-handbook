"""B1, Chapter 2, fig:b1-02-potato-and-broth (section 3). The same three microbes on a potato and in a glass of broth."""

import math

from _b1_02 import BROTH, FAINT, PALE, ball, coil, grains, head, oval, rod, say, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.45


def bug(c, k, x, y, s=1.0, angle=0.0):
    if k == 0:
        rod(c, x, y, 0.13 * s, 0.05 * s, angle)
    elif k == 1:
        ball(c, x, y, 0.036 * s)
    else:
        coil(c, x, y, 0.16 * s, 0.05 * s, angle, width=1.2)


def falling(c, x):
    for k, (d, h) in enumerate(((-0.55, 2.80), (0.0, 2.90), (0.55, 2.78))):
        grains(c, [(x + d, h)], 0.20, color=PALE, seed=k)
        bug(c, k, x + d, h, 1.0, 20)
        c.arrow((x + d, h - 0.14), (x + d, h - 0.42), color="muted", width=0.9)


@figure("b1-02-potato-and-broth", size=(W, H), aspect="equal",
        alt="Two scenes start with the same three grains of dust, each with a microbe of another kind: a rod, a sphere and a spiral. Left, they fall on the cut face "
            "of a potato, and later there are three separate round spots, each filled with one kind. Right, they fall into a glass of broth, and later the three "
            "kinds are mixed everywhere.")
def scenes(c):
    c.view(0, W, 0, H)
    L, R = 1.30, 3.98
    c.path([(W / 2, 0.15), (W / 2, H - 0.10)], color="light", width=0.8)
    head(c, L, H - 0.14, "on a potato")
    head(c, R, H - 0.14, "in a broth")
    falling(c, L)
    falling(c, R)
    # the potato
    rs = sh.rng("potato", 2)
    skin = sh.blob(1.14, 0.80, rough=0.05, rs=rs, n=90)
    c.polygon(skin + (L, 1.36), fill=PALE, color="ink", width=1.0)
    c.polygon(sh.offset(skin, -0.07) + (L, 1.36), fill="white", color="muted", width=0.7)
    for k, (x, y) in enumerate(((-0.58, 1.42), (0.04, 1.12), (0.60, 1.52))):
        c.circle((L + x, y), 0.29, fill=FAINT, color="ink", width=0.8)
        rs = sh.rng("spot", k)
        pts = [(0.0, 0.0)] + [(0.105 * math.cos(t), 0.105 * math.sin(t)) for t in (0.3, 1.35, 2.4, 3.45, 4.5, 5.55)] + [(0.215 * math.cos(t), 0.215 * math.sin(t)) for t in [0.1 + 0.571 * i for i in range(11)]]
        if k:
            for a, b in pts:
                bug(c, k, L + x + a, y + b, 0.95 if k == 1 else 0.68, 25)
        else:
            for a, b in ((-0.15, 0.13), (0.01, 0.17), (0.15, 0.10), (-0.18, 0.02), (-0.02, 0.04), (0.15, -0.02), (-0.12, -0.10), (0.03, -0.09), (0.0, -0.21), (0.15, -0.14)):
                bug(c, 0, L + x + a, y + b, 0.95, 25)
    # the glass
    x0, x1, y0, y1 = R - 0.72, R + 0.72, 0.60, 2.20
    c.polygon([(x0 + 0.02, y0 + 0.02), (x1 - 0.02, y0 + 0.02), (x1 - 0.02, 1.92), (x0 + 0.02, 1.92)], fill=BROTH, color=None)
    c.path([(x0 + 0.02, 1.92), (x1 - 0.02, 1.92)], color="accent", width=0.8)
    c.path([(x0 - 0.06, y1 + 0.02), (x0, y1 - 0.05), (x0, y0 + 0.06), (x0 + 0.06, y0), (x1 - 0.06, y0), (x1, y0 + 0.06), (x1, y1 - 0.05), (x1 + 0.06, y1 + 0.02)], color="ink", width=1.1)
    rs = sh.rng("mix", 3)
    done = []
    kinds = [2] * 11 + [0] * 13 + [1] * 13
    for k in kinds:
        for _ in range(3000):
            p = (rs.uniform(x0 + 0.12, x1 - 0.12), rs.uniform(y0 + 0.11, 1.82))
            if all(math.dist(p, q) > (0.165 if 2 in (k, j) else 0.145) for q, j in done):
                done.append((p, k))
                bug(c, k, *p, 1.0, rs.uniform(0, 180))
                break
    say(c, L, 0.26, "each spot one kind")
    say(c, R, 0.26, "all kinds everywhere")
