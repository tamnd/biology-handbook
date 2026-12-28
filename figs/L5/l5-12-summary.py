"""L5, Chapter 12, fig:l5-12-summary (summary.md). The chapter on one page: five questions before a sample, and what each
answer looks like in the notebook."""

from _l5_12 import CODE, FOREST, GREEN, die, frame, grass, lines, rosette, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.4
ROWS = [("Where?", "two numbers place each square"), ("What counts?", "two sides in, two sides out"),
        ("Is there a change?", "a line across it"), ("Are there clumps?", "many small, spread-out squares"),
        ("How much work?", "hours, square metres, people")]


@figure("l5-12-summary", size=(W, H), aspect="equal",
        alt="Five rows, each with a drawing, a question and an answer. Where? Two numbers place each square. What counts?"
            " Two sides in, two sides out. Is there a change? A line across it. Are there clumps? Many small, spread-out"
            " squares. How much work? Hours, square metres, people.")
def summary(c):
    import numpy as np
    c.view(0, W, 0, H)
    for k, (q, a) in enumerate(ROWS):
        y = H - 0.36 - 0.66 * k
        c.rounded_rect(0.04, y - 0.29, W - 0.04, y + 0.29, 0.06, color="muted", width=0.7, fill=tint(GREEN, 0.92))
        c.text((0.95, y), "\\strut " + q, pos="right", color="accent")
        c.text((2.5, y), "\\strut " + a, pos="right")
        x = 0.46
        if k == 0:
            die(c, x - 0.15, y, 0.25, 5)
            die(c, x + 0.15, y, 0.25, 2)
        elif k == 1:
            frame(c, x - 0.19, y - 0.19, 0.38, color="ink", width=1.2, fill="white")
            rosette(c, x - 0.19, y + 0.02, 0.1)
            rosette(c, x + 0.05, y - 0.04, 0.1, turn=15)
        elif k == 2:
            c.segment((x - 0.32, y), (x + 0.32, y), color="ink", width=1.2)
            for j in range(4):
                frame(c, x - 0.29 + 0.16 * j, y - 0.05, 0.1, color="ink", width=1.0, fill="white")
        elif k == 3:
            rng = np.random.default_rng(4)
            for u, v, n in ((-0.16, 0.05, 12), (0.17, -0.06, 16)):
                for p, r in rng.normal(0, 0.05, (n, 2)):
                    c.circle((x + u + p, y + v + r), 0.018, color=None, fill="ink", n=8)
        else:
            c.path([(x - 0.27, y + 0.22), (x - 0.27, y - 0.2), (x + 0.27, y - 0.2)], color="ink", width=0.9)
            c.path([(x - 0.27 + 0.0105 * (j + 1), y - 0.2 + 0.0017 * s) for j, s in enumerate(FOREST)], color="ink", width=1.4)
