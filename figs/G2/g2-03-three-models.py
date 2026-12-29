"""G2, Chapter 3, fig:g2-03-three-models. Three models of copying, drawn for two rounds, with the bands each predicts."""

from _g2_03 import CODE, FAINT, NEW, OLD, head, helix, inch, lines, say  # noqa: F401
from bhb.figlib import BACK, figure

A, B = "oonnonoono", "nnoononnoo"
SEMI = [[("o", "o")], [("o", "n"), ("n", "o")], [("o", "n"), ("n", "n"), ("n", "n"), ("n", "o")]]
CONS = [[("o", "o")], [("o", "o"), ("n", "n")], [("o", "o"), ("n", "n"), ("n", "n"), ("n", "n")]]
DISP = [
    [("o", "o")],
    [("onoonnonoon", "nonnoonoonn"), ("nonnoonoonn", "onoonnonoon")],
    [("onnnnonnnon", "nnnonnonnnn"), ("nnonnnonnnn", "onnnonnnnon"), ("nonnnnnonnn", "nnonnonnnon"), ("nnnonnonnnn", "nonnnonnonn")],
]
ROWS = [
    ("Semiconservative", SEMI, ((0.5,), (0.2, 0.5))),
    ("Conservative", CONS, ((0.2, 0.8), (0.2, 0.8))),
    ("Dispersive", DISP, ((0.5,), (0.35,))),
]
X = (0.42, 1.42, 2.72)
WIDE = 0.62
LANE = 4.42


@figure(
    "g2-03-three-models",
    size=(5.3, 3.5),
    alt=(
        "Three rows, one for each model. Each shows one old double helix, two helices after one copy, four "
        "after two copies, and the predicted bands on a scale from light to heavy. Semiconservative: half-old"
        " helices and one middle band, then two half-old and two new helices with a middle and a light band. "
        "Conservative: the old helix stays whole, with a heavy and a light band both times. Dispersive: every"
        " strand is a mixture, with one middle band and then one band between middle and light."))
def three_models(c):
    inch(c)
    for x, words in ((X[0], "start"), (X[1], "one copy"), (X[2], "two copies"), (LANE, "bands predicted")):
        say(c, x, 0.92, words)
    for k, (name, stages, bands) in enumerate(ROWS):
        y = -k * 1.06
        c.rounded_rect(-0.02, y - 0.35, 5.2, y + 0.71, 0.05, fill=FAINT if k % 2 == 0 else "white", color=None, layer=BACK) if k % 2 == 0 else None
        head(c, 0.06, y + 0.55, name, pos="right", gap=0)
        for x, stage in zip(X, stages, strict=True):
            n = len(stage)
            for i, (top, bottom) in enumerate(stage):
                if n == 4:
                    dx, dy = (-0.36 if i < 2 else 0.36), (0.15 if i % 2 == 0 else -0.15)
                else:
                    dx, dy = 0, (0 if n == 1 else 0.15 if i == 0 else -0.15)
                helix(c, x + dx, y + 0.1 + dy, WIDE, top, bottom, 0.11)
        for x0, x1 in ((0.81, 1.03), (1.8, 1.99)):
            c.arrow((x0, y + 0.1), (x1, y + 0.1), color="muted", width=1.0)
        for i, places in enumerate(bands):
            yy = y + (0.26 if i == 0 else -0.08)
            c.rounded_rect(LANE - 0.42, yy - 0.1, LANE + 0.66, yy + 0.1, 0.03, fill="white", color="muted", width=0.8)
            say(c, LANE - 0.5, yy, ("1", "2")[i], pos="left", gap=0)
            for p in places:
                u = LANE - 0.42 + 1.08 * p
                c.segment((u, yy - 0.092), (u, yy + 0.092), color="ink", width=3.0)
    say(c, LANE - 0.42 + 1.08 * 0.2, -2.56, "light")
    say(c, LANE - 0.42 + 1.08 * 0.8, -2.56, "heavy")
    c.segment((0.1, -2.56), (0.42, -2.56), color=OLD, width=3.6)
    say(c, 0.5, -2.56, "old", pos="right", gap=0)
    c.segment((1.1, -2.56), (1.42, -2.56), color=NEW, width=3.6)
    say(c, 1.5, -2.56, "new", pos="right", gap=0)
