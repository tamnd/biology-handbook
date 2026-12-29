"""M1, Chapter 5, fig:m1-05-contact-map (section 2). The contacts of myoglobin, computed from entry 1MBN, and two helices that cross."""

import numpy as np

from _m1_05 import GREY, SHADE, ball, capsule, chain, inch, lead, say, w
from bhb.figlib import figure, tint
from bhb.figlib.tikz import MAIN

W, H = w(1), 3.55
X0, Y0, SIDE = 0.62, 0.78, 2.62


def contacts(limit=8.0, apart=4):
    ca = chain("1MBN")["ca"]
    d = np.linalg.norm(ca[:, None] - ca, axis=2)
    i, j = np.nonzero(np.triu(d < limit, apart))
    return i + 1, j + 1


@figure("m1-05-contact-map", size=(W, H), aspect="equal",
        alt="Left: a square map with residue numbers from 1 to 153 on both axes. Dots lie along the diagonal where the helices are, and in several short stripes "
            "away from it. Three stripes are named: B and E, A and H, F and H. Right: two rods that cross, one named B and one named E, with six pairs of dots "
            "joined by dashed lines at the place where they cross.")
def contact_map(c):
    inch(c, W, H)
    k = SIDE / 154

    def at(i, j):
        return X0 + k * i, Y0 + k * j

    c.path([at(0, 0), at(154, 0), at(154, 154), at(0, 154)], closed=True, color="ink", width=0.6, fill="white")
    c.path([at(0, 0), at(154, 154)], color="light", width=0.6)
    seg = chain("1MBN")["segment"]
    for letter in "ABCDEFGH":
        n = [i + 1 for i, s in enumerate(seg) if s == letter]
        (a, _), (b, _) = at(n[0] - 0.5, 0), at(n[-1] + 0.5, 0)
        c.polygon([(a, Y0 - 0.10), (b, Y0 - 0.10), (b, Y0 - 0.035), (a, Y0 - 0.035)], fill=SHADE, color="accent", width=0.5)
        say(c, (a + b) / 2, Y0 - 0.20, letter)
    i, j = contacts()
    assert len(i) == 262
    for p, q in zip(i, j, strict=True):
        for u in ((p, q), (q, p)):
            c.circle(at(*u), 0.0125, fill="ink", color=None, layer=MAIN)
    for t in (1, 50, 100, 150):
        c.path([at(t, 0), (at(t, 0)[0], Y0 - 0.03)], color="ink", width=0.5)
        c.label((X0 + k * t, Y0 - 0.30), str(t), pos="below", gap=0)
        c.path([at(0, t), (X0 - 0.03, at(0, t)[1])], color="ink", width=0.5)
        c.label((X0 - 0.04, Y0 + k * t), str(t), pos="left", gap=1.5)
    say(c, X0 + SIDE / 2, 0.14, "number of the residue")
    for (px, py), (qx, qy), words in (((30, 65), (22, 88), "B and E"), ((13, 128), (36, 141), "A and H"), ((87, 141), (74, 127), "F and H")):
        lead(c, at(px, py), at(qx, qy + (4 if words == "F and H" else -4)))
        say(c, *at(qx, qy), words, pos="center" if words != "A and H" else "right")
    say(c, 0.12, 3.44, "(a)")
    say(c, 3.52, 3.44, "(b)")
    # two helices that cross
    x, y = 4.40, 1.95
    down = np.array([(-0.33, -0.27), (-0.12, -0.33), (0.10, -0.27), (0.31, -0.33), (-0.02, -0.20), (0.20, -0.20)])
    up = np.array([(-0.21, 0.13), (-0.06, 0.24), (0.07, 0.36), (0.20, 0.48), (-0.02, 0.12), (0.12, 0.27)])
    capsule(c, (x - 0.66, y - 0.30), (x + 0.66, y - 0.30), 0.34, tint("muted", 0.72))
    capsule(c, (x - 0.46, y - 0.02), (x + 0.44, y + 0.72), 0.34, SHADE)
    for p, q in zip(down, up, strict=True):
        c.path([(x + p[0], y + p[1]), (x + q[0], y + q[1])], color="ink", width=0.8, dash="dashed", layer=MAIN)
        ball(c, x + p[0], y + p[1], 0.038, fill=GREY)
        ball(c, x + q[0], y + q[1], 0.038, fill="accent")
    say(c, x - 0.02, y + 0.68, "B")
    say(c, x, y - 0.60, "E")
    say(c, x, y - 1.00, "each touch is")
    say(c, x, y - 1.19, "one dot in the map")
