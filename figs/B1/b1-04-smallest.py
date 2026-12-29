"""B1, Chapter 4, fig:b1-04-smallest (section 3). E. coli, Pelagibacter and a groundwater cell at one scale, and Pelagibacter enlarged."""

import numpy as np

from _b1_04 import CODE, FAINT, PALE, SHADE, bar, curve, lead, rod, say, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.35
S = 0.92           # inches for one micrometre at the left
B = 2.50           # and in the enlarged cell


def vol(r, long):
    """The volume of a rod with round ends."""
    return np.pi * r ** 2 * (long - 2 * r) + 4 / 3 * np.pi * r ** 3


@figure("b1-04-smallest", size=(W, H), aspect="equal",
        alt="At the left the rounded end of an E. coli cell, grey, larger than the picture, with a bar of 1 micrometre. In the middle a small curved "
            "Pelagibacter cell. Below it a round groundwater cell, still smaller. At the right the Pelagibacter cell enlarged, with an outer membrane, a wide "
            "gap, an inner membrane, dots for ribosomes and a loop of DNA, and a bar of 100 nanometres.")
def smallest(c):
    c.view(0, W, 0, H)
    assert abs(vol(0.12, 0.90) - 0.037) < 0.001
    gap = 0.0225
    assert abs(1 - vol(0.12 - gap, 0.90 - 2 * gap) / vol(0.12, 0.90) - 0.37) < 0.015
    d = (6 * 0.009 / np.pi) ** (1 / 3)
    r = 1.3 / 2 * S
    t = np.linspace(-np.pi / 2, np.pi / 2, 50)
    y = 1.38
    end = np.stack([0.42 + r * np.cos(t), y + r * np.sin(t)], axis=1)
    c.polygon(np.vstack([[(0, y - r)], end, [(0, y + r)]]), fill=PALE, color=None)
    c.path(np.vstack([[(0, y - r)], end, [(0, y + r)]]), color="ink", width=1.1)
    say(c, 0.44, y, r"\emph{E. coli}")
    bar(c, 0.06, 0.42, S, r"1\,$\mu$m")
    x = 1.72
    c.polygon(rod([(x - 0.45 * S, 1.52), (x, 1.62), (x + 0.45 * S, 1.52)], 0.24 * S), fill=SHADE, color="ink", width=0.9)
    say(c, x, 1.78, r"\emph{Pelagibacter}", pos="above", gap=0.5)
    c.circle((x, 0.98), d / 2 * S, fill=SHADE, color="ink", width=0.9)
    say(c, x, 0.82, "groundwater cell", pos="below", gap=0.5)
    c.path([(2.50, 0.15), (2.50, H - 0.1)], color="muted", width=0.6)
    # the enlarged cell
    x, y = 3.95, 1.32
    mid = [(x - 0.45 * B, y - 0.10), (x, y + 0.08), (x + 0.45 * B, y - 0.10)]
    c.polygon(rod(mid, 0.24 * B, 160), fill=FAINT, color="ink", width=1.5)
    p = curve(mid, 200)
    k = int(200 * gap / 0.90)
    core = p[np.linspace(k, len(p) - 1 - k, 16).astype(int)]
    c.polygon(rod(core, (0.24 - 2 * gap) * B, 160), fill="white", color="ink", width=1.2)
    nr = sh.normals(p)
    q = [p[int(200 * u)] + nr[int(200 * u)] * v * B for u, v in
         ((0.26, 0.02), (0.33, 0.045), (0.40, -0.015), (0.47, 0.05), (0.55, 0.01), (0.62, 0.05), (0.70, 0.02), (0.66, -0.035), (0.57, -0.03), (0.50, -0.05), (0.42, -0.045), (0.33, -0.03))]
    c.spline(q, color="dna", width=1.4, closed=True)
    line = sh.spline(np.array(q), 10, closed=True)
    rng = np.random.default_rng(6)
    done = []
    while len(done) < 42:
        u, v = rng.uniform(0.07, 0.93), rng.uniform(-0.080, 0.080)
        e = min(u, 1 - u) * 0.90
        if e < 0.12 and np.hypot(0.12 - e, v) > 0.078:
            continue
        z = p[int(200 * u)] + nr[int(200 * u)] * v * B
        if all(np.hypot(*(z - o)) > 0.062 for o in done) and np.min(np.hypot(*(line - z).T)) > 0.045:
            done.append(z)
            c.circle(z, 0.010 * B, fill="rna", color=None)
    top = p[60] + nr[60] * 0.12 * B * (1 if nr[60][1] > 0 else -1)
    lead(c, top, (3.42, 1.98))
    say(c, 3.42, 1.97, "outer membrane", pos="above", gap=0.5)
    s = 1 if nr[150][1] > 0 else -1
    lead(c, p[150] + s * nr[150] * (0.12 - gap) * B, (4.68, 1.90))
    say(c, 4.68, 1.89, "inner membrane", pos="above", gap=0.5)
    o = min(done, key=lambda z: np.hypot(z[0] - 3.10, z[1] - 1.1))
    lead(c, o, (3.10, 0.78))
    say(c, 3.10, 0.79, "ribosomes", pos="below", gap=0.5)
    lead(c, line[np.argmin(np.hypot(line[:, 0] - 4.15, line[:, 1] - 1.0))], (4.10, 0.78))
    say(c, 4.10, 0.79, "DNA", pos="below", gap=0.5)
    bar(c, 4.84, 0.62, 0.1 * B, r"100\,nm")
