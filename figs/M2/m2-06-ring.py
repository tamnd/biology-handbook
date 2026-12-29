"""M2, Chapter 6, fig:m2-06-ring. The eight steps as a ring, with the carbon atoms and the full carriers."""

import numpy as np
from _m2_06 import coin, diamond, disc, inch, lines, square
from bhb.figlib import figure

A, B = 1.62, 1.22  # the half axes of the ring
NODES = [("oxaloacetate", 4, 0), ("citrate", 6, 2), ("isocitrate", 6, 2), ("2-oxoglutarate", 5, 2), ("succinyl-CoA", 4, 2),
         ("succinate", 4, 2), ("fumarate", 4, 2), ("malate", 4, 2)]
NEAR = {2, 5, 6, 7, 8}  # the steps that lie near equilibrium in the cell
GAP = {1: (17, 16), 2: (14, 13), 3: (13, 14), 4: (14, 20), 5: (20, 14), 6: (14, 13), 7: (13, 14), 8: (14, 17)}


def at(deg, k=1.0):
    t = np.radians(deg)
    return np.array([k * A * np.cos(t), k * B * np.sin(t)])


def arc(c, a0, a1, k=1.0, **kw):
    c.path(np.array([at(a, k) for a in np.linspace(a0, a1, 30)]), arrow="->", **kw)


@figure(
    "m2-06-ring",
    size=(5.3, 3.5),
    alt=(
        "A ring of eight names, read clockwise from oxaloacetate at the top: citrate, isocitrate, 2-oxoglutarate, succinyl-CoA,"
        " succinate, fumarate, malate. Under each name its carbon atoms are discs: 4, 6, 6, 5, 4, 4, 4, 4. Acetyl-CoA with two"
        " full discs comes in at step 1. An open disc marked carbon dioxide and a full square for NADH leave at step 3 and at step"
        " 4. A coin leaves at step 5, a diamond for FADH2 at step 6, a square for NADH at step 8. Steps 1, 3 and 4 have one full"
        " arrow, the others two opposite arrows."
    ))
def ring(c):
    inch(c)
    for i, (name, n, new) in enumerate(NODES):
        x, y = at(90 - 45 * i)
        c.text((x, y + 0.075), name)
        for k in range(n):
            disc(c, (x + (k - (n - 1) / 2) * 0.115, y - 0.095), "accent" if k >= n - new else None, 0.044)
    for s in range(1, 9):
        a0, a1 = 90 - 45 * (s - 1) - GAP[s][0], 90 - 45 * s + GAP[s][1]
        if s in NEAR:
            arc(c, a0, a1, 1.025, width=0.9)
            arc(c, a1, a0, 0.975, width=0.9)
        else:
            arc(c, a0, a1, width=1.7)
        c.text(at((a0 + a1) / 2, 0.84), r"\textbf{" + str(s) + "}")

    def out(s, tip, bow=0.0):
        """A thin arrow from the middle of step s to `tip`."""
        p = at(90 - 45 * (s - 0.5) + 0.0, 1.05)
        c.path([p, tip], width=0.8, arrow="->", color="muted")

    # step 1: acetyl-CoA comes in
    p = at(67.5, 1.05)
    c.path([(1.28, 1.42), p + (0.05, 0.03)], width=1.2, arrow="->", color="accent")
    disc(c, (1.4, 1.46), "accent", 0.055)
    disc(c, (1.53, 1.46), "accent", 0.055)
    c.text((1.63, 1.46), "acetyl-CoA", pos="right", gap=0)
    # steps 3 and 4: carbon dioxide and NADH leave
    for s, (x, y) in ((3, (2.02, -0.42)), (4, (1.35, -1.22))):
        out(s, (x - 0.09, y))
        disc(c, (x, y), None, 0.055)
        c.label((x + 0.08, y), r"\mathrm{CO_{2}}", pos="right", gap=0)
        square(c, (x, y - 0.2), r=0.055)
    x, y = -1.0, -1.42
    out(5, (x + 0.12, y + 0.07))
    coin(c, (x, y), word=None)
    c.text((x - 0.1, y), "GTP or ATP", pos="left", gap=0)
    x, y = -2.0, -0.62
    out(6, (x + 0.1, y + 0.02))
    diamond(c, (x, y), word="left")
    x, y = -1.12, 1.38
    out(8, (x + 0.1, y - 0.04))
    square(c, (x, y), r=0.055, word="left")
    lines(c, (0, 0.0), "two carbons in,|two carbons out", color="muted")
