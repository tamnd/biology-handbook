"""F12, Chapter 2, fig:f12-02-broken-walls (section 1). One cell of an apple turns brown, in four steps."""

import numpy as np

from _f12_02 import BROWN, FAINT, GREY, box, closed, enzyme, knife, lead, oval, put, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = w(1), 2.42
BAG = tint("muted", 0.80)
DOTS = [(-0.10, 0.20), (0.12, 0.24), (0.32, 0.14), (-0.18, 0.02), (0.05, 0.05), (0.26, -0.05), (-0.04, -0.13), (0.15, -0.17)]
ROOMS = [(-0.425, 0.26), (-0.425, -0.01), (-0.40, -0.28)]


def cell(c, gap=False):
    p = box(0, 0, 0.58, 0.47, 5, 96)
    c.polygon(p, fill=FAINT, color=None)
    if gap:
        c.path([q for q in p if q[1] <= 0.30 or q[0] < 0], color=None)
        top = [k for k, q in enumerate(p) if q[1] > 0.40 and -0.06 < q[0] < 0.22]
        a, b = min(top), max(top)
        c.path(np.vstack([p[b:], p[:a + 1]]), color="ink", width=2.6)
    else:
        c.polygon(p, color="ink", width=2.6)


def dot(c, x, y, fill="white"):
    c.circle((x, y), 0.038, fill=fill, color="ink", width=0.8)


def helper(c, x, y, angle=0):
    enzyme(c, put(x, y, 0.062, angle), 0.7)


def oxygen(c, x, y):
    for d in (-0.024, 0.024):
        c.circle((x + d, y), 0.028, color="accent", width=1.2)


@figure("f12-02-broken-walls", size=(W, H), aspect="equal", panels=PANELS, cols=4,
        alt="Four panels with the same apple cell. Panel a, whole: a cell with a thick wall, a large bag with pale dots, and three small rooms with dark wedge "
            "shapes. Panel b, broken: a knife cuts through the upper wall and the bag is open. Panel c, mixed: dots and wedges lie side by side, and small "
            "rings of oxygen come in from above. Panel d, brown: the dots have joined to form large brown clumps.")
def walls(a, b, d, e):
    for c in (a, b, d, e):
        c.view(-0.63, 0.63, -0.86, 1.06)
    cell(a)
    a.polygon(box(0.10, 0.03, 0.40, 0.33, 3), fill=BAG, color="ink", width=1.0)
    for p in DOTS:
        dot(a, *p)
    for x, y in ROOMS:
        a.polygon(oval(x, y, 0.105, 0.115), fill="white", color="ink", width=0.8)
        helper(a, x, y)
    say(a, 0.12, 0.72, "polyphenols")
    lead(a, (0.12, 0.62), (0.12, 0.29))
    say(a, -0.28, -0.72, "enzyme")
    lead(a, (-0.38, -0.62), (-0.40, -0.36))
    # b: the knife has cut the upper wall and the bag
    cell(b, True)
    bag = box(0.10, 0.03, 0.40, 0.33, 3)
    top = [k for k, q in enumerate(bag) if q[1] > 0.30 and -0.02 < q[0] < 0.20]
    b.polygon(bag, fill=BAG, color=None)
    b.path(np.vstack([bag[max(top):], bag[:min(top) + 1]]), color="ink", width=1.0)
    for x, y in ROOMS:
        ring = oval(x, y, 0.105, 0.115)
        b.polygon(ring, fill="white", color=None)
        b.path(ring[4:40], color="ink", width=0.8)
        helper(b, x, y)
    for p in [(-0.10, 0.20), (0.32, 0.14), (-0.18, 0.02), (0.26, -0.05), (-0.04, -0.13), (0.15, -0.17), (0.26, 0.24)]:
        dot(b, *p)
    knife(b, put(0.09, 0.56, 0.92, 90))
    # c: everything lies together, and oxygen comes in
    cell(d, True)
    for x, y in [(-0.38, 0.22), (-0.12, 0.26), (0.30, 0.22), (-0.30, -0.02), (0.02, 0.02), (0.38, -0.04), (-0.14, -0.26), (0.22, -0.26)]:
        dot(d, x, y)
    for x, y, r in [(-0.24, 0.13, 20), (0.16, 0.14, -30), (-0.40, -0.24, 60), (0.02, -0.18, 10), (0.36, -0.20, -40)]:
        helper(d, x, y, r)
    for x, y in [(0.02, 0.60), (0.20, 0.66), (0.10, 0.40), (-0.44, 0.06), (0.16, -0.06), (-0.02, 0.15)]:
        oxygen(d, x, y)
    say(d, 0.10, 0.90, "oxygen", color="accent")
    # d: large brown clumps
    cell(e, True)
    rs = sh.rng("f12-02", "clumps")
    for x, y, n in [(-0.28, 0.14, 7), (0.18, 0.02, 9), (-0.16, -0.25, 6), (0.40, 0.24, 4), (0.36, -0.28, 4)]:
        for i in range(n):
            t = 2.4 * i
            r = 0.050 * np.sqrt(i)
            e.circle((x + r * np.cos(t) + rs.uniform(-0.01, 0.01), y + r * np.sin(t)), 0.042, fill=BROWN, color="ink", width=0.6)
    for x, y, r in [(-0.44, -0.06, 20), (0.04, 0.32, -30), (0.12, -0.33, 60)]:
        helper(e, x, y, r)
    a.caption, b.caption, d.caption, e.caption = "whole", "broken", "mixed", "brown"
