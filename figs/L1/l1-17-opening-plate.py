"""L1, Chapter 17, fig:l1-17-opening-plate (index.md). One city street at midnight. Our own drawing."""

from _l1_17 import ASPHALT, CODE, GLOW, NIGHT, WALL, ant, box, cone, house, lamp, moth, owl, rat, stars, tint, tree, w, words  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.35
G = 0.62           # the height of the pavement


@figure("l1-17-opening-plate", size=(W, H), aspect="equal",
        alt="A city street at night: a house with some lit windows and a line of ants at its foot, a street lamp with a cone of light and five moths, a street tree, and a church tower"
            " with an owl. One rat stands beside a dustbin near the house and one below the tree.")
def opening_plate(c):
    c.view(0, W, 0, H)
    box(c, 0, W, G, H, NIGHT, edge=None)
    stars(c, [(1.75, 3.12), (2.05, 2.75), (2.72, 3.18), (3.3, 2.95), (3.62, 3.2), (3.95, 2.5), (5.05, 2.62), (5.12, 1.8), (4.02, 1.75), (1.62, 2.35)])
    box(c, 0, W, 0.30, G, ASPHALT, edge=None)
    house(c, 0.12, 1.30, G, 2.15, floors=3, wide=2, lit=((1, 0), (2, 1)), wall=tint("ink", 0.88))
    hx, hy = lamp(c, 2.05, G, 1.72, arm=0.34)
    cone(c, hx, hy, G, 0.62)
    lamp(c, 2.05, G, 1.72, arm=0.34)
    for x, y, t in ((2.20, 2.02, 40), (2.60, 1.98, -60), (2.32, 1.72, 10), (2.52, 2.52, 160), (2.80, 2.33, -110)):
        moth(c, x, y, 0.21, t)
    tree(c, 3.42, G, 1.55)
    # the church tower
    box(c, 4.18, 4.92, G, 2.45, tint("ink", 0.88), width=0.9)
    c.polygon([(4.12, 2.45), (4.98, 2.45), (4.55, 3.22)], fill=tint("ink", 0.45), color="ink", width=0.9)
    arch = [(4.34, 1.62), (4.76, 1.62), (4.76, 2.02), (4.70, 2.16), (4.55, 2.22), (4.40, 2.16), (4.34, 2.02)]
    c.polygon(arch, fill=tint("ink", 0.15), color="ink", width=0.9)
    owl(c, 4.55, 1.64, 0.46)
    box(c, 4.42, 4.68, G, 1.10, tint("ink", 0.55))
    # the dustbin, the rats and the ants
    c.polygon([(1.42, G), (1.68, G), (1.72, G + 0.36), (1.38, G + 0.36)], fill=tint("ink", 0.5), color="ink", width=0.8)
    c.polygon([(1.35, G + 0.36), (1.75, G + 0.36), (1.68, G + 0.44), (1.42, G + 0.44)], fill=tint("ink", 0.35), color="ink", width=0.8)
    rat(c, 2.02, G - 0.12, 0.40, flip=-1)
    rat(c, 3.62, G - 0.12, 0.40)
    for k in range(8):
        ant(c, 0.20 + 0.155 * k, G - 0.10, 0.055, 0)
    # the words
    for x, a in ((0.72, "ants"), (2.02, "rat"), (3.62, "rat")):
        words(c, x, 0.17, a)
    words(c, 1.62, 2.62, "lamp")
    c.segment((1.80, 2.55), (1.98, 2.36), color="ink", width=0.6)
    words(c, 3.10, 2.72, "moths")
    c.segment((2.96, 2.62), (2.86, 2.42), color="ink", width=0.6)
    words(c, 3.80, 1.00, "tree")
    words(c, 4.02, 2.12, "owl")
    c.segment((4.14, 2.09), (4.42, 1.96), color="ink", width=0.6)
