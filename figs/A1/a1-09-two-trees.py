"""A1, Chapter 9, fig:a1-09-two-trees (section 2). An older tree by the body plan and a tree from genes, for the same animals."""

from _a1_09 import GREY, bear, beetle, earthworm, hair_worm, head, mud_dragon, priapulid, s_worm, say, snail, velvet_worm, w
from bhb.figlib import figure

W, H = w(1), 3.45
STEP = 0.335


def icon(c, name, x, y):
    if name == "roundworm":
        s_worm(c, x, y, 0.42, wide=0.09)
    elif name == "horsehair worm":
        hair_worm(c, x, y, 0.42, width=1.0)
    elif name == "earthworm":
        earthworm(c, x, y, 0.46)
    elif name == "snail":
        snail(c, x, y, 0.36)
    elif name == "beetle":
        beetle(c, x - 0.03, y, 0.34)
    elif name == "velvet worm":
        velvet_worm(c, x - 0.03, y + 0.01, 0.42, pairs=9, arch=0.0)
    elif name == "priapulid":
        priapulid(c, x + 0.03, y, 0.40, rough=False, angle=-90)
    elif name == "mud dragon":
        mud_dragon(c, x, y, 0.40, spines=False, width=0.35)
    elif name == "water bear":
        bear(c, x, y + 0.03, 0.36, fill=GREY, edge=GREY, claws=False, eye=False, folds=False)


@figure("a1-09-two-trees", size=(W, H), aspect="equal",
        alt="Two trees side by side. In the older tree a roundworm branches off first, then a snail, and an earthworm and a beetle stand together at the end. In the tree "
            "from genes the earthworm and the snail stand together. A second branch, marked as animals that shed a cuticle, holds five lines: a priapulid, a mud dragon, "
            "a pair of a roundworm and a horsehair worm, a water bear drawn with a dashed line, and a pair of a velvet worm and a beetle.")
def two_trees(c):
    c.view(0, W, 0, H)

    def run(pts, color="ink", width=1.3, **kw):
        c.path(pts, color=color, width=width, **kw)

    def leaf(name, x, y):
        icon(c, name, x + 0.27, y)
        say(c, x + 0.54, y, name, pos="right")

    # left: rings first
    head(c, 0.95, H - 0.12, "older tree")
    x, y = 0.64, {"roundworm": 2.62, "snail": 2.12, "earthworm": 1.62, "beetle": 1.12}
    for name, v in y.items():
        leaf(name, x + 0.02, v)
    n1, n2, n3 = (0.16, 2.06), (0.31, 1.745), (0.47, 1.37)
    run([(0.03, n1[1]), n1])
    run([(x, y["roundworm"]), (n1[0], y["roundworm"]), (n1[0], n2[1]), n2])
    run([(x, y["snail"]), (n2[0], y["snail"]), (n2[0], n3[1]), n3])
    run([(x, y["earthworm"]), (n3[0], y["earthworm"]), (n3[0], y["beetle"]), (x, y["beetle"])])
    c.segment((2.07, 0.10), (2.07, H - 0.10), color="light", width=0.8)
    # right: genes
    x0 = 2.12
    head(c, x0 + 1.55, H - 0.12, "tree from genes")
    x = x0 + 1.56
    names = ["earthworm", "snail", "priapulid", "mud dragon", "roundworm", "horsehair worm", "water bear", "velvet worm", "beetle"]
    y = {n: H - 0.45 - STEP * k for k, n in enumerate(names)}
    for name, v in y.items():
        leaf(name, x + 0.02, v)

    def mid(a, b):
        return (y[a] + y[b]) / 2

    root = (x0 + 0.20, 2.10)
    up = (x0 + 1.18, mid("earthworm", "snail"))
    node = (x0 + 0.92, y["roundworm"] - 0.10)
    run([(x0 + 0.05, root[1]), root])
    run([up, (root[0], up[1]), (root[0], node[1]), node])
    run([(x, y["earthworm"]), (up[0], y["earthworm"]), (up[0], y["snail"]), (x, y["snail"])])
    a = dict(color="accent", width=1.6)
    pair = x0 + 1.32
    run([(root[0], node[1]), node], **a)
    for n in ("priapulid", "mud dragon"):
        run([node, (x - 0.10, y[n]), (x, y[n])], **a)
    for p, q in (("roundworm", "horsehair worm"), ("velvet worm", "beetle")):
        run([node, (pair, mid(p, q))], **a)
        run([(x, y[p]), (pair, y[p]), (pair, y[q]), (x, y[q])], **a)
    run([node, (x - 0.10, y["water bear"]), (x, y["water bear"])], dash="dashed", **a)
    c.circle(node, 0.05, fill="accent", color=None)
    for k, words in enumerate(("animals", "that shed", "a cuticle")):
        say(c, x0 + 0.52, node[1] - 0.17 - 0.17 * k, words, color="accent")
