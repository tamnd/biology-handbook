"""F5, Chapter 7, fig:f5-07-chapter-map. Six stops of the chapter, each with one small picture."""

import math

from _f5_07 import CODE, egg, w  # noqa: F401
from bhb.figlib import figure, tint


def stop(c, x, y, n, words):
    c.circle((x - 0.68, y + 0.32), 0.1, color="ink", width=0.6, fill="white")
    c.text((x - 0.68, y + 0.32), "\\strut " + str(n), pos="center")
    for i, t in enumerate(words):
        c.text((x, y - 0.5 - 0.16 * i), "\\strut " + t, pos="center")


@figure("f5-07-chapter-map", size=(w(0.95), 2.85), aspect="equal",
        alt="Six stops in two rows, joined by arrows: a flask with filled and empty bacteria, a loop with a plus, a"
            " ball in one of two valleys, a curve that goes up on one side and down on the other, two boxes that block"
            " each other, and an egg before and after it ripens.")
def chapter_map(c):
    W = w(0.95)
    c.view(0, W, 0, 2.85)
    xs, ys = (0.86, W / 2, W - 0.86), (2.32, 0.9)
    names = [("a flask that", "says half"), ("a loop", "with a sign"), ("two stable", "states"),
             ("up and down on", "two ways"), ("a switch of", "two repressors"), ("an egg that", "cannot go back")]
    for i, words in enumerate(names):
        stop(c, xs[i % 3], ys[i // 3], i + 1, words)
    for y in ys:
        for a in (0, 1):
            c.segment((xs[a] + 0.62, y), (xs[a + 1] - 0.62, y), color="muted", width=0.8, arrow="->")
    y = (ys[0] + ys[1]) / 2 - 0.12
    c.path([(xs[2] + 0.62, ys[0]), (xs[2] + 0.76, ys[0]), (xs[2] + 0.76, y), (xs[0], y),
            (xs[0], ys[1] + 0.35)], color="muted", width=0.8, arrow="->")
    # 1 a flask with full and empty bacteria
    x, y = xs[0], ys[0]
    c.polygon([(x - 0.33, y - 0.3), (x + 0.33, y - 0.3), (x + 0.2, y + 0.02), (x - 0.2, y + 0.02)], color=None,
              fill=tint("ink", 0.88))
    c.path([(x - 0.09, y + 0.36), (x - 0.09, y + 0.2), (x - 0.33, y - 0.3), (x + 0.33, y - 0.3), (x + 0.09, y + 0.2),
            (x + 0.09, y + 0.36)], color="ink", width=0.8)
    for a, b, f in ((-0.19, -0.22, 1), (0.0, -0.22, 0), (0.19, -0.22, 0), (-0.09, -0.11, 0), (0.1, -0.11, 1),
                    (0.0, -0.01, 0)):
        c.rounded_rect(x + a - 0.065, y + b - 0.03, x + a + 0.065, y + b + 0.03, 0.03, color="ink", width=0.5,
                       fill=tint("accent", 0.1) if f else "white")
    # 2 a loop with a plus
    x = xs[1]
    c.circle((x, y), 0.09, color="ink", width=0.8, fill="white")
    c.path([(x + 0.27 * math.sin(t), y + 0.02 - 0.27 * math.cos(t)) for t in
            [math.radians(25 + 310 * i / 60) for i in range(61)]], color="accent", width=1.2, dash="dashed", arrow="->")
    c.label((x + 0.4, y + 0.24), "+", pos="center")
    # 3 a ball in one of two valleys
    x = xs[2]
    c.path([(x - 0.45 + 0.9 * i / 80, y - 0.18 + 0.34 * (1 - (2.6 * i / 80 - 1.3) ** 2) ** 2) for i in range(81)],
           color="ink", width=1.0)
    c.circle((x + 0.35, y - 0.105), 0.07, color="accent", width=0.8, fill=tint("accent", 0.25))
    # 4 up on one side and down on the other
    x, y = xs[0], ys[1]
    c.path([(x - 0.42, y - 0.26), (x + 0.18, y - 0.26), (x + 0.18, y + 0.26), (x + 0.42, y + 0.26)], color="ink",
           width=0.9)
    c.path([(x + 0.18, y + 0.26), (x - 0.18, y + 0.26), (x - 0.18, y - 0.26)], color="ink", width=0.9)
    c.segment((x + 0.18, y - 0.1), (x + 0.18, y + 0.08), color="accent", width=1.3, arrow="->")
    c.segment((x - 0.18, y + 0.1), (x - 0.18, y - 0.08), color="accent", width=1.3, arrow="->")
    # 5 two boxes that block each other
    x = xs[1]
    for s in (-1, 1):
        c.rounded_rect(x + 0.32 * s - 0.12, y - 0.13, x + 0.32 * s + 0.12, y + 0.13, 0.05, color="ink", width=0.9,
                       fill="white")
        a, b, h = x - 0.17 * s, x + 0.15 * s, y + 0.07 * s
        c.segment((a, h), (b, h), color="accent", width=1.0)
        c.segment((b, h - 0.05), (b, h + 0.05), color="accent", width=1.0)
    c.label((x - 0.32, y), "1", pos="center")
    c.label((x + 0.32, y), "2", pos="center")
    # 6 an egg before and after it ripens
    x = xs[2]
    egg(c, x - 0.27, y, 0.17, False)
    egg(c, x + 0.27, y, 0.17, True)
    c.segment((x - 0.06, y), (x + 0.07, y), color="accent", width=1.0, arrow="->")
