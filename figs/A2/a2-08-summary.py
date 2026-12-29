"""A2, Chapter 8, fig:a2-08-summary (summary.md). Senders, loops and amounts on one page."""

import numpy as np

from _a2_08 import GREY, PALE, ROSE, cell, cup, glucagon, glucose, head, insulin, say, vessel, w
from bhb.figlib import figure

W, H = w(1), 2.75
P = [(0.02, 1.70), (1.80, 3.48), (3.58, W - 0.02)]


def star(c, x, y, r=0.10):
    a = np.radians(90 + 36 * np.arange(10))
    q = np.where(np.arange(10) % 2, 0.45 * r, r)
    c.polygon(np.stack([x + q * np.cos(a), y + q * np.sin(a)], axis=1), fill="accent", color="ink", width=0.6)


def senders(c, x0, x1):
    for k, (u, v) in enumerate(((0.24, 1.86), (0.42, 1.98), (0.44, 1.76))):
        cell(c, x0 + u, v, 0.115, fill=ROSE, seed=20 + k)
    vessel(c, [(x0 + 0.10, 1.50), (x0 + 0.55, 1.46), (x0 + 1.05, 1.50), (x1 - 0.10, 1.46)], 0.17)
    for u in (0.24, 0.46, 0.72, 0.98, 1.22, 1.44):
        insulin(c, x0 + u, 1.485 + 0.02 * np.sin(9 * u), 0.03)
    insulin(c, x0 + 0.36, 1.625, 0.03)
    cell(c, x0 + 0.42, 0.98, 0.22, fill=PALE, seed=31)
    cell(c, x0 + 1.18, 0.98, 0.22, fill=PALE, seed=32)
    cup(c, x0 + 1.18, 1.23, 90, s=0.07)
    insulin(c, x0 + 1.18, 1.265, 0.033)
    star(c, x0 + 1.46, 1.16)
    say(c, x0 + 0.42, 0.60, "silent")
    say(c, x0 + 1.18, 0.60, "answers")
    say(c, (x0 + x1) / 2, 0.27, "one message for all")


def loops(c, x0, x1):
    m = (x0 + x1) / 2
    c.path([(x0 + 0.12, 1.42), (x1 - 0.12, 1.42)], color="muted", width=0.7, dash="dashed")
    t = np.linspace(0, 1, 60)
    c.path(np.stack([x0 + 0.14 + (x1 - x0 - 0.28) * t, 1.42 + 0.27 * np.sin(2 * np.pi * t)], axis=1), color="ink", width=1.8)
    glucose(c, x0 + 0.52, 1.69, 0.06)
    c.arrow((x0 + 0.95, 1.86), (x0 + 0.95, 1.50), color="accent", width=1.8)
    insulin(c, x0 + 0.95, 1.95, 0.045)
    say(c, x0 + 1.03, 1.95, "insulin", pos="right")
    c.arrow((x0 + 0.75, 0.96), (x0 + 0.75, 1.32), color="ink", width=1.8)
    glucagon(c, x0 + 0.75, 0.87, 0.06)
    say(c, x0 + 0.67, 0.86, "glucagon", pos="left")
    say(c, m, 0.27, "held near one value")


def amount(c, x0, x1):
    m = (x0 + x1) / 2
    cell(c, m - 0.42, 1.76, 0.24, fill=PALE, seed=41)
    insulin(c, m - 0.10, 1.90, 0.035)
    say(c, m - 0.02, 1.80, "about 15", pos="right")
    say(c, m - 0.02, 1.62, "for each cell", pos="right")
    a, b = x0 + 0.14, x1 - 0.10
    c.path([(a, 0.84), (b, 0.84)], color="ink", width=1.0)
    for u in (a, b):
        c.segment((u, 0.79), (u, 0.89), color="ink", width=1.0)
    c.circle((a + 0.10, 0.84), 0.045, fill="accent", color=None, n=18)
    c.circle((b - 0.10, 0.84), 0.045, fill=GREY, color="ink", width=0.7, n=18)
    say(c, a - 0.06, 1.05, "minutes", pos="right")
    say(c, b + 0.06, 1.05, "a week", pos="left")
    say(c, a - 0.06, 0.64, "insulin", pos="right")
    say(c, b + 0.02, 0.64, r"T\textsubscript{4}", pos="left")
    say(c, m, 0.27, "few, and soon gone")


@figure("a2-08-summary", size=(W, H), aspect="equal",
        alt="Three panels. The senders: a group of gland cells gives dots into a vessel that leads to two cells, and only the one with a fitting receptor has a star. The "
            "loops: a wave for glucose with an arrow down marked insulin and an arrow up marked glucagon. The amount: one dot of insulin beside a cell, with the words "
            "about 15 for each cell, and a bar of half-lives from minutes for insulin to a week for T4.")
def summary(c):
    c.view(0, W, 0, H)
    for (x0, x1), name, body in zip(P, ("The senders", "The loops", "The amount"), (senders, loops, amount), strict=True):
        head(c, (x0 + x1) / 2, H - 0.12, name)
        c.rounded_rect(x0, 0.05, x1, H - 0.28, 0.08, color="muted", width=0.8, fill="white")
        body(c, x0, x1)
