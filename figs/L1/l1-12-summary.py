"""L1, Chapter 12, fig:l1-12-summary (summary.md). The chapter in four pictures without scales. Our own drawing."""

import numpy as np

from _l1_12 import CODE, LAVA, SOIL, cone, ground, lines, rect, say, seed, sign, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.5
PW, PH = 2.50, 1.30


@figure("l1-12-summary", size=(W, H), panels=4, cols=2, aspect="equal",
        alt="Four panels in two rows. Panel a, what was left: a cone that drops seeds on brown soil, and bare black rock with one seed that arrives through the air. Panel b, three ways: the"
            " letters A and B joined by a dashed arrow with a plus, by a zero and by a dashed arrow with a minus. Panel c, a table of chances: two lines that start far apart and meet. Panel"
            " d, which part and when: three bars of growing length, titled soil, number of species and which species.")
def summary(a, b, c, d):
    for p, name in ((a, "what was left"), (b, "three ways"), (c, "a table of chances"), (d, "which part, and when")):
        p.view(0, PW, 0, PH)
        p.caption = name
    ground(a, 0.05, 1.10, 0.34, SOIL, deep=0.16, key="s1")
    cone(a, 0.55, 0.98, 0.40, opened=True)
    for x, y, q in ((0.24, 0.62, 30), (0.52, 0.56, 80), (0.86, 0.66, 140), (0.36, 0.40, 10), (0.74, 0.41, 170)):
        seed(a, x, y, 0.13, q)
    ground(a, 1.40, 2.45, 0.34, LAVA, deep=0.16, key="s2", rough=0.035)
    a.spline([(1.38, 1.10), (1.66, 1.00), (1.84, 0.90)], color="muted", width=1.0, dash="dashed")
    seed(a, 1.94, 0.80, 0.17, 150)
    say(a, 0.575, 0.08, "soil and seeds")
    say(a, 1.925, 0.08, "neither")

    for k, (what, name) in enumerate((("+", "help"), ("0", "tolerance"), ("-", "blocking"))):
        y = 1.08 - 0.42 * k
        say(b, 0.32, y, "A")
        say(b, 1.22, y, "B")
        if what != "0":
            b.path([(0.44, y), (1.10, y)], color="ink", width=1.3, dash="dashed", arrow="->")
        sign(b, 0.76, y, what)
        say(b, 1.50, y, name, pos="right", color="mutedtext")

    c.path([(0.30, 1.22), (0.30, 0.24), (2.40, 0.24)], color="ink", width=0.9)
    t = np.linspace(0, 1.95, 60)
    c.path(np.stack([0.30 + t, 0.62 + 0.55 * np.exp(-2.6 * t)], axis=1), color="ink", width=1.6)
    c.path(np.stack([0.30 + t, 0.62 - 0.33 * np.exp(-2.6 * t)], axis=1), color="ink", width=1.6, dash="dashed")
    say(c, 0.62, 1.10, "one start", pos="right")
    say(c, 0.62, 0.38, "another start", pos="right")
    say(c, 1.35, 0.08, "time")

    d.segment((1.28, 0.22), (1.28, 1.24), color="ink", width=0.9)
    d.path([(1.28, 0.22), (2.46, 0.22)], color="ink", width=0.9, arrow="->")
    for k, (long, name) in enumerate(((0.16, ["soil"]), (0.55, ["number of species"]), (1.05, ["which species"]))):
        y = 1.10 - 0.33 * k
        rect(d, 1.28, y - 0.09, 1.28 + long, y + 0.09, fill=tint("plastid", 0.62 - 0.16 * k), color="ink", width=0.8)
        lines(d, 1.21, y + 0.0725 * (len(name) - 1), name, step=0.145, pos="left")
    say(d, 1.86, 0.08, "time")
