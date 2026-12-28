"""A1, Chapter 11, fig:a1-11-body-cut (section 1). A beetle cut along the middle, from the side, with the colours of the layers."""

import numpy as np

from _a1_11 import closed, curve, lead, line, oval, say, w
from _layers import INNER, MIDDLE, OUTER, dots, hollow, legend, middle, outer
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.22
AIR = tint("ink", 0.45)
SKIN = [(0.60, 1.66), (0.68, 1.92), (0.90, 2.05), (1.12, 2.00), (1.21, 1.93), (1.34, 2.08), (1.80, 2.26), (2.26, 2.28), (2.42, 2.21), (2.62, 2.31), (3.30, 2.41),
        (4.00, 2.30), (4.55, 2.00), (4.80, 1.72), (4.66, 1.44), (4.10, 1.18), (3.30, 1.05), (2.62, 1.09), (2.42, 1.19), (2.26, 1.11), (1.80, 1.08), (1.34, 1.23),
        (1.21, 1.40), (1.10, 1.37), (0.86, 1.36), (0.68, 1.47)]


def air_tube(c, x, y, m=1):
    """An opening with a tube that branches up and down."""
    for pts, wd in (([(0, 0), (0.06, 0.14), (0.05, 0.30), (0.12, 0.44)], 1.9), ([(0.05, 0.26), (-0.03, 0.38), (-0.04, 0.52)], 1.2), ([(0.12, 0.42), (0.20, 0.52), (0.20, 0.62)], 0.9),
                    ([(0.10, 0.40), (0.07, 0.52), (0.09, 0.64)], 0.9), ([(0, 0), (0.09, -0.06), (0.14, -0.14)], 1.2), ([(0, 0), (-0.08, -0.07), (-0.10, -0.15)], 1.0)):
        line(c, *[(x + m * a, y + b) for a, b in pts], color=AIR, width=wd)
    c.polygon(oval(x, y, 0.055, 0.075), fill="white", color="ink", width=1.4)


@figure("a1-11-body-cut", size=(W, H), aspect="equal",
        alt="A beetle cut along the middle, seen from the side, with its head at the left. Three brackets name head, thorax and abdomen. A thin skin runs all "
            "round. A gut runs from the mouth to the rear, with plain front and hind parts and a middle part with small cells. Above the gut lies a long dotted "
            "tube, the heart. Below the gut runs a plain cord with knots, the nerve cord, which joins a larger knot in the head above the gut. Blocks of dotted "
            "muscle fill the thorax. Four small openings on the side lead into branching air tubes. The space between is white and holds blood. A legend names "
            "outer, middle and inner layer and blood space.")
