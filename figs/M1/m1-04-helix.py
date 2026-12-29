"""M1, Chapter 4, fig:m1-04-helix (section 3). The helix of the B1 domain of protein G, from the side and from its end."""

import numpy as np

from _m1_04 import View, axis_of, frame, gb1, hbond, head, inch, say, spin, sticks
from bhb.figlib import figure

W, H = 5.29, 2.65


@figure("m1-04-helix", size=(W, H), alt="Two views of the same alpha helix. Left, from the side: a right-handed coil of 14 residues, from the amino end on "
        "the left to the carboxyl end on the right, with side chains pointing out and ten dashed hydrogen bonds that run along the helix. A brace marks one "
        "turn, 0.54 nanometres. Right, from the end: the backbone is a ring and the side chains, numbered 1 to 8, stand round it like the points of a star, about 100 degrees from each to the next.")
def helix(c):
    inch(c)
    c.view(0, W, 0, H)
    ch, _, _ = gb1()
    ax = axis_of(ch, 23, 36)
    ids = range(23, 37)
    mid = np.mean([ch[i]["CA"] for i in ids], axis=0)
    rot = spin(frame(ax, [0, 0, 1]), 0, 20)
    s, y = 0.142, 1.42
    v = View(c, rot, mid, (1.78, y), s)
    bonds = [(d, v.depth(ch[d]["H"]) + v.depth(ch[d - 4]["O"])) for d in range(27, 37)]
    for d, z in bonds:
        if z < 0:
            hbond(v, ch, d, d - 4, width=1.0)
    sticks(v, ch, ids, cue=0.72)
    for d, z in bonds:
        if z >= 0:
            hbond(v, ch, d, d - 4, width=1.6)
    say(c, v(ch[23]["N"])[0] - 0.02, y + 0.12, "N")
    say(c, v(ch[36]["C"])[0] + 0.12, y + 0.32, "C")
    c.brace((1.78 + 5.4 * s / 2, 0.52), (1.78 - 5.4 * s / 2, 0.52), label="one turn, 0.54 nm", math=False)
    head(c, 1.78, H - 0.14, "From the side")
    head(c, 4.35, H - 0.14, "From the end")
    e = np.array([rot[1], rot[2], rot[0]])
    s, at = 0.165, np.array([4.35, y - 0.05])
    ids = range(24, 32)
    far = np.mean([ch[i]["CA"] for i in ids], axis=0)
    w = View(c, e, far, at, s)
    sticks(w, ch, ids, dot=0.05, cue=0.55)
    for k, i in enumerate(ids):
        q = w(ch[i]["CB"])
        c.text(q + 0.155 * (q - at) / np.linalg.norm(q - at), str(k + 1))
