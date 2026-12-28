"""F12, Chapter 6, fig:f12-06-summary (summary.md). The way of a leaf: it falls, is softened, is chewed, and goes to the air and to the roots."""

from _f12_06 import BROWN, DARK, GOLD, LEAF, SKY, SOIL, THREAD, TOPSOIL, WATER, crumbs, leaf, line, mushroom, rect, say, threads, tint, tree, w, woodlouse, worm
from bhb.figlib import figure

W, H = w(1), 3.5
G = 1.52


@figure("f12-06-summary", size=(W, H), aspect="equal",
        alt="A garden cut open, with a tree at the left. Beside it leaves fall. One leaf on the ground is soft, with pale spots, a mushroom beside it and threads below it. The next is chewed, with a woodlouse and a worm. From it one arrow goes up to the air, with the words carbon dioxide, and one goes through the soil to the roots of the tree, with the word minerals.")
def draw(c):
    c.view(0, W, 0, H)
    rect(c, 0, G, W, H, tint(SKY, 0.45))
    rect(c, 0, 0.02, W, G, SOIL)
    rect(c, 0, 0.62, W, G, TOPSOIL)
    crumbs(c, 0.05, W - 0.05, 0.66, G - 0.06, 60, 21)
    tree(c, 0.95, G - 0.02, 1.95, 0.72, wide=0.12, fill=LEAF)
    for pts, k in ((((0.88, G), (0.62, 1.28), (0.30, 1.10)), 3.6), (((0.95, G), (0.98, 1.12), (0.88, 0.80)), 3.6), (((1.03, G), (1.26, 1.26), (1.62, 1.08)), 3.2)):
        line(c, *pts, color=BROWN, width=k)
    leaf(c, (1.98, 2.72), 230, 0.34, fill=GOLD, veins=3)
    leaf(c, (2.10, 2.20), 290, 0.34, fill=GOLD, veins=3)
    # softened
    for x, a, k in ((2.44, 255, 1), (2.86, 285, 2), (2.50, 225, 3)):
        threads(c, (x, G - 0.02), a, 0.22, k, depth=3, color=THREAD, width=1.1, floor=0.80, ceil=G - 0.05, x0=2.1, x1=3.2)
    mushroom(c, 2.44, G - 0.01, 0.40)
    leaf(c, (3.28, G + 0.07), 176, 0.62, fill=BROWN, state="soft")
    # chewed
    leaf(c, (3.72, G + 0.08), 6, 0.80, fill=BROWN, state="holed", ground=tint(SKY, 0.45))
    woodlouse(c, (4.92, G + 0.12), 0.36, 184)
    worm(c, ((3.72, 1.22), (3.94, 1.14), (4.18, 1.24), (4.42, 1.14), (4.62, 1.20)), wide=0.10)
    # the arrows: to the air and to the roots
    c.spline([(3.95, 1.98), (3.80, 2.40), (3.98, 2.82)], color=WATER, width=2.6, arrow="->")
    c.spline([(3.55, 0.92), (2.80, 0.76), (1.90, 0.78), (1.50, 0.94)], color=DARK, width=2.6, arrow="->")
    say(c, 2.60, 3.10, "falls")
    c.path([(2.40, 3.02), (2.06, 2.80)], color="ink", width=0.6)
    say(c, 2.86, 2.14, "softened")
    say(c, 4.70, 2.00, "chewed")
    say(c, 4.10, 3.02, "carbon dioxide")
    say(c, 2.60, 0.42, "minerals for the roots")
