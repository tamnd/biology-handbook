"""B1, Chapter 4, fig:b1-04-giant (section 4). Thiomargarita magnifica beside a fruit fly, and a piece of its edge beside E. coli."""

import numpy as np

from _b1_04 import CODE, LAYER, PALE, SAP, SHADE, bar, curve, lead, oval, rod, say, w  # noqa: F401
from bhb.figlib import bio, figure

W, H = w(1), 3.6
S = 0.47            # inches for one millimetre in the upper panel
U = 0.285           # inches for one micrometre in the lower panel
A = W / 2


@figure("b1-04-giant", size=(W, H), aspect="equal", panels=2, cols=1,
        alt="Panel a: a thread 9.7 millimetres long, a little bent, with small buds at one tip, lies under a fruit fly seen from above, 2.5 millimetres long, "
            "with a bar of 2 millimetres. Panel b: a piece of the edge of the thread, cut across: a wide pale vacuole below, and above it a layer 3.3 "
            "micrometres thick with sacs of DNA, and an E. coli cell of 3.9 by 1.3 micrometres beside the layer, with a bar of 2 micrometres.")
def giant(a, b):
    a.view(-A, A, 0, 1.57)
    b.view(-A, A, 0, 1.38)
    long = 9.7 * S
    p = curve([(-0.5 * long, 0.06), (-0.25 * long, 0.12), (0.05 * long, 0.04), (0.30 * long, 0.12), (0.5 * long, 0.07)], 300)
    step = np.hypot(*np.diff(p, axis=0).T)
    p = p[: np.searchsorted(np.cumsum(step), long - 0.10)]
    a.path(p, color="accent", width=0.05 * S * 72)
    for k in range(3):
        a.circle(p[-1] + (0.030 + 0.034 * k, -0.004 * k), 0.0145, fill="accent", color=None)
    bio.fly(a, (-0.95, 0.86), 90, 2, long=2.5 * S)
    bar(a, 1.35, 0.98, 2 * S, r"2\,mm")
    a.caption = r"\emph{Thiomargarita magnifica} under a fruit fly"
    # the edge, cut across: the outer skin is a circle with a radius of 25 micrometres
    r = 25 * U
    o = np.array([-1.0, 1.36 - r])
    t = np.radians(np.linspace(103.5, 78.0, 60))
    ring = np.stack([np.cos(t), np.sin(t)], axis=1)
    out, inn, deep = o + ring * r, o + ring * (r - 3.3 * U), o + ring * (r - 5.0 * U)
    b.polygon(np.vstack([out, inn[::-1]]), fill=LAYER, color=None)
    b.polygon(np.vstack([inn, deep[::-1]]), fill=SAP, color=None)
    b.path(out, color="ink", width=1.6)
    b.path(inn, color="ink", width=1.0)
    rng = np.random.default_rng(2)
    done = []
    while len(done) < 17:
        a0, d0 = rng.uniform(79.0, 102.6), rng.uniform(0.55, 2.75)
        q = o + (r - d0 * U) * np.array([np.cos(np.radians(a0)), np.sin(np.radians(a0))])
        if all(np.hypot(*(q - z)) > 0.27 for z in done):
            done.append(q)
            z = rng.uniform(0.075, 0.105)
            b.circle(q, z, fill="white", color="ink", width=0.8)
            u = np.linspace(0, 2 * np.pi, 9)[:-1]
            b.spline([q + 0.62 * z * np.array([np.cos(v), np.sin(v)]) * (1.0 if k % 3 else 0.35) for k, v in enumerate(u)], color="dna", width=0.8, closed=True)
    m = o + (r - 4.2 * U) * np.array([0, 1])
    say(b, m[0], m[1], "vacuole")
    q = min(done, key=lambda z: -z[0])
    lead(b, q + (0.02, 0), (0.98, 1.27))
    say(b, 0.99, 1.27, "sac with DNA", pos="right", gap=0.5)
    e = (1.12, 0.60)
    b.polygon(rod([(e[0], e[1] - 1.95 * U), (e[0], e[1] + 1.95 * U)], 1.3 * U), fill=PALE, color="ink", width=1.1)
    say(b, e[0] + 0.24, e[1], r"\emph{E. coli}", pos="right", gap=0.5)
    bar(b, 1.95, 0.32, 2 * U, r"2\,$\mu$m")
    b.caption = "a piece of its edge, cut across"
