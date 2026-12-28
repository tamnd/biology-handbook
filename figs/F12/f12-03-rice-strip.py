"""F12, Chapter 3, fig:f12-03-rice-strip (01-a-pot-of-rice.md). One pot of rice in three places, from noon to six. The numbers are those of the model."""

from _f12_03 import dot, fridge, head, pot, say, scatter, view, w
from bhb.figlib import figure

W, H = w(1), 3.36
X = [1.92, 2.92, 3.92, 4.86]
Y = [2.52, 1.50, 0.48]
R = 0.32
ROWS = [("warm kitchen", ["100", "1,600", "25,600", "409,600"], [3, 14, 60, 210]),
        ("cool kitchen", ["100", "200", "400", "800"], [3, 5, 8, 11]),
        ("refrigerator", ["100", "about 130", "about 160", "200"], [3, 3, 4, 5])]


@figure("f12-03-rice-strip", size=(W, H), aspect="equal",
        alt="Three rows, each with a picture of the place at the left and four round views, for noon, two, four and six o'clock. Row 1, a warm kitchen: 100, 1,600, 25,600 and "
            "409,600 cells; the round views fill with dots. Row 2, a cool kitchen: 100, 200, 400 and 800 cells. Row 3, a refrigerator: 100, about 130, about 160 and 200 "
            "cells; the views stay nearly empty.")
def strip(c):
    c.view(0, W, 0, H)
    for x, t in zip(X, ["noon", "2 o'clock", "4 o'clock", "6 o'clock"], strict=True):
        head(c, x, H - 0.12, t)
    for i, (y, (name, numbers, dots)) in enumerate(zip(Y, ROWS, strict=True)):
        if i:
            c.path([(0.04, y + 0.53), (W - 0.04, y + 0.53)], color="muted", width=0.6)
        if i < 2:
            pot(c, 0.68, y - 0.06, 0.54, 0.30, k=0.9)
        else:
            fridge(c, 0.68, y - 0.14, 0.38, 0.52, 0.8, 3)
        say(c, 0.68, y - 0.33, name)
        for x, n, d in zip(X, numbers, dots, strict=True):
            view(c, x, y + 0.10, R)
            r = 0.026 if d < 100 else 0.0195
            for u, v in scatter(d, R - 0.045, seed=5 + d):
                dot(c, x + u, y + 0.10 + v, r)
            say(c, x, y - 0.36, n)
