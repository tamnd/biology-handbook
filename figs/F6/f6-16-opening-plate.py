"""F6, Chapter 16, fig:f6-16-opening-plate (index.md). A line of flasks, its samples in the freezer, and a way back."""

from _f6_16 import flask, say, vial, w
from bhb.figlib import figure, tint

W, H = w(1), 3.42
X = [0.52, 1.36, 2.20, 3.04, 3.88, 4.72]
SHELF = 1.16


@figure("f6-16-opening-plate", size=(W, H), aspect="equal",
        alt="Six flasks stand in a row and the last one is cloudy. A small tube of frozen cells stands under each "
            "flask, on a shelf of the freezer. From the fourth tube an arrow leads down to a new flask.")
def opening_plate(c):
    c.view(0, W, 0, H)
    say(c, 0.10, 3.26, "1988", pos="right")
    say(c, W - 0.06, 3.26, "years later", pos="left")
    c.arrow((0.66, 3.25), (4.28, 3.25), color="muted", width=1.0)
    for i, x in enumerate(X):
        flask(c, x, 2.22, 0.86, cloudy=i == 5)
        if i < 5:
            c.arrow((x + 0.34, 2.42), (x + 0.50, 2.42), width=1.1)
        c.arrow((x, 2.17), (x, 1.90), color="muted", width=1.0)
    # the freezer
    c.rounded_rect(0.08, SHELF - 0.14, W - 0.08, 1.86, 0.08, fill=tint("water", 0.90), color="ink", width=1.3)
    c.segment((0.14, SHELF), (W - 0.14, SHELF), color="ink", width=1.4)
    for x in X:
        vial(c, x, SHELF + 0.02, 0.58)
    # the way back
    c.arrow((X[3], 0.98), (X[3], 0.86), color="accent", width=2.0)
    c.path([(X[3], SHELF - 0.02), (X[3], 0.90)], color="accent", width=2.0)
    flask(c, X[3], 0.06, 0.76)
    c.arrow((X[3] + 0.32, 0.24), (X[3] + 0.56, 0.24), width=1.1)
    flask(c, X[4] + 0.02, 0.06, 0.76)
    c.arrow((X[4] + 0.34, 0.24), (X[4] + 0.58, 0.24), width=1.1)
    say(c, 0.10, 0.62, "the freezer keeps", pos="right")
    say(c, 0.10, 0.42, "every old version", pos="right")
