"""A1, Chapter 11, fig:a1-11-summary (summary.md). The body, the change, the many."""

from _a1_11 import (bare_beetle, bug_eggs, dragonfly, egg_group, grub, head, join, ladybird_side, lead, padded, put, round_pupa, say, shield_bug, silverfish,
                    tip_beetle, tip_bug, w)
from bhb.figlib import figure

W, H = w(1), 2.45
EDGES = [(0.02, 1.62), (1.70, 3.60), (3.68, W - 0.02)]


def body(c, x):
    bare_beetle(c, put(x - 0.17, 1.10, 1.14))
    for y, name, px in ((1.57, "head", -0.08), (1.20, "thorax", 0.02), (0.44, "abdomen", 0.0)):
        say(c, x + 0.78, y, name, pos="left")
        lead(c, (x + {"head": 0.44, "thorax": 0.31, "abdomen": 0.18}[name], y), (x + px, y) if y > 1 else (x - 0.10, 0.66))
    say(c, x, 0.16, "6 legs, 2 feelers")


def change(c, x):
    say(c, x, 1.98, "without a pupa")
    xs = (x - 0.66, x - 0.02, x + 0.64)
    bug_eggs(c, put(xs[0] + 0.02, 1.52, 0.38), 0.7)
    padded(c, put(xs[1], 1.48, 0.46), 0.75)
    shield_bug(c, put(xs[2], 1.48, 0.50), 0.75)
    for a, b in ((x - 0.44, x - 0.31), (x + 0.23, x + 0.35)):
        c.arrow((a, 1.50), (b, 1.50), width=1.1)
    say(c, x, 0.92, "with a pupa")
    egg_group(c, put(x - 0.80, 0.42, 0.44), 3, 0.7)
    grub(c, put(x - 0.33, 0.50, 0.46), 0.7)
    round_pupa(c, put(x + 0.22, 0.50, 0.36), 0.7)
    ladybird_side(c, put(x + 0.68, 0.45, 0.36), 0.7)
    for a, b in ((x - 0.68, x - 0.58), (x - 0.07, x + 0.03), (x + 0.40, x + 0.49)):
        c.arrow((a, 0.50), (b, 0.50), width=1.1)


def many(c, x):
    ys = (1.86, 1.44, 1.02, 0.60)
    t = x + 0.16
    a = (x + 0.0, 0)
    bu = (x - 0.10, (ys[2] + ys[3]) / 2)
    fl = (x - 0.24, (ys[1] + bu[1]) / 2)
    si = (x - 0.68, (ys[0] + fl[1]) / 2)
    c.segment((x - 0.76, si[1]), si, width=1.1)
    join(c, si, (t, ys[0]), fl, width=1.1)
    join(c, fl, (t, ys[1]), bu, width=1.1)
    join(c, bu, (t, ys[2]), (t, ys[3]), width=1.1)
    for px, v, name, dy in ((x - 0.45, fl[1], "wings", -0.24), (x + 0.02, ys[3], "pupa", -0.22)):
        c.path([(px, v - 0.10), (px, v + 0.10)], color="accent", width=4.4)
        say(c, px - 0.02, v + dy, name, color="accent")
    for v, icon, s in zip(ys, (silverfish, dragonfly, tip_bug, tip_beetle), (0.44, 0.46, 0.50, 0.50), strict=True):
        icon(c, put(t + 0.32, v, s, flip=True), 0.9)
    say(c, x, 0.16, "each came up once")


@figure("a1-11-summary", size=(W, H), aspect="equal",
        alt="Three panels. The body: a beetle from above with head, thorax and abdomen named, six legs and two feelers. The change: above egg, young bug and adult bug in "
            "a row; below egg, larva, pupa and ladybird in a row. The many: a small tree with silverfish, dragonfly, bug and beetle, with one bar for wings and one "
            "for the pupa.")
def summary(c):
    c.view(0, W, 0, H)
    for (x0, x1), name, draw in zip(EDGES, ("The body", "The change", "The many"), (body, change, many), strict=True):
        c.rounded_rect(x0, 0.02, x1, H - 0.02, 0.08, color="muted", width=0.8, fill="white")
        head(c, (x0 + x1) / 2, H - 0.16, name)
        draw(c, (x0 + x1) / 2)
