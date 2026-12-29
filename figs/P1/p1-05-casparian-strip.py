"""P1, Chapter 5, fig:p1-05-casparian-strip (section 4). One place in the endodermis in four panels: the wall between two cells, the seal in it, the way through a cell."""


from _p1_05 import head, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = w(1), 2.85
GAP = 0.09
BW = (W - 0.04 - 3 * GAP) / 4
LOW, TOP = 0.36, 2.50
MID = (LOW + TOP) / 2
WALL = tint("wall", 0.62)
CELL = tint("muted", 0.92)
CX0, CX1 = 0.33, 0.91      # the cells between these places of a panel
G = 0.11                   # half of the wall between the two cells


def good(c, x, y):
    c.circle((x, y), 0.045, fill="ink", color=None)


def bad(c, x, y):
    s = 0.042
    c.polygon([(x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s, y + s)], fill="white", color="ink", width=0.9)


def scene(c, x0, gate=False):
    x1 = x0 + BW
    c.polygon([(x0, LOW), (x1, LOW), (x1, TOP), (x0, TOP)], fill=WALL, color=None)
    for y0, y1 in ((LOW + 0.10, MID - G), (MID + G, TOP - 0.10)):
        c.rounded_rect(x0 + CX0, y0, x0 + CX1, y1, 0.07, fill=CELL, color="membrane", width=1.8)
    c.polygon([(x0 + 0.53, MID - G - 0.012), (x0 + 0.71, MID - G - 0.012), (x0 + 0.71, MID + G + 0.012), (x0 + 0.53, MID + G + 0.012)], fill="ink", color=None)
    if gate:
        y = 1.98
        for s in (-1, 1):
            c.polygon(sh.blob(0.055, 0.045, rough=0, n=24) + [x0 + CX0, y + s * 0.095], fill="protein", color="ink", width=0.6)


@figure("p1-05-casparian-strip", size=(W, H), aspect="equal",
        alt="Four panels, each with the same two cells of the endodermis one above the other, soil side on the left and xylem side on the right. Panel 1: dots for ions and a thin water "
            "arrow come through the wall from the left. Panel 2: they stop at a dark band in the wall between the two cells. Panel 3: the arrow goes through the membrane into a cell; "
            "round ions pass at a gate and square ones stay outside. Panel 4: the round ions are on the right side, close together, and the band stops them from going back.")
def strip(c):
    c.view(0, W, 0, H)
    for k, name in enumerate(("in the wall", "the seal", "into a cell", "kept inside")):
        x0 = 0.02 + k * (BW + GAP)
        scene(c, x0, gate=k in (2, 3))
        if k == 0:
            for u, v in ((0.10, 2.22), (0.21, 1.86), (0.10, 1.05), (0.20, 0.62)):
                good(c, x0 + u, v)
            for u, v in ((0.21, 2.36), (0.10, 1.68), (0.21, 1.12), (0.09, 0.72)):
                bad(c, x0 + u, v)
            c.arrow((x0 + 0.05, MID), (x0 + 0.47, MID), color="water", width=1.1)
        if k == 1:
            for u, v in ((0.24, MID + 0.045), (0.36, MID - 0.05), (0.18, 1.82), (0.12, 1.12)):
                good(c, x0 + u, v)
            for u, v in ((0.35, MID + 0.055), (0.46, MID), (0.24, MID - 0.075), (0.12, 1.66), (0.20, 0.96)):
                bad(c, x0 + u, v)
        if k == 2:
            for u, v in ((0.09, 1.98), (0.46, 1.98), (0.62, 2.12), (0.60, 1.84)):
                good(c, x0 + u, v)
            for u, v in ((0.24, MID + 0.05), (0.36, MID - 0.045), (0.46, MID + 0.02), (0.12, 1.70), (0.18, 1.06)):
                bad(c, x0 + u, v)
            c.arrow((x0 + 0.16, 1.98), (x0 + 0.42, 1.98), color="ink", width=1.4)
            c.arrow((x0 + 0.08, 0.86), (x0 + 0.62, 0.86), color="water", width=1.1)
        if k == 3:
            for u, v in ((1.00, 2.36), (1.13, 2.24), (1.02, 2.10), (1.14, 1.97), (1.01, 1.84), (1.13, 1.71), (1.02, 1.58), (0.88, MID + 0.045), (0.80, MID - 0.05), (0.93, MID - 0.06), (1.13, 1.30), (1.03, 1.16), (0.62, 1.98)):
                good(c, x0 + u, v)
            for u, v in ((0.24, MID + 0.05), (0.40, MID - 0.02), (0.12, 1.70), (0.18, 1.06)):
                bad(c, x0 + u, v)
            c.arrow((x0 + 0.70, 1.98), (x0 + 0.97, 1.98), color="ink", width=1.4)
            c.arrow((x0 + 0.08, 0.86), (x0 + 1.16, 0.86), color="water", width=1.1)
        c.rounded_rect(x0, LOW, x0 + BW, TOP, 0.03, color="muted", width=0.8)
        head(c, x0 + BW / 2, H - 0.14, f"{k + 1}~~{name}")
    say(c, W / 2, 0.15, "in each panel: soil side on the left, xylem side on the right")
