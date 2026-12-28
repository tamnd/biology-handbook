"""A1, Chapter 10, fig:a1-10-crayfish-limbs (section 4). The nineteen pairs of limbs of a crayfish in one row, from front to back, under a body that is
drawn out in length. The count follows Huxley 1880, without the eye-stalks."""

import numpy as np

from _a1_10 import GREY, PALE, limb, line, say, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.85
X0, STEP = 0.30, 0.262
ROW = [("small feeler", 0.75), ("feeler", 0.85), ("jaw", 0.85), ("plate", 0.72), ("plate", 0.78), ("jaw leg", 0.72), ("jaw leg", 0.86), ("jaw leg", 1.0), ("claw", 1.0),
       *[("leg", 0.92)] * 4, *[("paddle", 1.02)] * 5, ("fan", 0.92)]
JOBS = [("feel", 2), ("eat", 6), ("grip", 1), ("walk", 4), ("swim", 5), ("steer", 1)]


@figure("a1-10-crayfish-limbs", size=(W, H), aspect="equal",
        alt="A crayfish from the side with its head on the left, drawn out in length, with one limb of each pair below it in a row. From front to back: two pairs of feelers, six pairs of small "
            "jaws and jaw legs, one pair of large claws in colour, four pairs of thin walking legs, five pairs of small paddles, and one pair of broad plates at the tail. Brackets below give the jobs "
            "and the numbers: feel 2, eat 6, grip 1, walk 4, swim 5, steer 1.")
def limbs(c):
    c.view(0, W, 0, H)
    xs = X0 + STEP * np.arange(19)
    y = 1.92
    # the body: a shield over the head and the limbs of the thorax, then six rings and the tail plate
    e = xs[12] + STEP * 0.62
    for k in range(6):
        a = e + (xs[18] + 0.10 - e) * k / 6
        b = e + (xs[18] + 0.10 - e) * (k + 1) / 6
        c.polygon(sh.spline([(a - 0.02, y), (a + 0.0, y + 0.40), ((a + b) / 2, y + 0.47), (b + 0.03, y + 0.38), (b + 0.05, y + 0.10), (b - 0.02, y - 0.02)], 6), fill=PALE, color="ink", width=0.8)
    back = sh.spline([(0.02, y + 0.44), (0.46, y + 0.47), (1.3, y + 0.66), (2.4, y + 0.68), (3.2, y + 0.56), (e + 0.02, y + 0.42), (e + 0.03, y + 0.06)], 10)
    c.polygon([*back.tolist(), (e - 0.06, y), (0.32, y), (0.20, y + 0.14), (0.24, y + 0.34)], fill=PALE, color="ink", width=1.0)
    line(c, (1.90, y + 0.68), (1.98, y + 0.42), (2.15, y + 0.20), color="ink", width=0.8)
    c.circle((0.50, y + 0.30), 0.055, fill="ink", color=None)
    for x, (kind, s) in zip(xs, ROW, strict=True):
        limb(c, x, y, s, kind, fill="accent" if kind == "claw" else GREY)
    k = 0
    for job, n in JOBS:
        a, b = xs[k] - 0.10, xs[k + n - 1] + 0.10
        c.path([(a, 0.66), (a, 0.58), (b, 0.58), (b, 0.66)], color="ink", width=0.9)
        say(c, (a + b) / 2, 0.42, job)
        say(c, (a + b) / 2, 0.20, str(n))
        k += n
