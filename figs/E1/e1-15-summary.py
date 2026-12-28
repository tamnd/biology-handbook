"""E1, Chapter 15, fig:e1-15-summary (summary.md). Two species that select on each other, a third cause as the rival, four
tests and what can come out."""

import numpy as np

from _e1_15 import CODE, lines, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.35
TESTS = (["a map", "of places"], ["take one", "partner away"], ["change", "the trait"], ["cross", "the times"])
OUT = (["escalation"], ["a moving", "target"], ["a gain on", "both sides"], ["no change"])


def box(c, x0, y0, x1, y1, **kw):
    c.rounded_rect(x0, y0, x1, y1, 0.06, color=kw.pop("color", "ink"), width=0.9, fill=kw.pop("fill", "white"))


@figure("e1-15-summary", size=(W, H), aspect="equal",
        alt="Species A and species B with an arrow each way, and above them a third cause with dashed arrows to both. Below, four"
            " tests: a map of places, take one partner away, change the trait, cross the times. Then four outcomes.")
def summary(c):
    c.view(0, W, 0, H)
    box(c, 0.35, 2.0, 1.45, 2.42, color="accent", fill=tint("accent", 0.92))
    box(c, W - 1.45, 2.0, W - 0.35, 2.42, color="accent", fill=tint("accent", 0.92))
    c.text((0.9, 2.21), "\\strut species A")
    c.text((W - 0.9, 2.21), "\\strut species B")
    box(c, W / 2 - 0.65, 2.92, W / 2 + 0.65, 3.27, color="muted")
    c.text((W / 2, 3.095), "\\strut a third cause", color="mutedtext")
    c.path([(W / 2 - 0.7, 3.02), (1.1, 2.47)], color="muted", width=1.0, dash="dashed", arrow="->")
    c.path([(W / 2 + 0.7, 3.02), (W - 1.1, 2.47)], color="muted", width=1.0, dash="dashed", arrow="->")
    u = np.linspace(0, 1, 20)
    a, b = 1.52, W - 1.52
    c.path(np.stack([a + (b - a) * u, 2.27 + 0.09 * np.sin(np.pi * u)], axis=1), color="accent", width=1.5, arrow="->")
    c.path(np.stack([b - (b - a) * u, 2.15 - 0.09 * np.sin(np.pi * u)], axis=1), color="accent", width=1.5, arrow="->")
    c.text((W / 2, 2.5), "\\strut A selects on B")
    c.text((W / 2, 1.92), "\\strut B selects on A")
    c.text((0.05, 1.62), "four tests", pos="right", gap=0, color="mutedtext")
    c.text((0.05, 0.72), "what can come out", pos="right", gap=0, color="mutedtext")
    d = (W - 0.1) / 4
    for k, words in enumerate(TESTS):
        x = 0.05 + d * (k + 0.5)
        box(c, x - d / 2 + 0.05, 0.98, x + d / 2 - 0.05, 1.46)
        lines(c, x, 1.22 + 0.0825, words)
    for k, words in enumerate(OUT):
        x = 0.05 + d * (k + 0.5)
        lines(c, x, 0.32 + 0.0825 * (len(words) - 1), words)
        if k:
            c.segment((x - d / 2, 0.12), (x - d / 2, 0.52), color="light", width=0.8)
