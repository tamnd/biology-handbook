"""M1, Chapter 10, fig:m1-10-two-glucosides (section 4). Fischer's cross: two sugars and two enzymes."""

from _m1_10 import PLUM, SUB, head, say, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(0.95), 3.45
X = (1.98, 3.94)
Y = (1.81, 0.60)


def sugar(c, x, y, s):
    """The ring seen from its edge side. (x, y) is the right corner, carbon 1; the group points up (s = 1) or down (s = -1)."""
    r = [(0, 0), (-0.14, 0.10), (-0.42, 0.10), (-0.56, 0), (-0.42, -0.10), (-0.14, -0.10)]
    c.path([(x, y), (x, y + s * 0.22)], color="series1", width=1.8)
    c.polygon([(x + a, y + b) for a, b in r], fill=SUB, color="series1", width=1.2)
    c.circle((x, y + s * 0.26), 0.07, fill="series1", color="series1")


def enzyme(c, x, y, s):
    """An enzyme whose pocket opens to the left; at its end the pocket has a notch, up (s = 1) or down (s = -1)."""
    a, b, d = x - 0.14, x + 0.13, 0.15
    mouth = x - 0.62
    out = sh.spline([(mouth, y - d), (mouth - 0.02, y - 0.36), (x - 0.30, y - 0.50), (x + 0.12, y - 0.50), (x + 0.42, y - 0.32), (x + 0.50, y), (x + 0.42, y + 0.32), (x + 0.12, y + 0.50),
                     (x - 0.30, y + 0.50), (mouth - 0.02, y + 0.36), (mouth, y + d)], 10)
    t = 0.38
    if s > 0:
        pocket = [(a, y + d), (a, y + t), (b, y + t), (b, y - d)]
    else:
        pocket = [(b, y + d), (b, y - t), (a, y - t), (a, y - d)]
    c.polygon([*map(tuple, out), *pocket], fill=PLUM, color="protein", width=1.3)


@figure("m1-10-two-glucosides", size=(W, H), aspect="equal",
        alt="A table of four fields. Two columns: the alpha form, a six-sided sugar ring with its extra group pointing down, and the beta form, the same ring "
            "with the group pointing up. Two rows: the enzyme of yeast and the enzyme of almonds, each a plum body with a pocket. The pocket of the yeast "
            "enzyme has a notch below, and the alpha form sits in it: cut. The beta form does not fit into it: not cut. The pocket of the almond enzyme has a "
            "notch above. The alpha form does not fit: not cut. The beta form sits in it: cut.")
def cross(c):
    c.view(0, W, 0, H)
    L = 0.98
    for x, s, name in ((X[0], -1, r"$\alpha$ form"), (X[1], 1, r"$\beta$ form")):
        head(c, x, H - 0.12, name)
        sugar(c, x + 0.24, H - (0.42 if s < 0 else 0.70), s)
    for y, rows in ((Y[0], ("enzyme", "of yeast")), (Y[1], ("enzyme", "of almonds"))):
        for k, words in enumerate(rows):
            say(c, 0.02, y + 0.09 - 0.18 * k, words, pos="right", gap=0)
    c.path([(L, 0.03), (L, H - 0.02)], color="muted", width=0.7)
    c.path([((X[0] + X[1]) / 2, 0.03), ((X[0] + X[1]) / 2, H - 0.02)], color="muted", width=0.7)
    for y in (2.42, 1.20):
        c.path([(0.02, y), (W - 0.02, y)], color="muted", width=0.7)
    for i, x in enumerate(X):
        for j, y in enumerate(Y):
            fits = i == j
            notch = -1 if j == 0 else 1
            enzyme(c, x + 0.36, y, notch)
            sugar(c, x + (0.36 if fits else -0.36), y, -1 if i == 0 else 1)
            say(c, x - 0.90, y - 0.47, "cut" if fits else "not cut", pos="right", gap=0)
