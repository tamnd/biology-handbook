"""E4, Chapter 16, fig:e4-16-opening-plate (index.md). A cabinet with a drawer for each of twelve periods, and a student who looks at it."""

import numpy as np

from _e4_16 import DARK, ERA, WOOD, ammonite, box, brachiopod, curve, line, oval, say, snail, table, tint, trilobite, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.55
X0, X1, Y0, STEP = 1.22, 3.02, 0.24, 0.258


def tube(c, pts, wide, fill):
    c.polygon(sh.tube(curve(pts, 8), np.interp(np.linspace(0, len(pts) - 1, (len(pts) - 1) * 8 + 1), np.arange(len(pts)), wide)), fill=fill, color="ink", width=0.8)


def student(c, x, y):
    """A student seen from behind, 2.35 high, who reaches for a drawer on the right."""
    trousers, shirt, bag = tint("dna", 0.35), tint("energy", 0.62), tint("ink", 0.45)
    for m in (-1, 1):
        c.polygon(curve([(x + m * 0.10 - 0.09, y), (x + m * 0.10 - 0.08, y + 0.09), (x + m * 0.10 + 0.08, y + 0.09), (x + m * 0.10 + 0.09, y)], 5, True), fill=DARK, color="ink", width=0.7)
        tube(c, [(x + m * 0.09, y + 1.08), (x + m * 0.105, y + 0.60), (x + m * 0.10, y + 0.08)], [0.22, 0.17, 0.14], trousers)
    tube(c, [(x - 0.20, y + 1.80), (x - 0.29, y + 1.45), (x - 0.27, y + 1.12)], [0.13, 0.115, 0.09], shirt)
    c.polygon(oval(x - 0.265, y + 1.04, 0.045, 0.06), fill=tint("membrane", 0.62), color="ink", width=0.7)
    tube(c, [(x + 0.17, y + 1.78), (x + 0.33, y + 1.58), (x + 0.55, y + 1.70)], [0.13, 0.12, 0.09], shirt)
    c.polygon(oval(x + 0.605, y + 1.725, 0.062, 0.042, turn=20), fill=tint("membrane", 0.62), color="ink", width=0.7)
    c.polygon(curve([(x - 0.21, y + 1.02), (x - 0.20, y + 1.40), (x - 0.235, y + 1.78), (x - 0.10, y + 1.90), (x + 0.10, y + 1.90), (x + 0.235, y + 1.78), (x + 0.20, y + 1.40), (x + 0.21, y + 1.02)], 7, True),
              fill=shirt, color="ink", width=0.9)
    c.polygon([(x - 0.05, y + 1.86), (x + 0.05, y + 1.86), (x + 0.05, y + 1.99), (x - 0.05, y + 1.99)], fill=tint("membrane", 0.62), color="ink", width=0.7)
    c.polygon(curve([(x - 0.155, y + 1.20), (x - 0.155, y + 1.68), (x - 0.09, y + 1.78), (x + 0.09, y + 1.78), (x + 0.155, y + 1.68), (x + 0.155, y + 1.20), (x, y + 1.15)], 7, True), fill=bag, color="ink", width=0.9)
    line(c, (x - 0.14, y + 1.45), (x + 0.14, y + 1.45), width=0.8)
    for m in (-1, 1):
        c.polygon(oval(x + m * 0.135, y + 2.13, 0.025, 0.04), fill=tint("membrane", 0.62), color="ink", width=0.6)
    c.polygon(oval(x, y + 2.13, 0.135, 0.165), fill=tint("membrane", 0.62), color="ink", width=0.8)
    c.polygon(curve([(x - 0.12, y + 2.03), (x - 0.15, y + 2.18), (x - 0.10, y + 2.31), (x, y + 2.35), (x + 0.10, y + 2.31), (x + 0.15, y + 2.18), (x + 0.12, y + 2.03), (x, y + 1.99)], 7, True), fill=DARK, color="ink", width=0.8)


@figure("e4-16-opening-plate", size=(W, H), aspect="equal",
        alt="A tall cabinet with twelve wide drawers, taller than the student who stands beside it. Each drawer carries the name of a period, the Cambrian at the bottom and the Quaternary at the top, "
            "in three tints for three eras. Lines lead from four drawers to four round pictures: a trilobite, a shell with two halves and ribs, an ammonite and a tall snail shell.")
def plate(c):
    c.view(0, W, 0, H)
    names = [r["period"] for r in table("periods")]
    assert len(names) == 12
    line(c, (0.05, 0.10), (W - 0.05, 0.10), width=1.2)
    top = Y0 + 12 * STEP
    box(c, X0 - 0.07, 0.10, X1 + 0.07, top + 0.07, WOOD, width=1.0)
    box(c, X0 - 0.12, top + 0.05, X1 + 0.12, top + 0.13, WOOD, width=1.0)
    place = {}
    for k, name in enumerate(names):
        y = Y0 + k * STEP
        tone = ERA["Paleozoic" if k < 6 else "Mesozoic" if k < 9 else "Cenozoic"]
        box(c, X0, y + 0.012, X1, y + STEP - 0.012, tint(tone, 0.72), width=0.7)
        mid = y + STEP / 2
        c.circle((X0 + 0.10, mid), 0.032, fill="white", color="ink", width=0.7, n=24)
        c.circle((X1 - 0.10, mid), 0.032, fill="white", color="ink", width=0.7, n=24)
        say(c, (X0 + X1) / 2, mid, name)
        place[name] = mid
    student(c, 0.48, 0.10)
    for name, y, draw, word in (("Cambrian", 0.56, lambda x, y: trilobite(c, x, y, 0.56, 90), ["trilobite"]), ("Permian", 1.37, lambda x, y: brachiopod(c, x, y - 0.09, 0.47), ["shell with", "two halves"]),
                                ("Jurassic", 2.18, lambda x, y: ammonite(c, x + 0.02, y, 0.55), ["ammonite"]), ("Neogene", 2.99, lambda x, y: snail(c, x, y, 0.60), ["tall snail"])):
        x = 3.98
        line(c, (X1 - 0.10, place[name]), (x - 0.37, y), width=0.7)
        c.circle((X1 - 0.10, place[name]), 0.032, fill="ink", color="ink", width=0.7, n=24)
        c.circle((x, y), 0.37, fill="white", color="ink", width=1.0, n=60)
        draw(x, y)
        say(c, x + 0.42, y + 0.0825 * (len(word) - 1), word, pos="right")
