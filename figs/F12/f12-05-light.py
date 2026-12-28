"""F12, Chapter 5, fig:f12-05-light. A room to scale (0.62 inches for each metre) and the light of three places in Singapore on one scale.

Each bar ends in the middle between the lowest and the highest reading of Lanca and co-workers (2019): open field 11,080 to 18,176 lux, under a tree
5,556 to 7,876, room with a window and a lamp 112 to 156."""

from _f12_05 import LEAF, LEAF2, SKY, SUN, WALL, leaf, oval, pot, rect, say, tint, w

from bhb.figlib import figure

W, H = w(1), 3.5
M = 0.62                      # inches for each metre
X0, Y0 = 1.02, 1.52           # the foot of the glass wall on the floor
LOW, HIGH = 0.95, 2.20        # the window, metres above the floor
WOOD = tint("#8A6A48", 0.45)
BARS = [("open field", (11080 + 18176) / 2, "14,600"), ("under a tree", (5556 + 7876) / 2, "6,700"), ("room with window", (112 + 156) / 2, "134")]


def at(x, y):
    return X0 + M * x, Y0 + M * y


def plant(c, x, y):
    r = pot(c, x, y, top=0.20, base=0.14, high=0.17, rim=0.045, saucer=False)
    for a, s in ((150, 0.17), (30, 0.17), (118, 0.21), (62, 0.21), (90, 0.23)):
        leaf(c, (x, r - 0.01), a, s, fill=LEAF if a % 60 else LEAF2, form=[(0, 0), (0.4, 0.05), (0.62, 0.24), (0.85, 0.16), (1, 0)], width=0.5, veins=0)
    return x, r + 0.12


@figure("f12-05-light", size=(W, H), aspect="equal",
        alt="Top: a room cut open from the side, with a window on the left and three pots. From each pot a wedge opens to the window: wide at the sill, narrow in the middle, thin at the back wall. Bottom: three bars on one scale for light in lux. Open field 14,600, under a tree 6,700, room with window 134. The bar of the room is a thin line.")
def draw(c):
    c.view(0, W, 0, H)
    top = Y0 + 2.6 * M
    rect(c, 0, Y0 - 0.10, X0, top + 0.10, SKY)
    for x, y, a, b in ((0.30, 2.80, 0.17, 0.10), (0.48, 2.84, 0.18, 0.14), (0.64, 2.79, 0.14, 0.09), (0.46, 2.76, 0.30, 0.07)):
        c.polygon(oval(x, y, a, b), fill="white", color=None)
    rect(c, X0, Y0, X0 + 6.4 * M, top, tint("#E9DFCB", 0.45))
    # the wedges of light, from the crown of each plant to the edges of the window
    places = [(0.24, LOW + 0.02), (3.0, 0.72), (5.95, 0.72)]
    eyes = [(at(x, y)[0], at(x, y)[1] + 0.29) for x, y in places]
    a, b = at(0, LOW), at(0, HIGH)
    for e, k in zip(eyes[::-1], (0.45, 0.62, 0.20), strict=True):
        c.polygon([e, a, b], fill=tint(SUN, k), color=None, opacity=0.75)
        c.path([a, e, b], color=tint(SUN, 0.0), width=0.8)
    # walls, floor and ceiling
    rect(c, X0 - 0.10, Y0 - 0.10, X0 + 6.4 * M + 0.10, Y0, WALL, "ink", 0.8)
    rect(c, X0 - 0.10, top, X0 + 6.4 * M + 0.10, top + 0.10, WALL, "ink", 0.8)
    rect(c, X0 + 6.4 * M, Y0, X0 + 6.4 * M + 0.10, top, WALL, "ink", 0.8)
    rect(c, X0 - 0.10, Y0, X0, a[1], WALL, "ink", 0.8)
    rect(c, X0 - 0.10, b[1], X0, top, WALL, "ink", 0.8)
    rect(c, X0 - 0.06, a[1], X0 - 0.03, b[1], tint("#2493B8", 0.55), "ink", 0.4)
    rect(c, X0 - 0.10, a[1] - 0.05, X0 + 0.30, a[1], WOOD, "ink", 0.7)
    for x, y in places[1:]:
        px, py = at(x, y)
        rect(c, px - 0.22, py - 0.05, px + 0.22, py, WOOD, "ink", 0.7)
        for m in (-0.17, 0.13):
            rect(c, px + m, Y0, px + m + 0.04, py - 0.05, WOOD, "ink", 0.6)
    for x, y in places:
        plant(c, *at(x, y))
    # the bars
    x0, k = 1.62, 2.75 / 14628
    for j, (name, v, words) in enumerate(BARS):
        y = 0.98 - 0.33 * j
        rect(c, x0, y - 0.11, x0 + k * v, y + 0.11, SUN)
        say(c, x0 - 0.08, y, name, pos="left", gap=0)
        say(c, x0 + k * v + 0.08, y, words + (" lux" if j == 0 else ""), pos="right", gap=0)
    c.path([(x0, 0.14), (x0, 1.16)], color="ink", width=0.9)
