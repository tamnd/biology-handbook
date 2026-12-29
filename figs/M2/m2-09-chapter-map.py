"""M2, Chapter 9, fig:m2-09-chapter-map. The place on the map of the volume, and the seven stops."""

from _m2_09 import ENZ, HOT, MARK, SUGAR, Part, clockwise, drop, hexagon, inch, lines, moon, tint, tree
from _m2_map import coin, metabolic_map
from bhb.figlib import figure


def night(p):
    moon(p, (-0.07, 0.08), 0.12)
    drop(p, (0.09, -0.11), 0.09, layer=MARK)


def detours(p):
    p.segment((0.0, -0.24), (0.0, 0.24), width=1.2, color=SUGAR)
    for y in (0.15, 0.0, -0.15):
        p.spline([(0.0, y - 0.06), (0.10, y - 0.05), (0.14, y), (0.10, y + 0.05), (0.0, y + 0.06)], color=HOT, width=1.1)


def price(p):
    p.segment((0.0, -0.2), (0.0, 0.12), width=1.1)
    p.segment((-0.1, -0.2), (0.1, -0.2), width=1.4)
    p.segment((-0.18, 0.05), (0.18, 0.17), width=1.1)
    for x, y, n in ((-0.17, -0.05, 2), (0.17, 0.07, 1)):
        p.path([(x - 0.08, y - 0.04), (x + 0.08, y - 0.04)], width=1.1)
        p.segment((x, y - 0.04), (x, y + 0.1), width=0.6)
        for k in range(n):
            coin(p, (x + (k - (n - 1) / 2) * 0.09, y + 0.005), 3, r=0.04, word=None)


def grove(p):
    tree(p, (0, 0), 0.25, tiers=4, core=0.05, rings=False, width=0.9)


def cutadd(p):
    for k in range(3):
        hexagon(p, (-0.23 + 0.11 * k, 0.0), 0.055)
    hexagon(p, (0.17, 0.16), 0.055, fill=tint(HOT, 0.45))
    hexagon(p, (0.17, -0.16), 0.055, fill=tint(HOT, 0.45))
    p.path([(0.06, 0.03), (0.15, 0.10)], width=0.9, arrow="->")
    p.path([(0.15, -0.10), (0.06, -0.03)], width=0.9, arrow="->")


def round_trip(p):
    clockwise(p, (0, 0), 0.16, 0.16, 142, 50, arrow="->", width=1.1)
    clockwise(p, (0, 0), 0.16, 0.16, -38, -130, arrow="->", width=1.1)
    p.circle((-0.16, 0), 0.075, fill=tint("#9A4B2B", 0.5), color="ink", width=0.7, layer=MARK)
    p.spline([(0.16, 0.12), (0.21, 0.0), (0.16, -0.12), (0.11, 0.0)], closed=True, fill=tint("#B91C1C", 0.6), color="ink",
             width=0.7, layer=MARK)


def saliva(p):
    p.path([(-0.12, -0.16), (0.12, -0.16), (0.15, 0.02), (-0.15, 0.02)], closed=True, color=SUGAR, width=0.4,
           fill=tint(SUGAR, 0.55))
    p.path([(-0.17, 0.12), (-0.12, -0.16), (0.12, -0.16), (0.17, 0.12)], width=1.1)
    p.spline([(0.0, 0.24), (0.035, 0.15), (0.0, 0.11), (-0.035, 0.15)], closed=True, color="ink", width=0.7,
             fill=tint("water", 0.6))


STOPS = [("A night", night), ("Three|detours", detours), ("The price", price), ("A tree", grove),
         ("Cut|and add", cutadd), ("Round|trip", round_trip), ("Your|saliva", saliva)]


@figure("m2-09-chapter-map", size=(5.29, 2.35),
        alt="Left, the small map of metabolism with the path between pyruvate, glucose and glycogen in colour. Right,"
            " seven round pictures joined by arrows: a moon and a drop, a road with three loops, coins on a scale, a"
            " branched tree, a chain with a unit that leaves and one that comes, two shapes in a ring, a cup.")
def draw(c):
    inch(c)
    metabolic_map(c, lit=9, at=(0.0, 0.62), width=1.4)
    r, xs, ys = 0.31, (2.05, 2.97, 3.89, 4.81), (1.70, 0.52)
    spots = [(x, ys[0]) for x in xs] + [(x, ys[1]) for x in xs[:3]]
    for i, ((x, y), (title, icon)) in enumerate(zip(spots, STOPS, strict=True)):
        c.circle((x, y), r, color=ENZ if i == 6 else "ink", width=1.0)
        icon(Part(c, (x, y)))
        lines(c, (x, y - r - 0.05), title, pos="below", gap=0)
        if i and i != 4:
            c.arrow((x - 0.92 + r + 0.03, y), (x - r - 0.03, y), color="muted", width=0.9)
    y = 1.0
    c.path([(xs[3] + r + 0.02, ys[0]), (5.22, ys[0]), (5.22, y), (1.62, y), (1.62, ys[1]), (xs[0] - r - 0.03, ys[1])],
           color="muted", width=0.9, arrow="->")
