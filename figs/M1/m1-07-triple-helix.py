"""M1, Chapter 7, fig:m1-07-triple-helix (section 2). A short rope of the collagen kind from entry 1CAG, from the side and along its axis."""

import numpy as np

from _m1_07 import ALONG, SHADES, atoms, ball, inch, lead, mp, roll, say, tint, tubes, w
from bhb.figlib import figure

W, H = w(1), 3.27
SIDE = [("N", "CA"), ("CA", "C"), ("C", "O"), ("CA", "CB"), ("CB", "CG"), ("CG", "CD"), ("CD", "N"), ("CG", "OD1")]


@figure("m1-07-triple-helix", size=(W, H), aspect="equal",
        alt="Two views drawn from the coordinates of entry 1CAG. Top: a long rope of three strands in three shades with the N ends at the left. On the front side "
            "the strands fall to the right. A bracket marks the middle, where alanine stands in the place of glycine. Bottom: the rope seen along its axis, three "
            "residues of each chain. Three glycines, marked G, lie at the centre. The rings of proline and hydroxyproline point outward.")
def triple_helix(c):
    inch(c, W, H, 0.28)
    chain, kind = atoms("collagen-triple-helix", "atoms.csv")
    shade = {k: tint("protein", t) for k, t in zip("ABC", SHADES, strict=True)}
    # (a) the rope from the side
    rot, s, at = roll(ALONG, 20), 0.0555, np.array([W / 2, 3.0, 0])
    lines = []
    for k in "ABC":
        ca = np.array([chain[k][i]["CA"] for i in sorted(chain[k])]) @ rot.T
        lines.append(at + s * mp._smooth(ca, 9))
    tubes(c, lines, [shade[k] for k in "ABC"], 6.0, 0.9, cut=5)
    x = [at[0] + s * (rot @ chain[k][15]["CA"])[0] for k in "ABC"]
    lo, hi, y = min(x) - 0.12, max(x) + 0.12, 2.56
    c.path([(lo, y + 0.07), (lo, y), (hi, y), (hi, y + 0.07)], color="accent", width=1.3)
    say(c, (lo + hi) / 2, y - 0.11, "alanine in the place of glycine")
    say(c, 0.10, 2.52, "N ends", pos="right")
    say(c, W - 0.10, 2.52, "C ends", pos="left")
    say(c, 0.02, 3.45, "(a)", pos="right")
    say(c, 0.02, 2.05, "(b)", pos="right")
    # (b) a slice, seen along the axis
    s, at = 0.158, np.array([2.55, 1.10])
    todo, places = [], {}
    for k in "ABC":
        g = min((i for i in chain[k] if i % 3 == 0 and i > 3), key=lambda i: abs(chain[k][i]["CA"][2] + 24.5))
        for i in (g - 1, g, g + 1):
            r = chain[k][i]
            for p, q in SIDE:
                if p in r and q in r:
                    todo.append(((r[p][2] + r[q][2]) / 2, "bond", (r[p], r[q], shade[k])))
            if i < g + 1:
                todo.append(((r["C"][2] + chain[k][i + 1]["N"][2]) / 2, "bond", (r["C"], chain[k][i + 1]["N"], shade[k])))
            for a, look in (("N", "ink"), ("O", "white"), ("OD1", "white")):
                if a in r:
                    todo.append((r[a][2] + 0.4, "atom", (r[a], look)))
            for a in ("CG", "OD1", "CB"):
                if a in r:
                    places[k, i - g, a] = at + s * r[a][:2]
        todo.append((99, "gly", (chain[k][g]["CA"],)))
    for _, what, a in sorted(todo, key=lambda t: t[0]):
        if what == "bond":
            p, q = at + s * a[0][:2], at + s * a[1][:2]
            c.path([p + 0.15 * (q - p), q - 0.15 * (q - p)], color="white", width=5.0)
            c.path([p, q], color=a[2], width=2.8)
        elif what == "atom":
            ball(c, *(at + s * a[0][:2]), 0.040, a[1])
        else:
            p = at + s * a[0][:2]
            ball(c, *p, 0.095, "accent", "white", 0.8)
            c.text(p, r"\textbf{G}", pos="center", color="white")
    for key, spot, words in ((("B", -1, "CG"), (4.02, 1.78), "hydroxyproline"), (("C", 1, "CG"), (4.02, 1.05), "proline")):
        lead(c, (spot[0] - 0.04, spot[1]), places[key] + (0.08, 0.0))
        say(c, *spot, words, pos="right")
    ball(c, 0.20, 1.10, 0.045, "ink")
    say(c, 0.30, 1.10, "nitrogen", pos="right")
    ball(c, 0.20, 0.84, 0.045, "white")
    say(c, 0.30, 0.84, "oxygen", pos="right")
    ball(c, 0.20, 0.55, 0.095, "accent", "white", 0.8)
    c.text((0.20, 0.55), r"\textbf{G}", pos="center", color="white")
    say(c, 0.34, 0.55, "glycine", pos="right")
