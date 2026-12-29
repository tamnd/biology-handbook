"""L1, Chapter 11, fig:l1-11-paine-strip (03-the-sea-star-of-mukkaw-bay.md). One piece of rock in four steps after the sea
star is taken off, drawn after the account of Paine (1966). A drawing: sizes and numbers are chosen by eye."""

import math

from _l1_11 import CODE, ROCK, barnacle, chiton, limpet, mussel, rect, sea_star, seaweed, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = w(1), 3.5
X, Y = 2.5, 1.32
STAR, CHITON, LIMPET, WEEDS = (0.86, 0.66), (1.72, 0.92), (1.74, 0.36), ((2.24, 0.24), (2.10, 0.70), (0.21, 0.82))


def spots(key, tries, sizes, room):
    """Places for round things that do not touch each other or the things in `room` (x, y, radius)."""
    g = sh.rng("rock", key)
    out = []
    for _ in range(tries):
        r = g.uniform(*sizes)
        x, y = g.uniform(r + 0.02, X - r - 0.02), g.uniform(r + 0.02, Y - r - 0.02)
        if all(math.hypot(x - a, y - b) > r + q + 0.012 for a, b, q in [*room, *out]):
            out.append((x, y, r))
    return out


def rock(c, words):
    c.view(0, X, 0, Y)
    rect(c, 0, 0, X, Y, fill=ROCK, color="ink", width=0.7)
    c.caption = words


@figure("l1-11-paine-strip", size=(W, H), panels=4, cols=2, aspect="equal",
        alt="Four drawings of one piece of rock. a: a sea star, barnacles, a few mussels, a chiton, a limpet, a seaweed and bare rock. b: no sea star, and barnacles on most of the rock."
            " c: small mussels between the barnacles, little seaweed. d: mussels from edge to edge.")
def paine_strip(*cs):
    a, b, d, e = cs
    rock(a, "with the sea star")
    keep = [(*STAR, 0.52), (*CHITON, 0.25), (*LIMPET, 0.17), *[(x, y + 0.16, 0.22) for x, y in WEEDS]]
    few = [(1.38, 1.14, 95), (1.50, 1.18, 80), (0.18, 0.22, 100), (0.30, 0.18, 85)]
    for k, (x, y, r) in enumerate(spots(1, 260, (0.055, 0.08), [*keep, *[(x, y, 0.13) for x, y, _ in few]])[:17]):
        barnacle(a, x, y, r, key=k)
    for x, y, t in few:
        mussel(a, x, y, 0.22, t)
    chiton(a, *CHITON, 0.44, 70)
    limpet(a, *LIMPET, 0.14)
    for x, y in WEEDS:
        seaweed(a, x, y, 0.42)
    sea_star(a, *STAR, 0.98, 80)
    rock(b, "first months without it")
    keep = [(*CHITON, 0.25), (*LIMPET, 0.17), (WEEDS[0][0], WEEDS[0][1] + 0.16, 0.22)]
    for k, (x, y, r) in enumerate(spots(2, 5000, (0.055, 0.085), keep)):
        barnacle(b, x, y, r, key=k)
    chiton(b, *CHITON, 0.44, 70)
    limpet(b, *LIMPET, 0.14)
    seaweed(b, *WEEDS[0], 0.42)
    rock(d, "the next year")
    keep = [(WEEDS[0][0], WEEDS[0][1] + 0.10, 0.15)]
    young = spots(4, 4000, (0.066, 0.080), keep)[:74]
    for k, (x, y, r) in enumerate(spots(3, 5000, (0.045, 0.075), [*keep, *young])):
        barnacle(d, x, y, r, key=k)
    for k, (x, y, r) in enumerate(young):
        mussel(d, x, y, 2.7 * r, 60 + 23 * k % 60)
    seaweed(d, *WEEDS[0], 0.26, width=1.3)
    rock(e, "later")
    g = sh.rng("bed")
    rows, cols = 7, 20
    for i in range(rows):
        for j in range(cols):
            x = 0.09 + (j + 0.5 * (i % 2)) * (X - 0.18) / (cols - 0.5)
            y = Y - 0.15 - i * (Y - 0.30) / (rows - 1)
            mussel(e, x + g.uniform(-0.008, 0.008), y + g.uniform(-0.012, 0.012), g.uniform(0.255, 0.285), 90 + g.uniform(-10, 10))
