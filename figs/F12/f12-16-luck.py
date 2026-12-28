"""F12, Chapter 16, fig:f12-16-luck (section 2). The numbers of sims/F12/luck/out: 10,000 charms, then 454, then 23, then 1."""

import json
from pathlib import Path

import numpy as np

from _f12_16 import GREY, field, head, say, w
from bhb.figlib import figure

OUT = Path(__file__).resolve().parents[2] / "sims/F12/luck/out"
assert json.loads((OUT / "summary.json").read_text())["look_useful_first_test"] == 454
LEFT = [10000, 454, 23, 1]
W, H = w(1), 2.36
S = 1.46


def square(c, x0, y0, n, hit, seed):
    side = int(np.ceil(np.sqrt(n)))
    step = S / side
    pts = field(x0, y0, side, side, step)[:n]
    pick = np.zeros(n, bool)
    pick[np.random.default_rng(seed).choice(n, hit, replace=False)] = True
    assert len(pts) == n and pick.sum() == hit
    size = step * (0.62 if n > 1000 else 0.50)
    c.stipple(pts[~pick], size, color=GREY)
    c.stipple(pts[pick], size * (1.55 if n > 1000 else 1.3), color="accent")


@figure("f12-16-luck", size=(W, H), aspect="equal",
        alt="Three squares of dots, side by side, with arrows between them. Left: 10,000 small dots, 454 of them coloured, with the words 10,000 charms tested, 454 look useful. Middle: 454 dots, 23 "
            "coloured, with the words tested again, 23 look useful. Right: 23 dots, 1 coloured, with the words tested a third time, 1 looks useful. Under the row it says: none of the charms does "
            "anything.")
def luck(c):
    c.view(0, W, 0, H)
    xs = [0.04, (W - S) / 2, W - S - 0.04]
    words = [("10,000 charms tested", "454 look useful"), ("tested again", "23 look useful"), ("tested a third time", "1 looks useful")]
    y0 = H - 0.05 - S
    for k, x in enumerate(xs):
        square(c, x, y0, LEFT[k], LEFT[k + 1], 7 + k)
        c.polygon([(x - 0.02, y0 - 0.02), (x + S + 0.02, y0 - 0.02), (x + S + 0.02, y0 + S + 0.02), (x - 0.02, y0 + S + 0.02)], color="muted", width=0.7)
        say(c, x + S / 2, y0 - 0.15, words[k][0])
        head(c, x + S / 2, y0 - 0.33, words[k][1], color="accent")
        if k:
            c.arrow((xs[k - 1] + S + 0.07, y0 + S / 2), (x - 0.07, y0 + S / 2), color="accent", width=1.8)
    say(c, W / 2, 0.13, "none of the charms does anything")
