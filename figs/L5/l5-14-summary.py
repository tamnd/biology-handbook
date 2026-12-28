"""L5, Chapter 14, fig:l5-14-summary (summary.md). The chapter on one page: six questions with their answers."""

from _l5_14 import BLUE, CODE, GREEN, coin, fence, hedge, pairs, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.55
ROWS = [("What do I ask?", "something a count can deny"), ("What else differs?", "pair the places"),
        ("What is one?", "the pair, not the leaf"), ("What do I see?", "every pair as a line"),
        ("Could it be luck?", "swap the labels and count"), ("What may I say?", "what I counted, and no more")]


@figure("l5-14-summary", size=(W, H), aspect="equal",
        alt="Six rows, each with a drawing, a question and an answer. What do I ask? Something a count can deny. What else"
            " differs? Pair the places. What is one? The pair, not the leaf. What do I see? Every pair as a line. Could it"
            " be luck? Swap the labels and count. What may I say? What I counted, and no more.")
def summary(c):
    c.view(0, W, 0, H)
    for k, (q, a) in enumerate(ROWS):
        y = H - 0.31 - 0.585 * k
        c.rounded_rect(0.04, y - 0.265, W - 0.04, y + 0.265, 0.06, color="muted", width=0.7, fill=tint(GREEN, 0.92))
        c.text((0.95, y), "\\strut " + q, pos="right", color="accent")
        c.text((2.55, y), "\\strut " + a, pos="right")
        x = 0.47
        if k == 0:
            c.circle((x, y), 0.17, color="ink", width=0.8, fill="white")
            c.text((x, y), "\\textbf{?}")
        elif k == 1:
            hedge(c, x - 0.34, x - 0.04, y - 0.14, 0.27, leaves=False)
            fence(c, x + 0.06, x + 0.34, y - 0.14, 0.25, posts=3, mesh=0.08)
        elif k == 2:
            c.rounded_rect(x - 0.36, y - 0.2, x + 0.36, y + 0.2, 0.05, color="ink", width=1.4, fill="white")
            hedge(c, x - 0.29, x - 0.04, y - 0.12, 0.22, leaves=False)
            fence(c, x + 0.06, x + 0.29, y - 0.12, 0.2, posts=3, mesh=0.07)
        elif k == 3:
            for u, v in ((8.5, 3.5), (6.5, 3), (6, 2), (3.5, 2.5), (2.5, 4.5)):
                c.segment((x - 0.2, y + 0.055 * (u - 5)), (x + 0.2, y + 0.055 * (v - 5)), color="ink", width=0.9)
        elif k == 4:
            coin(c, x, y, 0.18)
        else:
            c.polygon([(x - 0.15, y - 0.21), (x + 0.15, y - 0.21), (x + 0.15, y + 0.21), (x - 0.15, y + 0.21)], fill="white", color="ink", width=0.8)
            for j in range(5):
                c.segment((x - 0.1, y + 0.14 - 0.07 * j), (x + (0.1 if j < 4 else 0.0), y + 0.14 - 0.07 * j), color="ink", width=0.7)
