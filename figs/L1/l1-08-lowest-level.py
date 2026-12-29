"""L1, Chapter 8, fig:l1-08-lowest-level. The model of mod:l1-08-lowest-level with made-up numbers: A grows at most 1.0
per day with k = 4, B at most 0.6 per day with k = 1, and the loss is 0.2 per day. In (b) fresh water with 10 units of
silica flows in at the rate of the loss."""

import numpy as np

from _l1_08 import CODE, frame, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.1
A, B, LOSS, INFLOW = (1.0, 4.0), (0.6, 1.0), 0.2, 10.0


def grow(sp, r):
    return sp[0] * r / (sp[1] + r)


def run(days=100, dt=0.01, start=(10.0, 1.0, 0.02)):
    r, a, b = start
    out = [(0.0, r, a, b)]
    for k in range(int(days / dt)):
        ga, gb = grow(A, r), grow(B, r)
        r, a, b = r + dt * (LOSS * (INFLOW - r) - ga * a - gb * b), a + dt * a * (ga - LOSS), b + dt * b * (gb - LOSS)
        if (k + 1) % 25 == 0:
            out.append(((k + 1) * dt, r, a, b))
    return np.array(out)


@figure("l1-08-lowest-level", size=(W, H), panels=2, aspect="auto",
        alt="Growth per day against silica for two made-up species; the curves cross near 3.5 and meet the line of the loss, 0.2, at 1.0 for A and at 0.5 for B. Beside it one flask over 100"
            " days: A rises first and then goes, B takes its place, and the silica settles at 0.5.")
def lowest_level(a, b):
    a.caption, b.caption = "growth and loss", "one flask"
    a.view(-1.0, 8.6, -0.18, 0.86)
    x = np.linspace(0, 8, 120)
    a.path(np.stack([x, grow(A, x)], axis=1), color="accent", width=1.6)
    a.path(np.stack([x, grow(B, x)], axis=1), color="ink", width=1.6)
    a.segment((0, LOSS), (8.2, LOSS), color="muted", width=1.2, dash="dashed")
    a.text((8.2, LOSS), "loss", pos="above left", gap=2, color="mutedtext")
    a.text((6.6, grow(A, 6.6)), "A", pos="above left", gap=2, color="accent")
    a.text((6.9, grow(B, 6.9)), "B", pos="below right", gap=3)
    for q, colour in ((1.0, "accent"), (0.5, "ink")):
        a.segment((q, 0), (q, LOSS), color=colour, width=0.9, dash="dotted")
        a.point((q, LOSS), r=2.2, color=colour)
    frame(a, (0, 8), (0, 0.7), "silica (micromoles per litre)", "growth per day", xticks=(0.5, 1, 2, 4, 6, 8), xticklabels=["$0.5$", "$1$", "$2$", "$4$", "$6$", "$8$"], yticks=(0, 0.2, 0.4, 0.6), over=(0.04, 0.05))
    b.view(-12, 108, -2.55, 12.3)
    t, r, na, nb = run().T
    assert r[-1] < 0.55 and nb[-1] > 9 and na[-1] < 0.6, (r[-1], na[-1], nb[-1])
    b.path(np.stack([t, r], axis=1), color="muted", width=1.4, dash="dashed")
    b.path(np.stack([t, na], axis=1), color="accent", width=1.6)
    b.path(np.stack([t, nb], axis=1), color="ink", width=1.6)
    b.text((30, float(np.interp(30, t, na))), "A", pos="above", gap=3, color="accent")
    b.text((86, float(np.interp(86, t, nb))), "B", pos="above", gap=3)
    b.text((48, 0.75), "silica", pos="above", gap=2, color="mutedtext")
    frame(b, (0, 100), (0, 10), "days", "silica in the water, in A and in B", xticks=(0, 25, 50, 75, 100), yticks=(0, 5, 10), over=(0.04, 0.05))
