"""P1, Chapter 1, fig:p1-01-bean-strip (section 6). A bean from the dry seed to its first leaf with three leaflets."""

from _p1_01 import HEART, LEAF, SOIL, STEM, YELLOW, YOUNG, bean_seed, blade, line, root, say, seed_leaves, sh, taper, three, w
from bhb.figlib import figure

W, H = w(1), 3.0
G = 1.42                                     # the soil line
X = (0.30, 0.86, 1.42, 2.02, 2.76, 3.62, 4.66)
DAYS = (0, 1, 3, 6, 9, 12, 18)


@figure("p1-01-bean-strip", size=(W, H), aspect="equal",
        alt="Seven drawings of one bean in a row on one soil line, with the days below. Day 0: a dry seed in the soil. Day 1: a swollen seed. Day 3: a root grows down. "
            "Day 6: the stem is a hook under the soil line. Day 9: two thick seed leaves stand above the soil. Day 12: two single heart-shaped leaves stand opposite "
            "each other. Day 18: the first leaf with three leaflets is open, the seed leaves are gone, and the roots are branched.")
def strip(c):
    c.view(0, W, 0, H)
    c.polygon([(0.02, 0.34), (W - 0.02, 0.34), (W - 0.02, G), (0.02, G)], fill=SOIL, color=None)
    c.segment((0.02, G), (W - 0.02, G), color="ink", width=1.2)
    y = G - 0.26
    bean_seed(c, X[0], y, 0.23)
    bean_seed(c, X[1], y, 0.32)
    # day 3: a root out of the seed
    taper(c, [(X[2] + 0.04, y - 0.02), (X[2] + 0.13, y - 0.03), (X[2] + 0.17, y - 0.16), (X[2] + 0.13, y - 0.46)], 0.062, fill="white")
    bean_seed(c, X[2] - 0.05, y, 0.32)
    # day 6: the hook
    x = X[3]
    root(c, x + 0.06, y - 0.12, 0.52, side=4, wide=0.055, seed="d6", spread=0.42, fill="white")
    p = sh.spline([(x + 0.06, y - 0.14), (x + 0.09, y + 0.06), (x + 0.04, G - 0.07), (x - 0.08, G - 0.10), (x - 0.12, y - 0.02)], 14)
    c.polygon(sh.tube(p, 0.065), fill=YELLOW, color="ink", width=0.7)
    bean_seed(c, x - 0.13, y - 0.12, 0.31, angle=82)
    # day 9: seed leaves above the soil
    x = X[4]
    root(c, x, G - 0.02, 0.76, side=6, wide=0.06, seed="d9", spread=0.40, fill="white")
    line(c, (x, G - 0.04), (x + 0.02, G + 0.24), (x, G + 0.46), color=STEM, width=4.0)
    for m in (1, -1):
        blade(c, HEART, x, G + 0.47, 0.17, 90 + 14 * m, fill=YOUNG, veins=False)
    seed_leaves(c, x, G + 0.44, 0.31, spread=62)
    # day 12: the pair of single leaves
    x = X[5]
    root(c, x, G - 0.02, 0.86, side=8, wide=0.065, seed="d12", spread=0.42, fill="white")
    line(c, (x, G - 0.04), (x + 0.015, G + 0.40), (x, G + 0.86), color=STEM, width=4.0)
    seed_leaves(c, x, G + 0.42, 0.20, spread=70, fill=SOIL)
    for m in (1, -1):
        e = (x + m * 0.10, G + 0.93)
        line(c, (x, G + 0.86), e, color=STEM, width=2.0)
        blade(c, HEART, *e, 0.36, 90 - m * 84, fill=LEAF)
    # day 18: the first leaf of three leaflets
    x = X[6]
    root(c, x, G - 0.02, 0.98, side=12, wide=0.07, seed="d18", spread=0.46, fill="white")
    line(c, (x, G - 0.04), (x + 0.02, G + 0.50), (x, G + 0.96), color=STEM, width=4.0)
    line(c, (x, G + 0.60), (x, G + 0.98), color=STEM, width=3.0)
    for m in (1, -1):
        e = (x + m * 0.10, G + 0.65)
        line(c, (x, G + 0.60), e, color=STEM, width=2.0)
        blade(c, HEART, *e, 0.42, 90 - m * 96, fill=LEAF)
    three(c, x, G + 0.95, 0.34, 90, stalk=0.13)
    for u, d in zip(X, DAYS, strict=True):
        say(c, u, 0.17, f"day {d}")
