"""L1, Chapter 10, fig:l1-10-opening-plate (index.md). A buffalo in the stubble with its company, two of them in windows."""

from _l1_10 import CODE, SOIL, bee, buffalo, egret, flower, fluke, grass, lead, lines, microbe, roots, say, threads, tint, w, window  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.55
G = 0.80


@figure("l1-10-opening-plate", size=(W, H), aspect="equal",
        alt="A water buffalo stands in stubble, head to the right, and a white egret walks at its front feet. A window at its belly shows round cells with hairs among straw, a window at its"
            " liver shows a flat leaf-shaped worm. At the right a flower with a bee, and threads on its roots in the soil.")
def plate(c):
    c.view(0, W, 0, H)
    # soil of the bund, cut open
    c.polygon([(4.05, 0.05), (4.05, G), (4.35, G + 0.12), (5.05, G + 0.12), (W - 0.02, G + 0.04), (W - 0.02, 0.05)], fill=SOIL, color=None)
    c.path([(0.05, G), (4.05, G), (4.35, G + 0.12), (5.05, G + 0.12), (W - 0.02, G + 0.04)], color="ink", width=1.0)
    for k, x in enumerate([0.12, 0.30, 0.47, 0.66, 1.30, 1.47, 1.64, 1.81, 2.98, 3.16, 3.82, 3.98]):
        for d in (-0.03, 0.0, 0.03):
            c.segment((x + d * 0.5, G), (x + d, G + 0.10 + 0.02 * (k % 3)), color=tint("membrane", 0.15), width=0.9)
    buffalo(c, 1.95, G, 2.45)
    egret(c, 3.42, G, 0.62)
    # windows
    lead(c, (0.95, 2.62), (1.85, 1.62))
    c.circle((1.85, 1.62), 0.03, fill="ink", color=None)
    window(c, 0.66, 2.98, 0.50)
    for a, b, d in (((0.30, 2.80), (0.62, 2.62), 0), ((0.42, 3.36), (0.94, 3.20), 0), ((0.80, 2.90), (1.06, 2.76), 0)):
        c.segment(a, b, color=tint("membrane", 0.15), width=2.6)
    for x, y, s, an in ((0.42, 3.08, 0.30, 20), (0.72, 3.06, 0.32, -25), (0.94, 3.05, 0.24, 60), (0.62, 2.76, 0.26, 190), (0.86, 2.70, 0.22, 150), (0.34, 2.93, 0.20, 100)):
        microbe(c, x, y, s, an)
    lines(c, 1.24, 3.22, ["microbes in", "the stomach"], pos="right")
    lead(c, (2.72, 2.66), (2.36, 1.72))
    c.circle((2.36, 1.72), 0.03, fill="ink", color=None)
    window(c, 2.86, 3.04, 0.41)
    fluke(c, 2.86, 3.04, 0.68, 20)
    lines(c, 3.34, 3.22, ["fluke in", "the liver"], pos="right")
    say(c, 3.42, G - 0.16, "egret")
    # the flower of the bund
    roots(c, 4.72, G + 0.12, 0.72, width=1.6)
    threads(c, 4.72, G + 0.12, 0.72, reach=0.36, width=0.7)
    flower(c, 4.72, G + 0.12, 1.02, r=0.17)
    bee(c, 4.66, 2.34, 0.44)
    say(c, 4.68, 2.76, "bee")
    lines(c, 3.86, 0.42, ["fungus", "on the root"], pos="left")
    lead(c, (3.90, 0.36), (4.36, 0.44))
