"""A2, Chapter 9, fig:a2-09-first-minute (section 4). A small vessel after a cut, in four panels, after Wester and others 1978."""

from _a2_09 import disc, edge_on, heap, lead, line, plate, ropes, say, vessel, w
from bhb.figlib import figure

PANELS = 4           # one panel for each step of mech:a2-09-first-minute
W, H = w(1), 3.55
X0, X1, LO, HI, T = 0.05, 2.45, 0.25, 0.85, 0.16
GAP = (1.02, 1.48)


@figure("a2-09-first-minute", size=(W, H), panels=PANELS, cols=2, aspect="equal",
        alt="A strip of four panels, each a lengthwise cut through the same small vessel with an opening in its upper wall. Panel a, at the cut: red discs stream out "
            "through the gap, and orange ropes of collagen lie bare at its edges. Panel b, after 10 seconds: a few pale platelets stick to the ropes. Panel c, after 30 "
            "seconds: many platelets with short arms form a small heap that narrows the gap, and thin dark threads lie at its edge. Panel d, after 3 minutes: a dense heap "
            "of platelets fills the gap, with threads at its border, and the red discs stay inside.")
def strip(*axs):
    for k, c in enumerate(axs):
        c.view(0, 2.50, 0, 1.50)
        g = (GAP, GAP, (1.06, 1.44), (1.08, 1.42))[k]
        vessel(c, X0, X1, LO, HI, g, thick=T)
        ropes(c, g[0], HI, T, 1)
        ropes(c, g[1], HI, T, -1)
        for i, (x, y) in enumerate(((0.26, 0.62), (0.52, 0.42), (0.80, 0.60), (1.70, 0.44), (1.98, 0.64), (2.26, 0.46))):
            (disc if i % 2 == 0 else edge_on)(c, x, y, 0.115, angle=20 * i)
    a, b, d, e = axs
    for x, y, s in ((1.14, 0.62, 10), (1.28, 0.86, 70), (1.18, 1.12, 40), (1.36, 1.28, 0), (0.98, 1.32, 20)):
        disc(a, x, y, 0.115, angle=s)
    plate(a, 1.36, 0.42, 0.055, angle=20)
    plate(a, 0.66, 0.70, 0.055)
    say(a, 1.62, 1.26, "collagen", pos="right")
    lead(a, (1.72, 1.16), (1.42, 0.97))
    a.caption = "At once: the wall is open."
    for x, y, s in ((1.24, 0.56, 10), (1.26, 0.92, 70), (1.20, 1.26, 40)):
        disc(b, x, y, 0.115, angle=s)
    heap(b, [(1.085, 0.98), (1.10, 0.86), (1.405, 0.95)], 0.048, arms=5)
    say(b, 1.62, 1.26, "platelets", pos="right")
    lead(b, (1.72, 1.16), (1.45, 0.98))
    b.caption = "10 seconds: the first ones stick."
    disc(d, 1.24, 0.46, 0.115, angle=30)
    disc(d, 1.27, 1.33, 0.10, angle=50)
    heap(d, [(1.10, 0.98), (1.10, 0.87), (1.12, 0.77), (1.19, 0.93), (1.40, 0.98), (1.40, 0.87), (1.38, 0.77), (1.315, 0.92), (1.20, 0.82)], 0.05, arms=6)
    for p in (((0.99, 1.06), (1.12, 1.07), (1.22, 1.03)), ((1.51, 1.06), (1.40, 1.08), (1.30, 1.03)), ((1.02, 1.12), (1.14, 1.10), (1.19, 1.02))):
        line(d, *p, width=1.0)
    say(d, 1.72, 1.26, "threads", pos="right")
    lead(d, (1.78, 1.16), (1.45, 1.08))
    d.caption = "30 seconds: they call others."
    spots = [(1.10 + 0.075 * i + 0.03 * (j % 2), 0.72 + 0.078 * j) for j in range(5) for i in range(5) if not (i == 4 and j % 2)]
    heap(e, spots, 0.047, arms=6)
    for p in (((0.96, 1.05), (1.14, 1.13), (1.36, 1.11), (1.54, 1.04)), ((1.00, 1.10), (1.20, 1.16), (1.42, 1.15), (1.50, 1.06)), ((1.02, 0.80), (1.10, 0.67), (1.30, 0.65), (1.46, 0.78)), ((1.06, 0.74), (1.24, 0.63), (1.44, 0.70))):
        line(e, *p, width=1.0)
    disc(e, 1.24, 0.42, 0.115, angle=30)
    say(e, 1.72, 1.30, "plug", pos="right")
    lead(e, (1.76, 1.20), (1.34, 0.97))
    e.caption = "3 minutes: the plug is closed."
