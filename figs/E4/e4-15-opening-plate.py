"""E4, Chapter 15, fig:e4-15-opening-plate (index.md). A woolly mammoth on Wrangel Island, from the side. The outline follows the
heights of skeletons in Larramendi (2016): about 2.9 m at the shoulder. The coat and the place are restored."""

import numpy as np

from _e4_15 import GRASS, SEA, bar, curve, mammoth, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.3
GROUND = 0.62


@figure("e4-15-opening-plate", size=(W, H), aspect="equal",
        alt="A drawing of a woolly mammoth from the side on a cold plain with low grass, a strip of sea and hills with patches of snow behind it. It has a high rounded head, a hump over the"
            " shoulders, a back that slopes to a short tail, small ears, two long curved tusks and long hair that hangs below the belly. A bar shows one metre, about a third of its height.")
def plate(c):
    c.view(0, W, 0, H)
    rs = np.random.RandomState(4)
    c.polygon([(0, 1.3), (W, 1.3), (W, H), (0, H)], fill=tint("water", 0.93), color=None)
    # hills on the far side of the water, with snow
    ridge = curve([(-0.1, 1.50), (0.4, 1.72), (0.8, 1.66), (1.2, 1.84), (1.7, 1.70), (2.3, 1.78), (2.9, 1.68), (3.4, 1.78), (3.9, 1.98), (4.4, 1.78), (4.9, 1.86), (5.5, 1.66)])
    c.polygon([*ridge, (5.5, 1.45), (-0.1, 1.45)], fill=tint("ink", 0.78), color="muted", width=0.6)
    for x, y, a in ((0.42, 1.655, 0.11), (1.19, 1.76, 0.14), (3.88, 1.89, 0.15), (4.88, 1.79, 0.12), (4.2, 1.72, 0.08), (0.95, 1.63, 0.07)):
        c.polygon(curve([(x - a, y - 0.05), (x - 0.4 * a, y + 0.02), (x, y + 0.045), (x + 0.5 * a, y + 0.0), (x + a, y - 0.06), (x + 0.3 * a, y - 0.03), (x - 0.2 * a, y - 0.07)], closed=True), fill="white", color=None)
    c.polygon([(0, 1.24), (W, 1.24), (W, 1.5), (0, 1.5)], fill=SEA, color=None)
    for x, y, a in ((0.3, 1.40, 0.12), (4.35, 1.43, 0.14), (4.8, 1.34, 0.16), (4.0, 1.32, 0.1)):
        c.polygon(curve([(x - a, y), (x - 0.5 * a, y + 0.03), (x + 0.2 * a, y + 0.025), (x + a, y), (x, y - 0.015)], closed=True), fill="white", color=tint("water", 0.4), width=0.4)
    c.polygon([*curve([(-0.1, 1.26), (0.8, 1.22), (1.8, 1.27), (3.0, 1.23), (4.2, 1.26), (5.5, 1.21)]), (5.5, 0), (-0.1, 0)], fill=GRASS, color="muted", width=0.5)
    # tufts, larger near the reader
    tufts = sorted([(rs.uniform(0, W), rs.uniform(0.05, 1.18)) for _ in range(170)], key=lambda p: -p[1])
    tufts = [p for p in tufts if not (4.2 < p[0] < 4.9 and 1.0 < p[1] < 1.2)]
    back = [p for p in tufts if p[1] >= GROUND]
    front = [p for p in tufts if p[1] < GROUND]

    def tuft(x, y):
        h = 0.05 + 0.10 * (1.2 - y)
        for d in (-0.6, -0.2, 0.15, 0.55):
            c.spline([(x + 0.12 * d * h, y), (x + 0.45 * d * h, y + 0.6 * h), (x + d * h, y + h * (1 - 0.3 * abs(d)))], color=tint("wall", 0.05 if y < GROUND else 0.25), width=0.55)

    for p in back:
        tuft(*p)
    c.polygon(curve([(1.0, GROUND - 0.02), (1.9, GROUND - 0.07), (3.2, GROUND - 0.05), (3.5, GROUND), (2.2, GROUND + 0.05)], closed=True), fill=tint("wall", 0.25), color=None)
    mammoth(c, 1.28, GROUND, 2.12)
    for p in front:
        if not (3.95 < p[0] < 5.0 and 0.1 < p[1] < 0.62):
            tuft(*p)
    bar(c, 4.1, 0.45, 2.12 / 2.9, "one metre")
    say(c, 0.72, 2.75, ["woolly", "mammoth"])
    say(c, 4.55, 1.12, "grass")
    say(c, 0.8, 1.37, "sea")
