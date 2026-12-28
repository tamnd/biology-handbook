"""A1, Chapter 8, fig:a1-08-summary (summary.md). The ring, the worms, the crown."""


from _a1_08 import GREY, PALE, SHADE, earthworm, head, lamp_above, leech, oval, ragworm, say, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.45
EDGES = [(0.02, 1.74), (1.82, 3.54), (3.62, W - 0.02)]


def ring(c, x):
    y = 1.42
    c.polygon(oval(x - 0.62, y, 0.12, 0.14), fill=SHADE, color="ink", width=0.8)
    for m in (1, -1):
        c.path([(x - 0.70, y + m * 0.06), (x - 0.80, y + m * 0.19)], color="ink", width=0.9)
    u = x - 0.52
    for h in (0.17, 0.17, 0.16, 0.15, 0.13):
        for m in (1, -1):
            c.path([(u + 0.09, y + m * h), (u + 0.09, y + m * (h + 0.06))], color="ink", width=0.9)
        c.rounded_rect(u, y - h, u + 0.18, y + h, 0.04, fill=PALE, color="ink", width=0.8)
        u += 0.18
    c.polygon([(u, y - 0.115), (u + 0.12, y - 0.115), (u + 0.12, y + 0.115), (u, y + 0.115)], fill=SHADE, color="ink", width=0.8)
    for v in (-0.105, -0.045, 0.015):
        c.segment((u, y + v), (u + 0.12, y + v + 0.09), color="accent", width=1.1)
    c.polygon([*[(u + 0.12, y - 0.10)], *(sh.spline([(u + 0.12, y - 0.10), (u + 0.24, y - 0.06), (u + 0.27, y), (u + 0.24, y + 0.06), (u + 0.12, y + 0.10)], 6))], fill=GREY, color="ink", width=0.8)
    c.arrow((x - 0.62, 0.96), (x + 0.62, 0.96), width=1.4)
    say(c, x - 0.80, 0.76, "old", pos="right")
    say(c, x + 0.80, 0.76, "young", pos="left")
    c.path([(u + 0.06, y + 0.12), (u + 0.06, y + 0.36)], color="ink", width=0.6)
    say(c, x + 0.80, y + 0.46, "growth zone", pos="left")
    say(c, x, 0.34, "new rings")
    say(c, x, 0.16, "at the rear")


def worms(c, x):
    ys = (1.90, 1.48, 1.06, 0.64)
    t = x + 0.06
    a = (x - 0.18, (ys[2] + ys[3]) / 2)
    b = (x - 0.42, (ys[1] + a[1]) / 2)
    r = (x - 0.66, (ys[0] + b[1]) / 2)
    for n, k1, k2 in ((r, (t, ys[0]), b), (b, (t, ys[1]), a), (a, (t, ys[2]), (t, ys[3]))):
        c.segment((n[0], k1[1]), (n[0], k2[1]), width=1.1)
        for q in (k1, k2):
            c.segment((n[0], q[1]), q, width=1.1)
    c.segment((x - 0.78, r[1]), r, width=1.1)
    ragworm(c, x + 0.44, ys[0], 0.62)
    peacock(c, x + 0.42, ys[1])
    earthworm(c, x + 0.44, ys[2], 0.64)
    leech(c, x + 0.44, ys[3], 0.56)
    say(c, x, 0.34, "earthworm and leech")
    say(c, x, 0.16, "are neighbours")


def peacock(c, x, y):
    c.rounded_rect(x - 0.32, y - 0.045, x + 0.06, y + 0.045, 0.02, fill="white", color=GREY, width=1.0)
    c.path([(x - 0.27, y), (x + 0.10, y)], color=GREY, width=2.6)
    for v in (-0.16, -0.11, -0.05, 0.05, 0.11, 0.16):
        c.path([(x + 0.10, y), (x + 0.32 - abs(v) * 0.4, y + v)], color=GREY, width=1.0)


def crown(c, x):
    s = 0.88
    y = 1.70
    c.path([(x - 0.70, y), (x - 0.40, y)], color="ink", width=2.6)
    c.polygon(lamp_above(s) + [x + 0.02, y], fill=PALE, color="ink", width=0.9)
    c.path([(x - 0.52, y), (x + 0.62, y)], color="accent", width=1.6, dash="dashed")
    say(c, x, 1.22, "lamp shell")
    y = 0.78
    for m in (1, -1):
        v = sh.spline([(0.0, -0.36), (0.13, -0.24), (0.24, -0.02), (0.22, 0.18), (0.11, 0.32), (0.03, 0.34), (0.05, 0.27), (0.0, 0.25)], 8) * 0.72
        c.polygon(v * [m, 1] + [x, y], fill=PALE, color="ink", width=0.9)
    c.path([(x, y - 0.36), (x, y + 0.34)], color="accent", width=1.6, dash="dashed")
    say(c, x + 0.24, y, "clam", pos="right")
    say(c, x, 0.16, "where the mirror is")


@figure("a1-08-summary", size=(W, H), aspect="equal",
        alt="Three panels. The ring: a worm with a head, five rings, a hatched growth zone and an end piece, with an arrow from old to young. The worms: a small tree "
            "with ragworm, peacock worm, earthworm and leech, where earthworm and leech are nearest to each other. The crown: a lamp shell with its mirror across "
            "the valves and a clam with its mirror between the valves.")
def summary(c):
    c.view(0, W, 0, H)
    for (x0, x1), name, draw in zip(EDGES, ("The ring", "The worms", "The crown"), (ring, worms, crown), strict=True):
        c.rounded_rect(x0, 0.02, x1, H - 0.02, 0.08, color="muted", width=0.8, fill="white")
        head(c, (x0 + x1) / 2, H - 0.16, name)
        draw(c, (x0 + x1) / 2)
