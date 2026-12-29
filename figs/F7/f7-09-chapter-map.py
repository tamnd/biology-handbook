"""F7, Chapter 9, fig:f7-09-chapter-map. The six sections in two rows."""

import numpy as np
from _f7_09 import CODE, DARK, GLOW, NEW, OLD, card, gel, heap, inch, lines, needle, piece, rounds, say, tube  # noqa: F401
from bhb.figlib import figure, tint

W, H = 1.36, 1.1


def hay(c, x, y):
    for p, q, _ in heap(x, y - 0.27, 0.44, 0.56, 90, 4, long=(0.12, 0.2)):
        c.segment(p, q, color=tint("muted", 0.45), width=0.9)
    needle(c, x + 0.06, y - 0.02, 0.24, 28, width=1.7)


def one(c, x, y):
    piece(c, x - 0.12, y + 0.17, [type(s)(s.a * 0.62, s.b * 0.62, s.way, s.kind) for s in rounds(1)[0]], 0.08, barb=0.04)
    piece(c, x - 0.12, y - 0.13, [type(s)(s.a * 0.62, s.b * 0.62, s.way, s.kind) for s in rounds(1)[1]], 0.08, barb=0.04)


def tree(c, x, y):
    ys = {0: [0.0]}
    for k in range(3):
        d = 0.15 / 2 ** k
        ys[k + 1] = [v + s * d for v in ys[k] for s in (1, -1)]
        for i, v in enumerate(ys[k]):
            for j in (0, 1):
                c.segment((x - 0.5 + 0.27 * k, y + v), (x - 0.23 + 0.27 * k, y + ys[k + 1][2 * i + j]), color=NEW, width=1.1)
    for k, vs in ys.items():
        for v in vs:
            c.point((x - 0.5 + 0.27 * k, y + v), color=NEW, r=1.6)


def curves(c, x, y):
    c.segment((x - 0.46, y - 0.26), (x + 0.42, y - 0.26), width=0.9)
    c.segment((x - 0.46, y - 0.26), (x - 0.46, y + 0.3), width=0.9)
    u = np.linspace(-0.42, 0.4, 50)
    for m in (-0.14, 0.12):
        c.polyline([(x + a, y - 0.23 + 0.48 / (1 + np.exp(-(a - m) * 20))) for a in u], color=NEW, width=1.3)


def stray(c, x, y):
    gel(c, x - 0.47, y - 0.28, 0.86, 0.58, (0.5, 0.95, 0.95), at=0.4)


def drops(c, x, y):
    rng = np.random.default_rng(2)
    for i in range(6):
        for j in range(4):
            c.circle((x - 0.43 + 0.155 * i, y - 0.22 + 0.155 * j), 0.062, fill=DARK if rng.random() < 0.35 else GLOW, color="muted", width=0.5)


ROWS = [
    ("Copy", [("1", "the needle", hay), ("2", "one round", one), ("3", "thirty rounds", tree)]),
    ("Count|and|doubt", [("4", "when it shows", curves), ("5", "a stray molecule", stray), ("6", "tiny tubes", drops)]),
]


@figure(
    "f7-09-chapter-map",
    size=(5.29, 2.5),
    alt=(
        "A map with six numbered boxes in two rows. Copy: 1 the needle, with one orange line among grey ones, 2 one round, "
        "with two strands that part and are filled in, 3 thirty rounds, with a tree that doubles. Count and doubt: 4 when "
        "it shows, with two curves that rise one after the other, 5 a stray molecule, with a gel that has a band in the "
        "lane of water, and 6 tiny tubes, with dark and bright dots."
    ))
def chapter_map(c):
    inch(c)
    for k, (title, stops) in enumerate(ROWS):
        y = -k * 1.36
        lines(c, (0, y), title, pos="right", align="left", gap=0)
        for i, (n, words, icon) in enumerate(stops):
            x = 1.4 + i * 1.5
            card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
            c.text((x - W / 2 + 0.12, y + H / 2 - 0.13), r"\textbf{" + n + "}")
            icon(c, x + 0.07, y + 0.12)
            c.text((x, y - H / 2 + 0.13), r"\strut " + words)
            if i:
                c.arrow((x - 1.5 + W / 2 + 0.01, y), (x - W / 2 - 0.01, y), color="muted", width=1.2)
    c.polyline([(4.4, -H / 2 - 0.02), (4.4, -0.68), (1.4, -0.68)], color="muted", width=1.2)
    c.arrow((1.4, -0.68), (1.4, -1.36 + H / 2 + 0.01), color="muted", width=1.2)
