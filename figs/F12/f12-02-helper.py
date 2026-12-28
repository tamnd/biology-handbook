"""F12, Chapter 2, fig:f12-02-helper (section 2). A helper that cuts a chain and is free again."""

from _f12_02 import beads, enzyme, put, w
from bhb.figlib import figure

PANELS = 3
W, H = w(1), 1.92


@figure("f12-02-helper", size=(W, H), aspect="equal", panels=PANELS, cols=3,
        alt="Three panels. Panel a, before: a rounded helper with a hollow, and above it a chain of six beads. Panel b, at work: the chain lies in the hollow, with "
            "the middle of the chain at its deepest point. Panel c, after: two pieces of three beads each float away, and the helper is unchanged, with a curved "
            "arrow back to the start.")
def helper(a, b, d):
    for c in (a, b, d):
        c.view(-0.85, 0.85, -0.66, 0.94)
        enzyme(c, put(0, -0.16, 0.44), 1.2)
    beads(a, [(-0.45 + 0.18 * i, 0.72 + 0.03 * (i % 2)) for i in range(6)], 0.07)
    a.arrow((0, 0.58), (0, 0.26), color="accent", width=1.6)
    beads(b, [(-0.32, 0.46), (-0.215, 0.285), (-0.085, 0.13), (0.085, 0.13), (0.215, 0.285), (0.32, 0.46)], 0.07)
    b.path([(0, 0.24), (0, -0.02)], color="accent", width=2.4)
    beads(d, [(-0.70, 0.60), (-0.54, 0.70), (-0.38, 0.62)], 0.07)
    beads(d, [(0.70, 0.60), (0.54, 0.70), (0.38, 0.62)], 0.07)
    d.spline([(0.52, -0.30), (0.74, -0.12), (0.70, 0.14), (0.50, 0.24)], color="accent", width=1.6, arrow="->")
    a.caption, b.caption, d.caption = "before", "at work", "after, and free again"
