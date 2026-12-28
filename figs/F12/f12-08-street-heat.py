"""F12, Chapter 8, fig:f12-08-street-heat (06-a-tree-in-the-street.md). One street with and without a tree; numbers of Armson and others (2013), rounded."""

from _f12_08 import RED, SKY, SUN, WATER, head, person, rect, say, sun, tint, tree, w
from bhb.figlib import figure

W, H = w(1), 3.30
PW = (W - 0.12) / 2
G = 0.62


@figure("f12-08-street-heat", size=(W, H), aspect="equal",
        alt="Two halves of one street. Left, a person stands in the sun on asphalt that is drawn red and marked 40 degrees Celsius. Right, a person stands under a tree on ground that is drawn "
            "blue and marked 27 degrees Celsius. The air is marked 22 degrees Celsius on both sides.")
def street_heat(c):
    c.view(0, W, 0, H)
    for k in (0, 1):
        x0 = k * (PW + 0.12)
        x1 = x0 + PW
        rect(c, x0, G, x1, H - 0.30, SKY)
        head(c, (x0 + x1) / 2, H - 0.13, ("in the sun", "in the shade")[k])
        sun(c, x0 + 0.34, H - 0.66, 0.15)
        rect(c, x0, G - 0.16, x1, G, tint(RED, 0.10))
        if k == 0:
            for a, b in (((0.62, 2.46), (0.88, G + 0.10)), ((0.78, 2.50), (1.22, G + 1.00)), ((0.98, 2.62), (1.76, G + 0.10))):
                c.path([(x0 + a[0], a[1]), (x0 + b[0], b[1])], color=SUN, width=2.0, arrow="->")
            person(c, x0 + 1.30, G, 0.88)
        else:
            rect(c, x0 + 0.72, G - 0.16, x1, G, tint(WATER, 0.35))
            tree(c, x0 + 1.55, G, 1.58, 0.66, "heat", 1.1, 0.16)
            for a, b in (((0.62, 2.40), (0.86, 2.31)), ((0.55, 2.28), (0.84, 2.05))):
                c.path([(x0 + a[0], a[1]), (x0 + b[0], b[1])], color=SUN, width=2.0, arrow="->")
            c.path([(x0 + 0.40, 2.28), (x0 + 0.44, G + 0.10)], color=SUN, width=2.0, arrow="->")
            person(c, x0 + 1.14, G, 0.88)
        c.path([(x0, G), (x1, G)], color="ink", width=1.2)
        say(c, x1 - 0.47, 1.30, "air 22 °C")
        say(c, x0 + (1.62 if k else PW / 2), 0.28, ("ground 40 °C", "ground 27 °C")[k])
