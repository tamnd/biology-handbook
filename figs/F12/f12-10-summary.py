"""F12, Chapter 10, fig:f12-10-summary (summary.md). Five senses beyond ours, and a door that stays shut."""

import numpy as np

from _f12_10 import DARK, GREY, RED, SAND, SEA, bee, box, cat, closed, field, head, nose_down, oval, put, say, shark, shoe, tint, w
from bhb.figlib import figure

W, H = w(1), 3.42
PW, PH = 1.70, 1.10
GAP = (W - 3 * PW) / 2


def eyes(c, x, y):
    c.polygon(box(x - PW / 2, y - PH / 2, x + PW / 2, y + PH / 2), fill=DARK, color=None)
    cat(c, put(x, y - 0.53, 1.02), fill="#6E3324", edge="#24191A", eyes="#D9F09A", nose="#24191A")


def trail(c, x, y):
    nose_down(c, put(x - 0.06, y - 0.34, 0.54), k=0.8)
    for i in range(5):
        shoe(c, x + 0.04 + 0.165 * i, y - 0.31 - 0.07 * (i % 2), 0.18, -86, tint("ink", 0.76 - 0.14 * i), left=bool(i % 2))


def notes(c, x, y):
    c.polygon(closed((x - 0.66, y - 0.36), (x - 0.72, y + 0.04), (x - 0.56, y + 0.42), (x - 0.30, y + 0.12), (x - 0.22, y - 0.36)), fill=RED, color="ink", width=1.0)
    c.polygon(closed((x - 0.56, y - 0.28), (x - 0.62, y + 0.04), (x - 0.54, y + 0.28), (x - 0.39, y + 0.06), (x - 0.34, y - 0.28)), fill=tint("accent", 0.80), color=None)
    t = np.linspace(0, 1, 160)
    c.path([(x - 0.12 + 0.88 * u, y + 0.24 * np.sin(2 * np.pi * (1.0 * u + 6.0 * u * u))) for u in t], color="ink", width=1.4)


def flower(c, x, y):
    for a in range(0, 360, 24):
        q = put(x - 0.18, y - 0.04, 1, a)
        c.polygon(q(closed((0.12, -0.03), (0.30, -0.075), (0.46, 0.0), (0.30, 0.075), (0.12, 0.03))), fill="#F2C832", color="ink", width=0.6)
        c.polygon(q(closed((0.12, -0.03), (0.24, -0.062), (0.29, 0.0), (0.24, 0.062), (0.12, 0.03))), fill="#7D3C98", color=None)
    c.polygon(oval(x - 0.18, y - 0.04, 0.155), fill="#6B4A2B", color="ink", width=0.8)
    bee(c, x + 0.50, y + 0.26, 0.34, 215)


def sea(c, x, y):
    c.polygon(box(x - PW / 2, y - PH / 2, x + PW / 2, y + PH / 2), fill=SEA, color=None)
    c.polygon(box(x - PW / 2, y - PH / 2, x + PW / 2, y - 0.28), fill=SAND, color=None)
    field(c, x + 0.42, y - 0.44, (0.20, 0.32), 0.85)
    shark(c, put(x - 0.18, y + 0.12, 1.02, -24))


def door(c, x, y):
    c.polygon(box(x - 0.30, y - 0.46, x + 0.30, y + 0.46), fill=tint("#8A6A48", 0.30), color="ink", width=1.1)
    c.polygon(box(x - 0.24, y - 0.46, x + 0.24, y + 0.40), fill=tint("#8A6A48", 0.55), color="ink", width=0.8)
    for v in (-0.36, 0.04):
        c.polygon(box(x - 0.15, y + v, x + 0.15, y + v + 0.28), fill=None, color="ink", width=0.7)
    c.polygon(oval(x + 0.19, y - 0.02, 0.028), fill="ink", color=None)


@figure("f12-10-summary", size=(W, H), aspect="equal",
        alt="Six small pictures in two rows, each with a label. A cat with shining eyes in the dark: five times less light. The nose of a dog over five footprints: five footsteps. An ear and a wave that "
            "gets faster: notes above ours. A bee and a yellow flower with a dark ring: ultraviolet. A shark over curved lines in the sand: electricity. A closed door: how it feels.")
def summary(c):
    c.view(0, W, 0, H)
    cells = [(eyes, "cat", "five times less light"), (trail, "dog", "five footsteps"), (notes, "dog, cat, mouse, bat", "notes above ours"),
             (flower, "bee", "ultraviolet"), (sea, "shark", "electricity"), (door, "nobody knows", "how it feels")]
    for k, (draw, name, words) in enumerate(cells):
        x = (k % 3) * (PW + GAP) + PW / 2
        y = H - 0.02 - PH / 2 - (k // 3) * (PH + 0.60)
        draw(c, x, y)
        c.polygon(box(x - PW / 2, y - PH / 2, x + PW / 2, y + PH / 2), fill=None, color="muted", width=0.8)
        head(c, x, y - PH / 2 - 0.15, name)
        say(c, x, y - PH / 2 - 0.35, words)
