"""E4, Chapter 1, fig:e4-01-decay-strip (03-a-crystal-that-traps-uranium.md). 64 atoms after 0, 1, 2 and 3 half-lives. A
random order of the atoms is drawn once, and the first 32, 48 and 56 of it have decayed."""

from _e4_01 import CODE, lattice, say, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 1.95
SIDE = 1.16


@figure("e4-01-decay-strip", size=(W, H), aspect="equal",
        alt="Four squares of 64 circles after 0, 1, 2 and 3 half-lives: 64, 32, 16 and 8 are filled, the others are hollow.")
def decay(c):
    c.view(0, W, 0, H)
    order = list(sh.rng("e4-01-decay", 7).permutation(64))
    gap = (W - 4 * SIDE - 0.02) / 3
    y = 1.08
    for k, gone in enumerate((0, 32, 48, 56)):
        x = 0.01 + SIDE / 2 + k * (SIDE + gap)
        c.polygon([(x - SIDE / 2, y - SIDE / 2), (x + SIDE / 2, y - SIDE / 2), (x + SIDE / 2, y + SIDE / 2), (x - SIDE / 2, y + SIDE / 2)],
                  fill=tint("water", 0.86), color="ink", width=0.9)
        lattice(c, x, y, SIDE - 0.08, SIDE - 0.08, set(order[:gone]), r=0.047)
        say(c, x, y + SIDE / 2 + 0.16, ["start", "1 half-life", "2 half-lives", "3 half-lives"][k])
        yy = 0.24
        half = 0.31
        c.circle((x - half - 0.1, yy), 0.047, fill="ink", color="ink", width=0.8, n=24)
        say(c, x - half + 0.0, yy, f"{64 - gone}", pos="right")
        c.circle((x + half - 0.2, yy), 0.047, fill="white", color="ink", width=0.8, n=24)
        say(c, x + half - 0.1, yy, f"{gone}", pos="right")