def cut(c):
    c.view(0, W, 0, H)
    # legs cut short, feeler, jaw
    for x in (1.50, 1.88, 2.22):
        c.polygon([(x - 0.07, 1.20), (x - 0.10, 0.90), (x + 0.03, 0.88), (x + 0.08, 1.20)], fill=OUTER, color="ink", width=0.8)
        c.polygon([(x - 0.035, 1.20), (x - 0.062, 0.90), (x - 0.008, 0.892), (x + 0.045, 1.20)], fill="white", color=None)
    line(c, (0.74, 1.96), (0.62, 2.16), (0.40, 2.30), (0.18, 2.32), width=2.0)
    c.polygon(closed((0.66, 1.52), (0.50, 1.50), (0.42, 1.36), (0.56, 1.38), (0.72, 1.42), n=5), fill=OUTER, color="ink", width=0.8)
    skin = sh.spline(SKIN, 8, closed=True)
    outer(c, skin, 0.9)
    x, y = skin.T
    turn = 1 if np.sum(x * np.roll(y, -1) - y * np.roll(x, -1)) > 0 else -1
    hollow(c, sh.offset(skin, -0.05 * turn))
    # muscles of the thorax
    for k, x in enumerate((1.42, 1.64, 1.86, 2.08)):
        middle(c, [(x, 1.86), (x + 0.17, 1.85), (x + 0.19, 2.00 + 0.02 * min(k, 2)), (x + 0.02, 1.98 + 0.02 * min(k, 2))], step=0.06, seed=f"up{k}")
        middle(c, [(x, 1.37), (x + 0.17, 1.36), (x + 0.15, 1.58), (x - 0.02, 1.58)], step=0.06, seed=f"low{k}")
    # heart
    tube = curve([(0.98, 1.90), (1.22, 1.86), (1.44, 2.08), (1.85, 2.15), (2.42, 2.12), (3.00, 2.24), (3.60, 2.23), (4.15, 2.06)], 90)
    wide = np.interp(np.linspace(0, 1, 90), [0, 0.38, 0.55, 0.92, 1], [0.045, 0.055, 0.12, 0.13, 0.08])
    heart = sh.tube(tube, wide)
    c.polygon(heart, fill=MIDDLE, color="ink", width=0.7)
    c.stipple(dots(heart, step=0.055, margin=0.012, seed="heart"), 0.018, color="series2", layer=2)
    # gut
    g = curve([(0.62, 1.60), (0.85, 1.68), (1.25, 1.67), (1.90, 1.71), (2.50, 1.76), (3.20, 1.76), (3.80, 1.66), (4.30, 1.74), (4.79, 1.70)], 140)
    s = np.linspace(0, 1, 140)
    wd = np.interp(s, [0, 0.10, 0.24, 0.32, 0.38, 0.405, 0.42, 0.55, 0.70, 0.715, 0.73, 1.0], [0.08, 0.10, 0.10, 0.17, 0.17, 0.10, 0.34, 0.38, 0.30, 0.12, 0.13, 0.13])
    full, room = sh.tube(g, wd, taper=0.2), sh.tube(g, np.maximum(wd - 0.09, 0.035), taper=0.2)
    c.polygon(full, fill=OUTER, color="ink", width=0.7)
    a, b = int(0.41 * 140), int(0.72 * 140)
    nr = sh.normals(g) * wd[:, None] / 2
    c.polygon(np.vstack([(g + nr)[a:b], (g - nr)[a:b][::-1]]), fill=INNER, color="ink", width=0.7)
    for i in range(a, b, 2):
        c.segment(g[i] - nr[i], g[i] + nr[i], color="series3", width=0.5)
    c.polygon(room, fill="white", color="ink", width=0.6)
    # nerve cord with knots, and the ring round the gut to the brain
    line(c, (0.98, 1.47), (1.30, 1.335), (1.60, 1.25), (1.90, 1.21), (2.22, 1.23), (2.75, 1.21), (3.40, 1.18), (3.92, 1.29), width=4.4)
    line(c, (0.98, 1.47), (1.30, 1.335), (1.60, 1.25), (1.90, 1.21), (2.22, 1.23), (2.75, 1.21), (3.40, 1.18), (3.92, 1.29), width=2.8, color=OUTER)
    line(c, (0.98, 1.47), (1.06, 1.66), (0.94, 1.84), width=3.6)
    line(c, (0.98, 1.47), (1.06, 1.66), (0.94, 1.84), width=2.2, color=OUTER)
    for x, y, r in ((0.98, 1.48, 0.065), (1.54, 1.265, 0.075), (1.90, 1.21, 0.075), (2.24, 1.23, 0.075), (2.86, 1.205, 0.055), (3.40, 1.18, 0.055), (3.92, 1.29, 0.055)):
        c.polygon(oval(x, y, r * 1.15, r * 0.85), fill=OUTER, color="ink", width=0.8)
    c.polygon(oval(0.87, 1.86, 0.13, 0.095), fill=OUTER, color="ink", width=0.8)
    for x, y in ((2.62, 1.45), (3.06, 1.42), (3.50, 1.40), (3.92, 1.46)):
        air_tube(c, x, y)
    # brackets
    for x0, x1, name in ((0.58, 1.19, "head"), (1.25, 2.39, "thorax"), (2.45, 4.80, "abdomen")):
        c.path([(x0, 2.55), (x0, 2.63), (x1, 2.63), (x1, 2.55)], color="ink", width=0.9)
        say(c, (x0 + x1) / 2, 2.78, name)
    say(c, 0.30, 1.92, "brain")
    lead(c, (0.52, 1.90), (0.80, 1.87))
    say(c, 4.86, 2.40, "heart")
    lead(c, (4.62, 2.40), (3.98, 2.12))
    say(c, 5.10, 2.02, "gut")
    lead(c, (4.98, 1.95), (4.62, 1.73))
    say(c, 0.94, 0.66, "nerve cord")
    lead(c, (0.98, 0.76), (1.32, 1.32))
    say(c, 2.16, 0.66, "muscle")
    lead(c, (2.10, 0.76), (2.05, 1.42))
    say(c, 3.06, 0.66, "opening")
    lead(c, (3.06, 0.76), (3.06, 1.36))
    say(c, 4.36, 0.66, "air tubes")
    lead(c, (4.36, 0.76), (4.02, 1.70))
    legend(c, 0.16, 0.20, [("outer", "outer layer", 1.24), ("middle", "middle layer", 1.32), ("inner", "inner layer", 1.24), ("cavity", "blood space")])
