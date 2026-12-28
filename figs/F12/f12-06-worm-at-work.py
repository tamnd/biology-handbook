"""F12, Chapter 6, fig:f12-06-worm-at-work (02-the-animal-that-eats-the-ground.md). (a) Lumbricus terrestris in its burrow. (b) The white line of Darwin's field:
7 inches, 178 mm, below the surface; to scale, 0.0072 inches for each millimetre."""

from _f12_06 import BROWN, DARK, RED, SOIL, TOPSOIL, cast, crumbs, grass, lead, leaf, line, rect, say, stones, tint, w, worm
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

PANELS = 2
W, H = 2.55, 3.05
G = 2.42


@figure("f12-06-worm-at-work", size=(w(1), 3.45), panels=PANELS, cols=2,
        alt="Two panels. Panel a: a worm in its upright burrow with its head at the top, a leaf half drawn into the hole, a cast of coils on the grass, and the gizzard marked in its body. Panel b: a strip of meadow with grass on top, dark soil below it and a line of white chalk pieces 18 centimetres below the surface, above reddish clay with flints.")
def draw(a, b):
    for c in (a, b):
        c.view(0, W, 0, H)
    # (a) the worm
    c = a
    rect(c, 0, 0.02, W, G, TOPSOIL)
    crumbs(c, 0.05, W - 0.05, 0.08, G - 0.08, 90, 5, keep=lambda x, y: abs(x - 1.05) > 0.22 and not (x > 1.35 and 1.10 < y < 1.85))
    line(c, (1.05, G + 0.02), (1.06, 1.6), (1.02, 0.9), (1.08, 0.22), color=tint(SOIL, 0.65), width=22)
    grass(c, 0.02, 0.80, G, 5)
    grass(c, 1.30, 1.45, G, 6)
    grass(c, 2.20, W, G, 7)
    leaf(c, (1.03, G + 0.52), -88, 0.88, fill=BROWN, veins=4, stalk=0.14)
    pts = ((1.05, 2.03), (1.09, 1.70), (0.99, 1.30), (1.10, 0.85), (1.03, 0.48), (1.06, 0.26))
    worm(c, pts, wide=0.19, saddle=0.38)
    c.polygon(sh.blob(0.075, 0.11, rough=0, n=24) + [1.08, 1.66], fill=DARK, color="ink", width=0.8)
    lead(c, (1.17, 1.66), (1.50, 1.62))
    say(c, 1.54, 1.62, "gizzard", pos="right", gap=0)
    cast(c, 1.80, G + 0.01, 0.42)
    say(c, 1.86, 2.88, "a cast")
    c.caption = "at work"
    # (b) the white line
    c = b
    k = 0.0072
    chalk = G - 178 * k
    rect(c, 0.66, 0.02, W, G, TOPSOIL)
    rect(c, 0.66, 0.02, W, chalk - 0.34, RED)
    crumbs(c, 0.70, W - 0.04, chalk + 0.12, G - 0.10, 60, 6, keep=lambda x, y: not (0.95 < x < 2.3 and (1.66 < y < 1.92 or y < chalk + 0.36)))
    line(c, (0.68, G), (1.3, G), (1.9, G), (W - 0.02, G), color="#1E6E46", width=2.4)
    grass(c, 0.68, W, G, 9, high=0.18, gap=0.045)
    rs = sh.rng("chalk", 2)
    x = 0.78
    while x < W - 0.06:
        r = rs.uniform(0.035, 0.065)
        c.polygon(sh.blob(r, r * 0.8, rough=0.08, rs=rs, n=16) + [x, chalk + rs.uniform(-0.025, 0.025)], fill="white", color="ink", width=0.6)
        x += r + rs.uniform(0.05, 0.09)
    stones(c, ((0.88, 0.30, 0.09), (2.34, 0.22, 0.10), (2.30, 0.62, 0.07), (0.92, 0.66, 0.06)), key=3)
    c.path([(0.48, G), (0.48, chalk)], color="ink", width=0.9, arrow="<->")
    c.path([(0.42, G), (0.62, G)], color="ink", width=0.7)
    c.path([(0.42, chalk), (0.62, chalk)], color="ink", width=0.7)
    say(c, 0.41, (G + chalk) / 2, "18 cm", pos="left", gap=0)
    say(c, 1.62, 2.86, "grass")
    say(c, 1.62, 1.78, "fine dark soil")
    say(c, 1.62, chalk + 0.22, "chalk")
    say(c, 1.58, 0.40, "clay, flints")
    c.caption = "1871"
