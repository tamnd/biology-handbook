"""M2, Chapter 6, fig:m2-06-synthase-closes. Citrate synthase of chicken heart, open (5CSC) and closed (5CTS), from one direction."""

import numpy as np
from _m2_06 import atoms, chain, frame, inch, lines, ribbon, rot
from bhb.figlib import figure

AXIS = np.array([0.54, 0.75, 0.37])  # the axis about which the small domain turns, in the frame of 5CTS
S = 0.0335  # inches for 0.1 nm


def stretches(ch):
    """The runs of residues of one domain, each with its colour."""
    out, a = [], 0
    for i in range(1, len(ch["domain"]) + 1):
        if i == len(ch["domain"]) or ch["domain"][i] != ch["domain"][a]:
            out.append((a, i - 1, "accent" if ch["domain"][a] == "small" else "muted"))
            a = i
    return out


@figure(
    "m2-06-synthase-closes",
    size=(5.33, 2.9),
    alt=(
        "Two ribbon drawings of one chain of citrate synthase, side by side and seen from the same side. The large domain, in"
        " grey, lies the same way in both. The small domain, in colour, stands off from it on the left, with an empty cleft"
        " between them. On the right it has turned towards the large domain, and two small molecules drawn as black sticks lie"
        " buried in the closed cleft."
    ))
def closes(c):
    inch(c)
    a, b = chain("5CSC"), chain("5CTS")
    small = np.array([d == "small" for d in b["domain"]])
    way = b["ca"][small].mean(0) - b["ca"][~small].mean(0)
    view = rot(ay=-45) @ frame(np.cross(way, AXIS), way)
    mid = b["ca"].mean(0)
    for x, ch, lig in ((0, a, []), (2.72, b, [(*atoms("5CTS", g), "ink", 0.5) for g in ("OAA", "CMC")])):
        ribbon(c, [(ch, stretches(ch), 0.0)], view, (x, 0), S, small=lig, centre=mid)
    lines(c, (0, -1.32), "open, empty")
    lines(c, (2.72, -1.32), "closed on two molecules")
    c.text((0.62, 0.62), "cleft")
