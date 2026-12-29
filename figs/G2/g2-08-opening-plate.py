"""G2, Chapter 8, fig:g2-08-opening-plate. Five ribosomes on one message, each with its chain."""

import numpy as np
from _g2_08 import AMINO, CODE, RNA, beads, end, inch, lead, ribosome, say, tipped  # noqa: F401
from bhb.figlib import figure

STEP = 0.066


def curl(n, start, at, seed, steps=2600, floor=True):
    """n beads that hang together, from the ribosome to a loose ball round the point `at`."""
    rng = np.random.default_rng(seed)
    p = np.array(start) + np.cumsum(np.vstack([[0, 0], rng.normal(0, STEP * 0.6, (n - 1, 2)) + (0, 0.004)]), axis=0)
    p += np.linspace(0, 1, n)[:, None] * (np.array(at) - p[-1]) * 0.6
    for k in range(steps):
        hot = 0.012 * (1 - k / steps) ** 2
        f = 0.012 * (np.array(at) - p)
        d = p[:, None] - p[None]
        r = np.sqrt((d**2).sum(-1)) + 1e-9
        near = np.where(r < 1.12 * STEP, 1.12 * STEP - r, 0)
        np.fill_diagonal(near, 0)
        f += 0.42 * (d / r[..., None] * near[..., None]).sum(1)
        b = p[1:] - p[:-1]
        q = np.sqrt((b**2).sum(-1))[:, None]
        pull = 0.45 * b * (1 - STEP / q)
        f[:-1] += pull
        f[1:] -= pull
        p += f + rng.normal(0, hot, p.shape) * (k < 0.8 * steps)
        p[0] = start
        if floor:
            p[:, 1] = np.maximum(p[:, 1], start[1])
    return p


@figure(
    "g2-08-opening-plate",
    size=(5.3, 3.1),
    alt=(
        "A long teal message runs from its 5 prime end on the left to its 3 prime end on the right. Five ribosomes sit on "
        "it, each with a small part below the message and a large part above. A chain of beads hangs out of each. The "
        "chain is short on the first ribosome at the left and longest on the fifth at the right. The chains have about "
        "25, 50, 75, 100 and 125 beads. At the far right a finished chain has folded into a ball."
    ))
def opening_plate(c):
    inch(c)
    y = 0.62
    xs = [0.46 + 0.85 * k for k in range(5)]
    t = np.linspace(-0.02, 4.86, 90)
    c.path(np.stack([t[:60], y + 0.012 * np.sin(6 * t[:60])], axis=1), color=RNA, width=2.8)
    tipped(c, np.stack([t[59:], y + 0.012 * np.sin(6 * t[59:])], axis=1), width=2.8, size=0.11)
    end(c, (-0.04, y), 5, pos="left")
    end(c, (4.88, y), 3, pos="right")
    for k, x in enumerate(xs):
        ribosome(c, x, y, 1.0)
        n = 25 * (k + 1)
        top = y + 0.5
        size = 0.036 * np.sqrt(n)
        beads(c, curl(n, (x, top), (x + 0.02, top + 0.2 + size), 3 + k), r=0.029, first=False)
    ball = curl(147, (4.68, 1.7), (4.71, 1.72), 11, floor=False)
    lo = ball.mean(axis=0)
    beads(c, (4.71, 1.62) + (ball - lo) * 0.78, r=0.029)
    say(c, 2.16, 0.18, "one message, five ribosomes")
    say(c, 4.71, 1.04, "finished")
