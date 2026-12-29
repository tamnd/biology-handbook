"""M1, Chapter 5, fig:m1-05-ferritin-shell (section 5). One chain of human ferritin, the ball of 24, and the ball cut open (entry 1FHA)."""

import numpy as np

from _m1_05 import chain, frame, inch, ribbon, rod, say, turns, w
from bhb.figlib import figure, tint
from bhb.figlib.mol.protein import _runs

W, H = w(1), 2.75
S = 0.0136          # inches for 0.1 nm in the ball
MARK, OTHER = "accent", "muted"


def rods(copy):
    """The helices of one copy as pieces of their axis: (start, end) every four residues; the loops as thin lines."""
    ca = copy
    axis = ca.copy()
    axis[1:-2] = (ca[:-3] + ca[1:-2] + ca[2:-1] + ca[3:]) / 4
    return axis


def ball(c, x, y, turn, cut=False):
    one = chain("1FHA")
    copies = [one["ca"] @ m.T + t for m, t in turns()]
    mid = np.vstack(copies).mean(0)
    todo = []
    for n, ca in enumerate(copies):
        q = (rods(ca) - mid) @ turn.T
        for a, b, k in _runs(one["kind"]):
            step = 3 if k == "H" else 2
            for i in range(max(a - (k == "C"), 0), b, step):
                j = min(i + step + (0 if k == "H" else 1), b + (k == "C"), len(q) - 1)
                z = q[i:j + 1, 2].mean()
                if (cut and z > 0) or (not cut and z < 0 and np.hypot(*q[i:j + 1, :2].mean(0)) < 45):
                    continue
                todo.append((z, n, k, q[i:j + 1, :2]))
    top = max(t[0] for t in todo)
    low = min(t[0] for t in todo)
    marked = max(range(24), key=lambda n: ((copies[n] - mid) @ turn.T).mean(0) @ np.array([0.5, 0.35, 1.0]))
    for z, n, k, p in sorted(todo, key=lambda t: t[0]):
        colour = MARK if n == marked and not cut else OTHER
        u = (top - z) / (top - low)
        shade = min(0.92, (0.25 if colour == MARK else 0.35) + 0.6 * u)
        line = tint("ink", 0.15 + 0.65 * u) if colour == OTHER else tint(MARK, 0.0)
        wide = (9.5 if k == "H" else 2.2) * S * 72.27
        pts = np.array([x, y]) + S * p
        rod(c, pts, line, wide + 0.7)
        rod(c, pts, tint(colour, shade), wide)


@figure("m1-05-ferritin-shell", size=(W, H), aspect="equal",
        alt="Panel a: one ferritin chain, a bundle of four long helices with a short fifth helix at one end. Panel b: the whole ball of 24 such chains seen from "
            "outside, one of them in a strong colour and the others grey, with four chains meeting round the middle. Panel c: the ball cut in half, so that a "
            "round hollow is visible. Two bars below it give the width of the hollow, 8 nanometres, and of the ball, 13 nanometres.")
def shell(c):
    inch(c, W, H)
    one = chain("1FHA")
    ca = one["ca"]
    long = np.linalg.svd(ca - ca.mean(0))[2]
    ribbon(c, [(one, MARK, 0.38)], frame(np.cross(long[0], long[2]), long[0]), (0.62, 1.60), 0.0315, edge=0.35)
    y = 1.70
    ball(c, 2.28, y, np.eye(3))
    ball(c, 4.32, y, np.eye(3), cut=True)
    say(c, 0.62, 0.16, "(a) one chain")
    say(c, 2.28, 0.16, "(b) 24 chains")
    say(c, 4.32, 0.16, "(c) cut in half")
    for wide, h, words in ((80, 0.66, "8 nm"), (130, 0.44, "13 nm")):
        a = wide * S / 2
        c.path([(4.32 - a, h), (4.32 + a, h)], color="ink", width=1.4)
        c.path([(4.32 - a, h - 0.04), (4.32 - a, h + 0.04)], color="ink", width=1.0)
        c.path([(4.32 + a, h - 0.04), (4.32 + a, h + 0.04)], color="ink", width=1.0)
        say(c, 4.32 - a - 0.06, h, words, pos="left")
