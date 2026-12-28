"""F12, Chapter 4, fig:f12-04-opening-plate (index.md). A dinner table from the side: a fish, two bowls, a pot of rice, greens and oil, and a cat."""

from _f12_04 import BLUE, GOLD, GREEN, SLATE, STARCH, WOOD, bowl, closed, fish, heap, leafy, line, oval, put, rect, tint, w

from bhb.figlib import figure

W, H = w(1), 3.2
TOP = 1.08


@figure("f12-04-opening-plate", size=(W, H), aspect="equal",
        alt="A dinner table from the side under a lamp: a whole fish on a dish, two full bowls with chopsticks, a steaming pot of rice, a dish of greens and a small bottle of oil. A cat on a chair looks at the fish.")
def draw(c):
    c.view(0, W, 0, H)
    rect(c, 0, 0.10, W, H, tint(GOLD, 0.93))
    rect(c, 0, 0, W, 0.10, tint(WOOD, 0.55))
    # the lamp and its light
    x = 3.05
    c.polygon([(x - 0.36, 2.48), (x + 0.36, 2.48), (x + 1.55, TOP), (x - 1.55, TOP)], fill=tint(GOLD, 0.80), color=None)
    c.path([(x, H), (x, 2.82)], color="ink", width=1.4)
    c.polygon(oval(x, 2.47, 0.11), fill=STARCH, color="ink", width=0.8)
    c.polygon([(x - 0.12, 2.82), (x + 0.12, 2.82), (x + 0.40, 2.48), (x - 0.40, 2.48)], fill=tint(BLUE, 0.35), color="ink", width=1.0)
    # the table
    wood = tint(WOOD, 0.40)
    for a in (1.52, 4.96):
        rect(c, a, 0.04, a + 0.12, TOP - 0.12, wood, "ink", 0.9)
    rect(c, 1.46, TOP - 0.26, 5.14, TOP - 0.12, tint(WOOD, 0.55), "ink", 0.8)
    rect(c, 1.32, TOP - 0.12, W - 0.05, TOP, wood, "ink", 1.0)
    # the chair and the cat
    chair = tint(WOOD, 0.22)
    rect(c, 0.16, 0.04, 0.26, 1.62, chair, "ink", 0.8)
    rect(c, 0.88, 0.04, 0.98, 0.60, chair, "ink", 0.8)
    rect(c, 0.12, 0.58, 1.04, 0.68, chair, "ink", 0.8)
    fur, dark = tint("#C98A3C", 0.30), tint("#C98A3C", 0.02)
    line(c, (0.42, 0.74), (0.28, 0.60), (0.33, 0.40), (0.50, 0.32), (0.56, 0.42), width=8.0, color="ink")
    line(c, (0.42, 0.74), (0.28, 0.60), (0.33, 0.40), (0.50, 0.32), (0.56, 0.42), width=6.2, color=fur)
    q = put(0.64, 0.68, 1.0)
    c.polygon(q(closed((-0.26, 0.02), (-0.27, 0.22), (-0.16, 0.46), (0.00, 0.62), (0.16, 0.60), (0.20, 0.40), (0.19, 0.20), (0.22, 0.02), (0.0, 0.0))), fill=fur, color="ink", width=1.0)
    line(c, *q([(-0.12, 0.02), (-0.02, 0.16), (-0.10, 0.27)]), width=0.9)
    line(c, *q([(0.09, 0.02), (0.08, 0.25)]), width=0.8)
    for y in (0.36, 0.46, 0.27):
        line(c, *q([(-0.225 + (y - 0.27) * 0.45, y + 0.02), (-0.10, y)]), color=dark, width=2.0)
    hx, hy = 0.12, 0.76
    for pts in ([(-0.17, 0.08), (-0.13, 0.27), (0.0, 0.17)], [(0.01, 0.17), (0.11, 0.28), (0.14, 0.09)]):
        c.polygon(q([(hx + a, hy + b) for a, b in pts]), fill=fur, color="ink", width=0.9)
    c.polygon(q(closed((hx - 0.19, hy), (hx - 0.12, hy + 0.15), (hx + 0.04, hy + 0.17), (hx + 0.15, hy + 0.09), (hx + 0.215, hy - 0.02), (hx + 0.19, hy - 0.08), (hx + 0.05, hy - 0.15), (hx - 0.12, hy - 0.13))), fill=fur, color="ink", width=1.0)
    c.polygon(q(oval(hx + 0.095, hy + 0.035, 0.028, 0.036, 20)), fill="white", color="ink", width=0.7)
    c.polygon(q(oval(hx + 0.108, hy + 0.033, 0.010, 0.027, 14)), fill="ink", color=None)
    c.polygon(q(oval(hx + 0.208, hy - 0.022, 0.014, 0.012, 12)), fill="ink", color=None)
    line(c, *q([(hx + 0.19, hy - 0.065), (hx + 0.14, hy - 0.075)]), width=0.8)
    for d in (-0.02, 0.02):
        c.path(q([(hx + 0.15, hy - 0.05), (hx + 0.31, hy - 0.05 + 1.8 * d)]), color="ink", width=0.5)
    # the fish on its dish
    c.polygon([(1.62, TOP), (2.30, TOP), (2.52, TOP + 0.10), (1.40, TOP + 0.10)], fill="white", color="ink", width=0.9)
    c.polygon(oval(1.96, TOP + 0.10, 0.56, 0.055), fill=tint(SLATE, 0.85), color="ink", width=0.9)
    fish(c, put(1.95, TOP + 0.255, 0.98))
    # bowls with chopsticks
    for bx, key in ((2.80, 1), (4.10, 2)):
        bowl(c, bx, TOP, 0.46, key)
        for d in (0.0, 0.055):
            c.path([(bx - 0.24 + d, TOP + 0.285), (bx + 0.34 + d, TOP + 0.36)], color="ink", width=2.6)
            c.path([(bx - 0.24 + d, TOP + 0.285), (bx + 0.34 + d, TOP + 0.36)], color=tint(WOOD, 0.05), width=1.4)
    # the pot of rice
    px = 3.45
    heap(c, px, TOP + 0.50, 0.36, 0.14, 5, n=30, size=0.055)
    steel = tint(SLATE, 0.50)
    for m in (1, -1):
        c.polygon([(px + m * 0.40, TOP + 0.40), (px + m * 0.50, TOP + 0.40), (px + m * 0.50, TOP + 0.33), (px + m * 0.40, TOP + 0.33)], fill=tint(SLATE, 0.10), color="ink", width=0.8)
    c.polygon([(px - 0.36, TOP), (px + 0.36, TOP), (px + 0.41, TOP + 0.05), (px + 0.41, TOP + 0.50), (px - 0.41, TOP + 0.50), (px - 0.41, TOP + 0.05)], fill=steel, color="ink", width=1.0)
    rect(c, px - 0.44, TOP + 0.48, px + 0.44, TOP + 0.54, tint(SLATE, 0.25), "ink", 0.8)
    for u in (-0.18, 0.02, 0.21):
        line(c, (px + u, TOP + 0.72), (px + u + 0.06, TOP + 0.84), (px + u - 0.04, TOP + 0.98), (px + u + 0.04, TOP + 1.12), color=tint(SLATE, 0.30), width=1.3)
    # the greens and the oil
    for i, (gx, gy, a, s) in enumerate(((4.52, 0.10, 58, 0.30), (4.60, 0.10, 100, 0.34), (4.78, 0.10, 82, 0.36), (4.90, 0.10, 124, 0.32), (4.46, 0.09, 24, 0.36), (4.94, 0.09, 156, 0.36), (4.62, 0.08, 40, 0.30))):
        leafy(c, gx, TOP + gy, s, a, tint(GREEN, 0.25 + 0.13 * (i % 3)))
    c.polygon([(4.56, TOP), (4.86, TOP), (5.02, TOP + 0.14), (4.40, TOP + 0.14)], fill="white", color="ink", width=1.0)
    bx = 5.13
    c.polygon([(bx - 0.065, TOP), (bx + 0.065, TOP), (bx + 0.065, TOP + 0.24), (bx + 0.025, TOP + 0.32), (bx + 0.025, TOP + 0.42), (bx - 0.025, TOP + 0.42), (bx - 0.025, TOP + 0.32), (bx - 0.065, TOP + 0.24)], fill="white", color=None)
    rect(c, bx - 0.065, TOP, bx + 0.065, TOP + 0.19, STARCH)
    c.polygon([(bx - 0.065, TOP), (bx + 0.065, TOP), (bx + 0.065, TOP + 0.24), (bx + 0.025, TOP + 0.32), (bx + 0.025, TOP + 0.42), (bx - 0.025, TOP + 0.42), (bx - 0.025, TOP + 0.32), (bx - 0.065, TOP + 0.24)], color="ink", width=0.9)
    rect(c, bx - 0.032, TOP + 0.41, bx + 0.032, TOP + 0.47, tint(WOOD, 0.1), "ink", 0.7)
