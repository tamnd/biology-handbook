"""M1, Chapter 10, fig:m1-10-potato-cups (section 6). Four cups after two minutes. The numbers are made up."""

from _m1_10 import GREY, oval, say, w
from bhb.figlib import figure, tint

W, H = w(0.95), 2.35
LIQ = tint("water", 0.80)
RAW = tint("membrane", 0.55)
COOKED = tint("membrane", 0.86)
MM = 0.030          # inches for one millimetre
FLOOR = 0.62
TOP = FLOOR + 0.52  # the surface of the liquid


def cup(c, x, pieces, fill, foam, bubbles):
    r = 0.40
    c.polygon([(x - r, FLOOR), (x + r, FLOOR), (x + r, TOP), (x - r, TOP)], fill=LIQ, color=None)
    if foam:
        y = TOP + foam * MM
        c.polygon([(x - r, TOP), (x + r, TOP), (x + r, y), (x - r, y)], fill="white", color=None)
        n = 0
        v = TOP + 0.05
        while v < y - 0.02:
            for k in range(6 if n % 2 else 7):
                u = x - r + 0.057 + (0.057 if n % 2 else 0) + 0.114 * k
                c.circle((u, v), 0.052, fill="white", color="muted", width=0.6)
            v += 0.088
            n += 1
        c.arrow((x + r + 0.09, TOP), (x + r + 0.09, y), width=1.0)
    else:
        c.path([(x - r, TOP), (x + r, TOP)], color="water", width=1.0)
    for k in range(pieces):
        u, v = x - 0.30 + 0.145 * (k % 5) + (0.02 if k >= 5 else 0), FLOOR + 0.06 + 0.11 * (k // 5)
        c.rounded_rect(u - 0.062, v - 0.05, u + 0.062, v + 0.05, 0.015, fill=fill, color="ink", width=0.7)
    for a, b in bubbles:
        c.circle((x + a, FLOOR + b), 0.022, fill="white", color="water", width=0.7)
    c.path([(x - r, TOP + 1.05), (x - r, FLOOR), (x + r, FLOOR), (x + r, TOP + 1.05)], color="ink", width=1.3)


@figure("m1-10-potato-cups", size=(W, H), aspect="equal",
        alt="Four clear cups in a row, each with the same amount of clear liquid. Cup one, peroxide only: a few bubbles and no foam. Cup two, cooked potato: "
            "pale pieces on the bottom, a few bubbles, no foam. Cup three, one spoon of raw potato: pieces on the bottom and foam 18 millimetres high. Cup "
            "four, two spoons of raw potato: more pieces and foam 27 millimetres high. An upright arrow beside each foam gives its height.")
def cups(c):
    c.view(0, W, 0, H)
    few = [(-0.20, 0.32), (0.10, 0.24), (0.26, 0.40)]
    many = [(-0.30, 0.34), (-0.12, 0.42), (0.05, 0.31), (0.18, 0.44), (0.30, 0.36)]
    xs = (0.46, 1.52, 2.62, 4.12)
    for x, (n, fill, foam, bub) in zip(xs, ((0, RAW, 0, few), (5, COOKED, 0, few), (5, RAW, 18, many), (10, RAW, 27, many)), strict=True):
        cup(c, x, n, fill, foam, bub)
    c.path([(0.02, FLOOR), (W - 0.02, FLOOR)], color=GREY, width=1.0)
    for x, mm in ((xs[2], 18), (xs[3], 27)):
        say(c, x + 0.55, TOP + mm * MM / 2, f"{mm} mm", pos="right", gap=0)
    for x, one, two in ((xs[0], "peroxide", "only"), (xs[1], "cooked", "potato"), (xs[2], "raw potato,", "1 spoon"), (xs[3], "raw potato,", "2 spoons")):
        say(c, x, FLOOR - 0.20, one)
        say(c, x, FLOOR - 0.40, two)
