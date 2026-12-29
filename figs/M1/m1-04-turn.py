"""M1, Chapter 4, fig:m1-04-turn (section 5). The first hairpin of the B1 domain of protein G, its turn, and the second common type."""

import numpy as np

from _m1_04 import View, build, frame, gb1, hbond, head, inch, ribbon, say, spin, sticks
from bhb.figlib import figure

W, H = 5.29, 2.6


def close(c, ch, ids, at, s, tilt):
    """Four residues of a turn, open side down."""
    ca = [ch[i]["CA"] for i in ids]
    rot = spin(frame(ca[3] - ca[0], (ca[1] + ca[2] - ca[0] - ca[3]) / 2), 0, tilt)
    v = View(c, rot, np.mean(ca, axis=0), at, s)
    sticks(v, ch, ids, dot=0.055, width=1.8)
    hbond(v, ch, ids[3], ids[0], width=1.6)
    return v


@figure("m1-04-turn", size=(W, H), alt="Three drawings. Left: two flat arrows side by side that point in opposite directions, joined at one end by a short coloured loop. Middle: four "
        "residues that make a turn of the first type, numbered 1 to 4, with a dashed hydrogen bond from the NH of residue 4 to the oxygen of residue 1. Right: a turn of the second type with "
        "the same bond, in which the oxygen of residue 2 points to the other side and residue 3 has no side chain.")
def turn(c):
    inch(c)
    c.view(0, W, 0, H)
    ch, _, kind = gb1()
    head(c, 0.85, H - 0.14, "A hairpin")
    head(c, 2.70, H - 0.14, "Type I")
    head(c, 4.45, H - 0.14, "Type II")
    a = np.mean([ch[i]["CA"] for i in (3, 4, 17, 18)], axis=0)
    b = np.mean([ch[i]["CA"] for i in (9, 10, 11, 12)], axis=0)
    ids = range(2, 20)
    x = np.mean([ch[i]["CA"] for i in range(14, 19)], axis=0) - np.mean([ch[i]["CA"] for i in range(3, 8)], axis=0)
    rot = frame(x - (x @ (b - a)) * (b - a) / ((b - a) @ (b - a)), b - a)
    pts = np.array([ch[i]["CA"] for i in ids])
    v = View(c, rot, pts.mean(axis=0), (0.85, 1.22), 0.066)
    ribbon(v, ch, kind, ids=ids)
    c.path([v(ch[i]["CA"]) for i in (9, 10, 11, 12)], color="accent", width=2.6, smooth=True)
    say(c, v(ch[2]["CA"])[0], v(ch[2]["CA"])[1] - 0.14, "N")
    say(c, v(ch[19]["CA"])[0], v(ch[19]["CA"])[1] - 0.14, "C")
    one = build([(-120, 130), (-60, -30), (-90, 0), (-120, 130)])
    v = close(c, one, range(1, 5), (2.70, 1.30), 0.19, 4)
    number(c, v, one, range(1, 5), {3: (0.12, 0.02)})
    two = build([(-120, 130), (-60, 120), (80, 0), (-120, 130)])
    del two[3]["CB"]
    v = close(c, two, range(1, 5), (4.45, 1.30), 0.19, 25)
    number(c, v, two, range(1, 5))


def number(c, v, ch, ids, put={}):
    mid = np.mean([v(ch[i]["CA"]) for i in ids], axis=0)
    for k, i in enumerate(ids):
        p = v(ch[i]["CA"])
        d = p - mid
        c.text(p + put.get(k, -0.13 * d / np.linalg.norm(d)), str(k + 1), color="muted")
