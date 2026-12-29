"""M2, Chapter 13, fig:m2-13-summary. The chapter on one page."""

import math

from _m2_13 import bar, bend, bird, dog, drop, goldfish, inch, nitro
from _m2_map import coin
from bhb.figlib import figure


@figure(
    "m2-13-summary",
    size=(5.35, 2.95),
    alt=(
        "Amino acids lead to glutamate. Two arrows, ammonium with a full disc and aspartate with a striped one, go to a"
        " ring marked 4 ATP, and urea leaves with both discs. On the right a fish, a dog and a bird with a big, a small"
        " and no drop of water, and with no, some and more coins."
    ))
def summary(c):
    inch(c)
    c.text((-0.06, 2.72), "amino acids", pos="right", gap=0)
    for k, n in enumerate((3, 4, 6)):
        _, e, _ = bar(c, 0.0, 2.46 - 0.24 * k, n, 1, step=0.09)
    c.arrow((0.36, 1.82), (0.36, 1.42), width=1.2)
    bar(c, 0.06, 1.26, 5, 1)
    c.text((0.34, 1.05), "glutamate")
    # two doors
    x, y, r = 2.22, 1.26, 0.42
    nitro(c, (1.24, 1.98))
    c.text((1.24, 2.16), "ammonium")
    nitro(c, (1.10, 0.54), True)
    bar(c, 1.25, 0.54, 4, step=0.09)
    c.text((1.3, 0.34), "aspartate")
    bend(c, (0.76, 1.42), (1.10, 1.86), 0.05, width=1.2)
    bend(c, (0.72, 0.92), (0.96, 0.62), -0.03, width=1.2)
    bend(c, (1.38, 1.92), (1.92, 1.62), 0.04, width=1.2)
    bend(c, (1.66, 0.62), (1.92, 0.90), -0.04, width=1.2)
    for k in range(5):
        a = 90 - 72 * k
        t = [math.radians(a - 12 - 48 * i / 12) for i in range(13)]
        c.path([(x + r * math.cos(u), y + r * math.sin(u)) for u in t], arrow="->", width=1.4)
        u = math.radians(a)
        c.circle((x + r * math.cos(u), y + r * math.sin(u)), 0.035, n=20, fill="ink", width=0.3)
    coin(c, (x, y + 0.13), r=0.09, word=None)
    c.text((x, y - 0.09), "4 ATP")
    c.arrow((2.72, 1.26), (2.98, 1.26), width=1.2)
    c.segment((3.1, 1.26), (3.3, 1.26), width=1.0, layer=2)
    nitro(c, (3.1, 1.26))
    nitro(c, (3.32, 1.26), True)
    c.text((3.21, 1.05), "urea")
    # what each one pays
    c.segment((3.56, 0.1), (3.56, 2.5), color="light", width=0.9)
    c.text((4.44, 2.72), "water")
    c.text((4.98, 2.72), "ATP")
    for yy, d, n in ((2.16, 0.17, 0), (1.3, 0.09, 2), (0.42, 0.0, 3)):
        if d:
            drop(c, 4.44, yy - 0.35 * d, d)
        else:
            c.segment((4.36, yy), (4.52, yy), color="muted", width=1.4)
        for k in range(n):
            coin(c, (4.98, yy - 0.09 * (n - 1) + 0.18 * k), word=None)
        if not n:
            c.segment((4.9, yy), (5.06, yy), color="muted", width=1.4)
    goldfish(c, (3.98, 2.16), 0.5)
    dog(c, (3.9, 1.06), 0.42)
    bird(c, (3.94, 0.16), 0.5)
