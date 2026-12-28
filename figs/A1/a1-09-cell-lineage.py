"""A1, Chapter 9, fig:a1-09-cell-lineage (section 4). The first divisions of the egg of Caenorhabditis elegans after Sulston and others 1983, and the
six skin cells P3.p to P8.p after the laser work of Sulston and White 1980."""

from _a1_09 import SHADE, say, w
from bhb.figlib import figure

W, H = w(1), 3.55
FATES = {"AB": ("skin,", "nerves, part", "of throat"), "MS": ("throat,", "muscle"), "E": ("gut", "only"), "C": ("skin,", "muscle"), "D": ("muscle",), "P4": ("germ", "cells")}


def cell(c, x, y, name, on=False):
    c.circle((x, y), 0.145, fill=SHADE if on else "white", color="accent" if on else "ink", width=1.2 if on else 0.9)
    c.text((x, y), name)


@figure("a1-09-cell-lineage", size=(W, H), aspect="equal",
        alt="Two panels. In the first, a tree of cells starts with the egg. It divides into AB and P1. P1 divides into EMS and P2, EMS into MS and E, P2 into C and P3, "
            "P3 into D and P4. The ends carry words: AB skin, nerves and part of the throat; MS throat and muscle; E the gut only; C skin and muscle; D muscle; P4 germ cells. "
            "The second panel shows six cells in a row, P3.p to P8.p. In the worm left whole, P5.p, P6.p and P7.p make 7, 8 and 7 cells. In the worm with P6.p killed by a laser, "
            "P4.p, P5.p and P7.p make 7, 8 and 7 cells.")
def lineage(c):
    c.view(0, W, 0, H)
    top, dy = H - 0.18, 0.335
    x = {"AB": 0.55, "MS": 1.52, "E": 2.28, "C": 3.10, "D": 3.95, "P4": 4.78}
    x["P3"] = (x["D"] + x["P4"]) / 2
    x["P2"] = (x["C"] + x["P3"]) / 2
    x["EMS"] = (x["MS"] + x["E"]) / 2
    x["P1"] = (x["EMS"] + x["P2"]) / 2
    x["egg"] = (x["AB"] + x["P1"]) / 2
    row = {"egg": 0, "AB": 1, "P1": 1, "EMS": 2, "P2": 2, "MS": 3, "E": 3, "C": 3, "P3": 3, "D": 4, "P4": 4}
    y = {k: top - dy * v for k, v in row.items()}
    for m, kids in (("egg", ("AB", "P1")), ("P1", ("EMS", "P2")), ("EMS", ("MS", "E")), ("P2", ("C", "P3")), ("P3", ("D", "P4"))):
        a, b = kids
        h = y[a] + 0.19
        c.path([(x[a], y[a]), (x[a], h), (x[b], h), (x[b], y[b])], color="ink", width=0.9)
        c.segment((x[m], y[m]), (x[m], h), color="ink", width=0.9)
    low = top - 4 * dy
    for k, words in FATES.items():
        if y[k] > low:
            c.segment((x[k], y[k]), (x[k], low - 0.10), color="muted", width=0.6)
        for j, t in enumerate(words):
            say(c, x[k], low - 0.25 - 0.165 * j, t)
    for k in row:
        if k in ("EMS", "egg"):
            c.rounded_rect(x[k] - 0.21, y[k] - 0.125, x[k] + 0.21, y[k] + 0.125, 0.12, fill="white", color="ink", width=0.9)
            c.text((x[k], y[k]), k)
        else:
            cell(c, x[k], y[k], k, on=k == "E")
    say(c, 0.02, H - 0.13, "(a)", pos="right")
    # (b) six cells
    y0 = 1.02
    say(c, 0.02, y0, "(b)", pos="right")
    xs = [1.62 + 0.68 * k for k in range(6)]
    for k, xx in enumerate(xs):
        say(c, xx, y0, f"P{k + 3}.p")
    for yy, words, made, dead in ((0.68, "left whole", {2: 7, 3: 8, 4: 7}, None), (0.24, "P6.p killed", {1: 7, 2: 8, 4: 7}, 3)):
        say(c, 0.02, yy, words, pos="right")
        c.segment((xs[0], yy), (xs[-1], yy), color="muted", width=0.7)
        for k, xx in enumerate(xs):
            on = k in made
            c.circle((xx, yy), 0.155, fill=SHADE if on else "white", color="accent" if on else "ink", width=1.2 if on else 0.8, dash="dashed" if k == dead else "solid")
            if on:
                c.text((xx, yy), str(made[k]))
            if k == dead:
                for sg in (1, -1):
                    c.segment((xx - 0.085, yy - 0.085 * sg), (xx + 0.085, yy + 0.085 * sg), color="ink", width=1.4)
