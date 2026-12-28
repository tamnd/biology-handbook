"""A1, Chapter 4, fig:a1-04-chapter-map (index.md). The seven stops of the chapter in two rows, each with a small drawing."""

import numpy as np

from _a1_04 import CLEAR, CODE, SPONGE, at, chimney, comb_rows, egg, fork_tree, lines, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.5
R = 0.36


def pump(c, x, y):
    chimney(c, x + 0.02, y - 0.24, 0.34, 0.1, tint(SPONGE, 0.6))
    c.path([(x - 0.31, y - 0.1), (x - 0.13, y - 0.1)], color="accent", width=1.3, arrow="->")
    c.path([(x + 0.02, y + 0.1), (x + 0.02, y + 0.31)], color="accent", width=1.6, arrow="->")


def needles(c, x, y):
    for t in np.radians((90, 30, 150)):
        c.segment((x - 0.27 * np.cos(t), y - 0.27 * np.sin(t)), (x + 0.27 * np.cos(t), y + 0.27 * np.sin(t)), color="ink", width=1.6)


def jelly(c, x, y):
    c.polygon(at(egg(), x, y, 0.56), fill=tint(CLEAR, 0.8), color="ink", width=0.8)
    comb_rows(c, x, y, 0.56, rungs=10, color="accent", width=1.0, lo=-0.3, rows=(-60, 0, 60))


def bars(c, x, y):
    for k, v in enumerate((0.42, 0.14, 0.09, 0.11)):
        u = x - 0.22 + 0.115 * k
        c.polygon([(u, y - 0.2), (u + 0.1, y - 0.2), (u + 0.1, y - 0.2 + v), (u, y - 0.2 + v)], fill="accent", color="ink", width=0.6)


def flat(c, x, y):
    c.polygon(at(sh.capsule(0.56, 0.15), x, y + 0.02), fill=tint("muted", 0.5), color="ink", width=0.8)
    for k in range(7):
        c.segment((x - 0.2 + 0.066 * k, y - 0.055), (x - 0.215 + 0.066 * k, y - 0.1), color="ink", width=0.5)
    for d in (-0.16, 0.0, 0.16):
        c.circle((x + d, y - 0.16), 0.045, color="ink", width=0.6, fill=tint("plastid", 0.35), n=16)


def trees(c, x, y):
    for m in (-1, 1):
        fork_tree(c, "abcd", x + 0.17 * m - 0.13, x + 0.17 * m + 0.12, y + 0.17, 0.11, stem=0.05, width=0.8, names=False)


def cards(c, x, y):
    for k, g in enumerate("dldldl"):
        u = x - 0.26 + 0.088 * k
        c.polygon([(u, y - 0.12), (u + 0.075, y - 0.12), (u + 0.075, y + 0.12), (u, y + 0.12)], fill="accent" if g == "d" else "white",
                  color="ink", width=0.7)


STOPS = [
    (0.95, 2.62, pump, ["The sponge", "pump"]),
    (2.65, 2.62, needles, ["Skeletons"]),
    (0.75, 0.9, jelly, ["Comb", "jellies"]),
    (1.8, 0.9, bars, ["The Black", "Sea"]),
    (2.75, 0.9, flat, ["\\textit{Trichoplax}"]),
    (3.7, 0.9, trees, ["Two", "trees"]),
    (4.62, 0.9, cards, ["The cards"]),
]


@figure("a1-04-chapter-map", size=(W, H), aspect="equal",
        alt="A path with seven stops in two rows. Sponges: the sponge pump, skeletons. Animals that move: comb jellies, the Black"
            " Sea, Trichoplax. Who left first: two trees, the cards.")
def chapter_map(c):
    c.view(0, W, 0, H)
    top, low, mid = 2.62, 0.9, 1.72
    turn = np.radians(np.linspace(0, 90, 10))
    r, xr, xl = 0.16, 5.14, 0.17
    c.path([(0.2, top)] + [(xr - r + r * np.sin(t), top - r + r * np.cos(t)) for t in turn]
           + [(xr - r + r * np.cos(t), mid + r - r * np.sin(t)) for t in turn]
           + [(xl + r - r * np.sin(t), mid - r + r * np.cos(t)) for t in turn]
           + [(xl + r - r * np.cos(t), low + r - r * np.sin(t)) for t in turn] + [(5.2, low)], color="muted", width=1.1, arrow="->")
    c.text((1.8, 3.28), "sponges", color="mutedtext")
    c.text((1.75, 1.45), "animals that move", color="mutedtext")
    c.text((4.16, 1.45), "who left first", color="mutedtext")
    for k, (x, y, icon, title) in enumerate(STOPS):
        c.circle((x, y), R, color="ink", width=0.8, fill="white")
        icon(c, x, y)
        lines(c, x, y - R - 0.13, [f"{k + 1}~~{title[0]}", *title[1:]])
