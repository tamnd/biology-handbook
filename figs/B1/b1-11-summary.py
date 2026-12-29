"""B1, Chapter 11, fig:b1-11-summary (summary.md). Nine cells or groups of cells at one scale, each with its habit."""

import math

import numpy as np

from _b1_11 import GREEN, GREY, PALE, comma, curl, oval, rod, say, screw_line, w, wavy
from bhb.figlib import bio, figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.50
U = 0.150                   # inches for one micrometre
X = [0.88, W / 2, W - 0.88]
Y = [3.02, 1.92, 0.82]


@figure("b1-11-summary", size=(W, H), aspect="equal",
        alt="Nine cells or groups of cells in three rows, all at one scale, with a bar of two micrometres. Escherichia coli, a rod with flagella, takes up the last oxygen. Prochlorococcus, a tiny ball, lives by light. "
            "Streptomyces, a branched thread with a chain of spores, smells of earth. Bacillus, a rod with an endospore inside, waits. Leptospira, a long thin screw, drills. Myxococcus, a slender rod, hunts in a crowd. "
            "Bdellovibrio, a tiny comma with one tail, hunts from within. Deinococcus, four balls in a packet, mends its DNA. Gemmata, a large ball with a folded membrane, has folded rooms.")
def summary(c):
    c.view(0, W, 0, H)
    names = [("Escherichia coli", "takes the last oxygen"), ("Prochlorococcus", "lives by light"), ("Streptomyces", "smells of earth"),
             ("Bacillus", "makes a cell that waits"), ("Leptospira", "drills like a screw"), ("Myxococcus", "hunts in a crowd"),
             ("Bdellovibrio", "hunts from within"), ("Deinococcus", "mends its DNA"), ("Gemmata", "has folded rooms")]
    for i, (name, habit) in enumerate(names):
        x, y = X[i % 3], Y[i // 3]
        say(c, x, y - 0.36, r"\textit{" + name + "}")
        say(c, x, y - 0.53, habit)
    x, y = X[0], Y[0]
    for a in (165, 180, 196):
        c.path(wavy((x - 0.10, y), a, 0.55, 0.035, 2.5), color="ink", width=0.7)
    rod(c, x + 0.06, y, 2.4 * U, 0.9 * U, 5, fill=GREY)
    c.circle((X[1], Y[0]), 0.3 * U, fill=GREEN, color="ink", width=0.8)
    x = X[2]
    c.spline([(x - 0.55, y - 0.12), (x - 0.30, y - 0.02), (x - 0.10, y - 0.05), (x + 0.10, y + 0.06)], color="ink", width=3.4, cap="round")
    c.spline([(x - 0.30, y - 0.02), (x - 0.34, y + 0.12), (x - 0.50, y + 0.20)], color="ink", width=3.4, cap="round")
    for k in range(5):
        c.circle((x + 0.18 + 0.105 * k, y + 0.09 + 0.022 * k), 0.40 * U, fill=PALE, color="ink", width=0.8)
    x, y = X[0], Y[1]
    rod(c, x, y, 3.5 * U, 0.95 * U, -4, fill=GREY)
    c.polygon(sh.place(sh.capsule(1.2 * U, 0.68 * U, 40), (x + 0.10, y - 0.007), -4), fill="white", color="ink", width=1.6)
    x = X[1]
    c.path(screw_line((x - 5 * U, y - 0.05), (x + 5 * U, y + 0.05), 0.7 * U, 0.024), color="ink", width=1.3)
    x = X[2]
    rod(c, x, y, 5 * U, 0.55 * U, 3, fill=tint("signal", 0.62))
    x, y = X[0], Y[2]
    comma(c, x + 0.12, y, 1.1 * U, 0.35 * U, 10, tail=0.42, fill="accent", color="accent")
    x = X[1]
    for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        c.circle((x + dx * 0.80 * U, y + dy * 0.80 * U), 0.80 * U, fill=GREY, color="ink", width=1.2)
    x = X[2]
    c.circle((x, y), 1.1 * U, fill=PALE, color="ink", width=1.0)
    t = np.linspace(math.radians(130), math.radians(410), 40)
    c.path(np.stack([x + 0.62 * U * np.cos(t), y + 0.62 * U * np.sin(t)], axis=1), color="ink", width=1.4)
    bio.scale_bar(c, (0.08, 0.10), 2 * U, pos="right", text=r"2 µm")
