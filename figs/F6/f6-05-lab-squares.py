"""F6, Chapter 5, fig:f6-05-lab-squares (06). Five nested squares on a lawn, and the kinds that each one adds. The plants
of the drawing are made up; the program checks that the drawing and the table agree."""

from _f6_05 import BROWN, LAWN, card, head, say, top, w
from bhb.figlib import figure, tint

W, H = w(1), 3.40
S = 0.69                                    # inches on the page for one metre
X, Y = 0.36, 0.38
SIDES = [0.25, 0.5, 1, 2, 4]
PLANTS = [  # kind, place in metres from the peg, size in inches
    ("grass", 0.10, 0.16, 0.055), ("clover", 0.18, 0.07, 0.045),
    ("grass", 0.12, 0.38, 0.06), ("daisy", 0.38, 0.33, 0.065),
    ("plantain", 0.77, 0.72, 0.105), ("clover", 0.25, 0.78, 0.075), ("grass", 0.75, 0.24, 0.08),
    ("dandelion", 1.55, 1.52, 0.15), ("grass", 0.42, 1.52, 0.12), ("daisy", 1.50, 0.45, 0.09), ("clover", 1.0, 1.35, 0.09),
    ("moss", 3.30, 3.25, 0.20), ("grass", 2.55, 0.55, 0.14), ("plantain", 3.45, 1.20, 0.16), ("clover", 0.55, 2.60, 0.11), ("daisy", 2.45, 2.55, 0.11), ("grass", 1.45, 3.45, 0.15), ("dandelion", 2.60, 1.60, 0.15), ("grass", 3.50, 2.15, 0.13), ("clover", 2.40, 3.50, 0.10), ("plantain", 0.50, 3.45, 0.13), ("daisy", 1.45, 2.45, 0.10)]


def totals():
    out = []
    for side in SIDES:
        out.append(len({kind for kind, u, v, _ in PLANTS if u < side and v < side}))
    return out


assert totals() == [2, 3, 4, 5, 6]


@figure("f6-05-lab-squares", size=(W, H), aspect="equal",
        alt="Five squares on a lawn share one corner with a peg, with sides of 0.25, 0.5, 1, 2 and 4 metres. Small "
            "plants of six shapes grow in them. A table gives the new kinds of each square, 2, 1, 1, 1 and 1, and the "
            "running total 2, 3, 4, 5, 6.")
def lab_squares(c):
    c.view(0, W, 0, H)
    m = 0.10
    c.rounded_rect(X - 0.2, Y - m, X + 4 * S + m + 0.02, Y + 4 * S + m, 0.12, fill=LAWN, color=None)
    for side in reversed(SIDES):
        c.polygon([(X, Y), (X + side * S, Y), (X + side * S, Y + side * S), (X, Y + side * S)], fill=tint("wall", {4: 0.88, 2: 0.92, 1: 0.95, 0.5: 0.98, 0.25: 1.0}[side]), color="ink", width=1.0)
    for i, (kind, u, v, r) in enumerate(PLANTS):
        top(c, kind, X + u * S, Y + v * S, r, k=0.8 if r > 0.07 else 0.55, turn=17 * i)
    c.circle((X, Y), 0.055, fill=BROWN, color="ink", width=0.8, n=24)
    say(c, X - 0.06, 0.13, "peg")
    for side, words in ((1, "1 m"), (2, "2 m"), (4, "4 m")):
        say(c, X + side * S - (0.10 if side == 4 else 0), 0.13, words)
    tx = 3.42
    cols = [tx + 0.40, tx + 1.08, tx + 1.58]
    head(c, cols[0], 2.60, "area")
    say(c, cols[0], 2.42, "(m\\textsuperscript{2})")
    head(c, cols[1], 2.60, "new")
    head(c, cols[1], 2.42, "kinds")
    head(c, cols[2], 2.60, "all")
    head(c, cols[2], 2.42, "so far")
    c.segment((tx, 2.29), (W - 0.04, 2.29), width=0.9)
    before = 0
    for i, (side, n) in enumerate(zip(SIDES, totals())):
        y = 2.13 - i * 0.27
        say(c, cols[0], y, f"{side * side:g}")
        say(c, cols[1], y, str(n - before))
        say(c, cols[2], y, str(n))
        before = n
    c.segment((tx, 0.91), (W - 0.04, 0.91), width=0.9)
