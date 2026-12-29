"""M2, Chapter 9, fig:m2-09-glycogen-tree. The tiered model (Melendez-Hevia and others 1993) and one chain of 13 units.

The places of the two branches, units 3 and 6, are a choice of the drawing: phosphorylase stops 4 units after the last."""

from _m2_09 import ENZ, HOT, SUGAR, hexagon, inch, lines, tint, tree
from bhb.figlib import figure

R = 0.098


@figure("m2-09-glycogen-tree", size=(5.29, 2.95), panels=2, ratios=(1.0, 1.0),
        alt="Left, a round tree with a plum disc in the middle, whose chains fork outwards in five tiers, each with a"
            " ring. The last tier is orange. Right, a chain of thirteen hexagons with two branches. Four units after the"
            " last branch are grey, the outer three orange.")
def draw(ball, one):
    inch(ball)
    tree(ball, (0, 0), 1.22, tiers=5, core=0.13, width=1.2)
    inch(one)
    for x, y in ((-0.12, -1.22), (2.5, 1.22)):
        one.circle((x, y), 0.001, color="white", width=0.1)
    d = 1.732 * R * 0.5
    x0, y0 = 0.0, -0.20
    step = 2 * R * 0.94

    def unit(k):
        return (x0 + (k - 1) * step, y0)

    for k, s in ((3, 1), (6, 1)):
        x, y = unit(k)
        for n in range(1, 5):
            one_ = (x, y + s * n * 2 * d)
            hexagon(one, one_, R)
        one.path([(x, y + 9.0 * d), (x, y + 11.6 * d)], color=SUGAR, width=1.0, dash="dotted")
    for k in range(1, 14):
        hexagon(one, unit(k), R * 0.97, fill=tint("ink", 0.72) if 7 <= k <= 10 else tint(HOT, 0.45) if k > 10 else None)
    m, y = (unit(10)[0] + unit(11)[0]) / 2, y0
    one.path([(m, y + 0.72), (m, y + 0.13)], color=ENZ, width=1.2, arrow="->")
    lines(one, (m, y + 0.75), "phosphorylase|stops here", pos="above", gap=0, color=ENZ)
    lines(one, ((unit(7)[0] + unit(10)[0]) / 2, y - 0.14), "four units", pos="below", gap=0)
    lines(one, (unit(12)[0], y - 0.36), "free|end", pos="below", gap=0)
    one.path([(unit(12)[0], y - 0.34), (unit(12)[0], y - 0.12)], color="muted", width=0.9, arrow="->")
    lines(one, (unit(1)[0] + 0.02, y - 0.36), "to the|core", pos="below", gap=0)
    one.path([(unit(1)[0], y - 0.12), (unit(1)[0], y - 0.34)], color="muted", width=0.9, arrow="->")
    ball.caption, one.caption = "a slice of the ball", "one chain of 13 units"
