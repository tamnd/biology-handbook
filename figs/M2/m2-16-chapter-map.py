"""M2, Chapter 16, fig:m2-16-chapter-map. Six stops."""

import numpy as np
from _m2_16 import bar, card, drop, inch
from _m2_map import metabolic_map
from bhb.figlib import figure

W, H = 1.62, 1.3


def blocked(c, x, y):
    for k in range(3):
        c.circle((x - 0.54 + 0.54 * k, y), 0.075, n=24, fill="ink" if k < 2 else "white", width=0.9)
        if k < 2:
            c.arrow((x - 0.43 + 0.54 * k, y), (x - 0.12 + 0.54 * k, y), width=1.1)
    bar(c, (x + 0.26, y), long=0.34)
    c.arrow((x, y + 0.12), (x, y + 0.36), color="accent", width=1.2)


def stain(c, x, y):
    """A tube in which a yellow liquid turns green."""
    out = [(-0.13, 0.36), (-0.13, -0.2), (-0.08, -0.31), (0, -0.34), (0.08, -0.31), (0.13, -0.2), (0.13, 0.36)]
    p = np.array([x, y])
    c.path(p + np.array([(-0.13, 0.12), *out[1:6], (0.13, 0.12)]), closed=True, fill="#5E8F6B", color="#5E8F6B", width=0.4)
    c.path(p + np.array(out), color="ink", width=1.2)
    drop(c, x + 0.38, y + 0.2, 0.05, 5, color="#C59A2A")


def spots(c, x, y):
    for k in range(5):
        drop(c, x - 0.52 + 0.26 * k, y, 0.095, seed=k + 3)
    c.circle((x, y), 0.032, n=20, fill="white", color="ink", width=0.5, layer=6)


def store(c, x, y):
    """A branched store with a bar before the way out."""
    q = np.array([x - 0.3, y])
    for a in range(0, 360, 45):
        d = np.array([np.cos(np.radians(a + 20)), np.sin(np.radians(a + 20))])
        e = np.array([-d[1], d[0]])
        c.path([q, q + 0.17 * d, q + 0.29 * d + 0.06 * e], color="wall", width=1.1)
        c.segment(q + 0.17 * d, q + 0.29 * d - 0.06 * e, color="wall", width=1.1)
    c.arrow((x + 0.08, y), (x + 0.6, y), width=1.2)
    bar(c, (x + 0.3, y), long=0.34)


def variants(c, x, y):
    metabolic_map(c, lit=["glycolysis", "pyruvate-to-acetyl", "cycle"], at=(x - 0.6, y - 0.4), width=1.2, tone="accent")


def borrowed(c, x, y):
    for k, dy in enumerate((0.1, -0.1, 0.1)):
        p = (x - 0.45 + 0.45 * k, y + dy)
        c.circle(p, 0.17, n=40, fill="protein", color="protein", width=0.6)
        c.polygon([(p[0], p[1]), (p[0] + 0.19, p[1] + 0.12), (p[0] + 0.19, p[1] - 0.12)], fill="white", color="white", width=0.4)
    c.arrow((x - 0.62, y - 0.36), (x + 0.62, y - 0.36), color="muted", width=1.1)


STOPS = [("1", "a blocked step", blocked), ("2", "a green stain", stain), ("3", "a spot of blood", spots),
         ("4", "a closed store", store), ("5", "one plan, variants", variants), ("6", "borrowed enzymes", borrowed)]


@figure(
    "m2-16-chapter-map",
    size=(5.3, 3.05),
    alt=(
        "Six numbered boxes in two rows. 1, a blocked step: three discs in a row, a bar before the last one, and an arrow that"
        " leaves the middle one upward. 2, a green stain: a glass tube with a green liquid. 3, a spot of blood: five dark spots,"
        " one with a small hole. 4, a closed store: a branched ball and a bar across its way out. 5, one plan, variants: the small"
        " map with the way of the sugar lit. 6, borrowed enzymes: three round bodies with open mouths. Arrows join the boxes."
    ))
def chapter_map(c):
    inch(c)
    for k, (n, words, icon) in enumerate(STOPS):
        x, y = 1.83 * (k % 3), -1.6 * (k // 3)
        card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
        c.text((x - W / 2 + 0.12, y + H / 2 - 0.13), r"\textbf{" + n + "}")
        icon(c, x + 0.03, y + 0.1)
        c.text((x, y - H / 2 + 0.14), words)
        if k % 3 < 2:
            c.arrow((x + W / 2 + 0.02, y), (x + 1.83 - W / 2 - 0.02, y), color="muted", width=1.2)
    y = -H / 2 - 0.15
    c.path([(3.66, -H / 2 - 0.02), (3.66, y), (0, y), (0, -1.6 + H / 2 + 0.02)], color="muted", width=1.2, arrow="->")
