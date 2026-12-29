"""M1, Chapter 3, fig:m1-03-summary. The four moves of the chapter."""

import math

from _m1_03 import CODE, PALE, SHADE, card, chain, flag, inch, lines  # noqa: F401
from bhb.figlib import BACK, figure, tint

W, H = 1.29, 1.95


def shapes(c, x, y, s=1.0):
    c.circle((x - 0.2 * s, y + 0.07), 0.065, fill=tint("muted", 0.7), color="ink", width=0.8)
    c.rounded_rect(x - 0.07, y - 0.09, x + 0.05, y + 0.03, 0.01, fill=tint("muted", 0.4), color="ink", width=0.8)
    c.polygon([(x + 0.12, y - 0.02), (x + 0.28, y - 0.02), (x + 0.2, y + 0.12)], fill=PALE, color="ink", width=0.8)
    star(c, x + 0.02, y + 0.17)


def star(c, x, y, r=0.085):
    pts = [(x + (r if k % 2 == 0 else 0.45 * r) * math.cos(math.pi / 2 + k * math.pi / 5), y + (r if k % 2 == 0 else 0.45 * r) * math.sin(math.pi / 2 + k * math.pi / 5)) for k in range(10)]
    c.polygon(pts, fill="accent", color="accent", width=0.6)


def purify(c, x):
    shapes(c, x, 0.52)
    c.path([(x - 0.17, 0.34), (x - 0.17, -0.3), (x - 0.05, -0.38), (x - 0.05, -0.47)], width=1.2)
    c.path([(x + 0.17, 0.34), (x + 0.17, -0.3), (x + 0.05, -0.38), (x + 0.05, -0.47)], width=1.2)
    for k in range(5):
        for dx in (-0.08, 0.08):
            c.circle((x + dx, -0.22 + 0.13 * k), 0.055, fill=PALE, color="muted", width=0.7)
    star(c, x, -0.63)


def cut(c, x):
    chain(c, x - 0.48, 0.42, "." * 9, 0.12, 0.05)
    for y, cuts in ((0.05, (0, 3, 6, 9)), (-0.28, (0, 2, 5, 8, 9))):
        for a, b in zip(cuts, cuts[1:], strict=False):
            c.rounded_rect(x - 0.54 + 0.12 * a + 0.012, y - 0.07, x - 0.54 + 0.12 * b - 0.012, y + 0.07, 0.02, fill=SHADE if y > 0 else tint("accent", 0.7), color="ink", width=0.7)
    for k in (3, 6):
        c.segment((x - 0.54 + 0.12 * k, 0.32), (x - 0.54 + 0.12 * k, -0.42), color="muted", width=0.7, dash="dashed", layer=BACK)


def take(c, x):
    chain(c, x - 0.44, 0.3, "." * 6, 0.176, 0.07)
    flag(c, x - 0.44, 0.37, 0.2, 0.14, 0.1)
    chain(c, x - 0.264, -0.35, "." * 5, 0.176, 0.07)
    c.circle((x - 0.44, -0.1), 0.07, fill="white", color="ink", width=0.8)
    flag(c, x - 0.44, -0.03, 0.17, 0.14, 0.1)
    c.arrow((x + 0.05, 0.14), (x + 0.05, -0.2), color="accent", width=1.0)


def weigh(c, x):
    c.segment((x - 0.52, -0.45), (x + 0.52, -0.45), width=0.9)
    spots = (-0.46, -0.2, 0.0, 0.25, 0.46)
    for d in spots:
        c.segment((x + d, -0.45), (x + d, 0.25), color="accent", width=1.8)
    for a, b, one in zip(spots, spots[1:], "YNDL", strict=False):
        c.text((x + (a + b) / 2, 0.0), one)


@figure(
    "m1-03-summary",
    size=(5.29, 2.2),
    alt=(
        "Four panels. Purify: a mixture of four shapes goes through a column and one shape comes out. Cut "
        "twice: a chain of beads with two rows of pieces below it, and the pieces of the second row cross the "
        "cuts of the first. Take one off: a chain loses its first bead, which carries a flag. Weigh: a ladder "
        "of five lines, with letters between them."
    ))
def summary(c):
    inch(c)
    for k, (title, draw) in enumerate((("Purify", purify), ("Cut twice", cut), ("Take one off", take), ("Weigh", weigh))):
        x = k * (W + 0.03)
        card(c, x - W / 2, -0.85, x + W / 2, -0.85 + H)
        c.text((x, -0.85 + H - 0.16), r"\strut\textbf{" + title + "}")
        draw(c, x)
