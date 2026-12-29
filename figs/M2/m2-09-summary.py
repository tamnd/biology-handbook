"""M2, Chapter 9, fig:m2-09-summary. The two sources of the glucose in the blood."""

from _m2_09 import BLOOD, SUGAR, drop, inch, lines, tint, tree
from _m2_map import coin
from bhb.figlib import BACK, figure

UP = {"color": SUGAR, "width": 1.5, "arrow": "->", "dash": "dashed"}
DOWN = {"color": SUGAR, "width": 1.5, "arrow": "->"}


def coins(c, x, y, n, sign):
    c.label((x, y), sign, pos="center")
    for k in range(n):
        coin(c, (x + 0.15 + 0.16 * k, y), 3, r=0.07, word=None)


def name(c, p, words, w, color=SUGAR):
    x, y = p
    c.rounded_rect(x - w, y - 0.11, x + w, y + 0.11, 0.05, fill=tint(color, 0.88), color=color, width=0.8)
    c.text(p, words)


def brain(c, p, s=1.0):
    x, y = p
    way = [(-0.40, -0.02), (-0.36, 0.18), (-0.18, 0.31), (0.05, 0.34), (0.27, 0.27), (0.41, 0.09), (0.40, -0.09),
           (0.28, -0.18), (0.14, -0.17), (0.10, -0.32), (0.02, -0.33), (-0.01, -0.17), (-0.16, -0.16), (-0.31, -0.14)]
    c.spline([(x + s * a, y + s * b) for a, b in way], closed=True, color="ink", width=1.0, fill="#F1D9D3", layer=BACK)
    for fold in ([(-0.26, 0.04), (-0.17, 0.14), (-0.08, 0.05), (0.02, 0.15)], [(-0.10, 0.25), (0.02, 0.21), (0.12, 0.26)],
                 [(0.10, 0.06), (0.19, 0.16), (0.28, 0.07)], [(-0.20, -0.06), (-0.08, -0.04), (0.04, -0.07)],
                 [(0.13, -0.05), (0.22, -0.02), (0.32, -0.06)]):
        c.spline([(x + s * a, y + s * b) for a, b in fold], color="ink", width=0.7)


@figure("m2-09-summary", size=(5.29, 3.2),
        alt="Glucose in a drop of blood in the middle, a tree of glycogen on the left, a brain on the right. Two arrows"
            " join tree and glucose, with two coins paid on the way in. Below, an arrow down to pyruvate and lactate earns"
            " two coins, a dashed arrow up costs six. Lactate, alanine and glycerol feed the way up.")
def draw(c):
    inch(c)
    X, Y = 2.75, 2.10
    drop(c, (X, Y), 0.46, point=1.7)
    c.text((X, Y), "glucose")
    lines(c, (X + 0.36, Y + 0.62), "blood", pos="right", gap=0, color=BLOOD)
    tree(c, (0.62, Y), 0.60, tiers=5, core=0.09, rings=False, width=0.9, hot=False)
    lines(c, (0.62, Y - 0.66), "glycogen", pos="below", gap=0)
    c.path([(1.32, Y + 0.10), (2.22, Y + 0.10)], **DOWN)
    c.path([(2.22, Y - 0.12), (1.32, Y - 0.12)], **DOWN)
    coins(c, 1.62, Y - 0.29, 2, "-")
    c.path([(X + 0.53, Y), (4.10, Y)], **DOWN)
    brain(c, (4.62, Y), 1.15)
    lines(c, (4.62, Y - 0.50), "brain", pos="below", gap=0)
    # below
    name(c, (X, 0.55), "pyruvate", 0.36)
    name(c, (X, 0.0), "lactate", 0.32)
    c.path([(X, 0.42), (X, 0.13)], color=SUGAR, width=1.5, arrow="<->")
    c.path([(X - 0.20, Y - 0.50), (X - 0.20, 0.69)], **DOWN)
    c.path([(X + 0.20, 0.69), (X + 0.20, Y - 0.50)], **UP)
    coins(c, X - 0.68, 1.15, 2, "+")
    coins(c, X + 0.34, 1.32, 6, "-")
    name(c, (4.10, 0.55), "alanine", 0.32, "series4")
    c.path([(3.76, 0.55), (X + 0.39, 0.55)], color="series4", width=1.3, arrow="->")
    name(c, (4.10, 0.98), "glycerol", 0.32, "series3")
    c.path([(3.76, 0.98), (X + 0.24, 0.98)], color="series3", width=1.3, arrow="->")
