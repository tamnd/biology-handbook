"""E4, Chapter 16, fig:e4-16-draws (02-more-shells-more-kinds.md). A made-up sea of 24 kinds, sampled four times by a computer."""

import random

from _e4_16 import brachiopod, say, tint, w
from bhb.figlib import figure

W, H = w(1), 1.56
FINDS, KINDS = (10, 40, 160, 640), (7, 15, 23, 24)


def samples():
    """The kinds in each of the four samples; the share of the kind i goes as 1/i."""
    q = [1 / i for i in range(1, 25)]
    assert abs(q[0] / sum(q) - 0.265) < 0.0005 and abs(q[-1] / sum(q) - 0.011) < 0.0005
    finds = random.Random(1).choices(range(24), q, k=FINDS[-1])      # one row of finds; each sample is its first part
    out = [set(finds[:n]) for n in FINDS]
    assert tuple(map(len, out)) == KINDS, [len(s) for s in out]
    return out


@figure("e4-16-draws", size=(W, H), aspect="equal",
        alt="Four panels with the same sea of 24 kinds of shells, drawn as 24 small places in a grid. Panel a, after 10 finds: 7 places are filled. Panel b, after 40 finds: 15 are filled. "
            "Panel c, after 160 finds: 23 are filled. Panel d, after 640 finds: all 24 are filled.")
def draws(c):
    c.view(0, W, 0, H)
    pitch, d = 1.33, 0.192
    for k, found in enumerate(samples()):
        x = 0.66 + pitch * k
        say(c, x, H - 0.13, f"({'abcd'[k]})~~{FINDS[k]} finds")
        for i in range(24):
            u, v = x + (i % 6 - 2.5) * d, 1.13 - (i // 6) * d
            if i in found:
                brachiopod(c, u, v - 0.035, 0.155, ribs=5, fill=tint("accent", 0.55), width=0.45)
            else:
                c.circle((u, v), 0.03, fill="white", color="muted", width=0.7, n=20)
        say(c, x, 0.22, f"{KINDS[k]} kinds")
